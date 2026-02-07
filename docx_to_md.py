#!/usr/bin/env python3
"""Convert .docx Word documents to GitHub-flavored Markdown.

This script focuses on faithful structural conversion for technical documents:
- Preserves headings, lists, tables, and code blocks.
- Uses HTML tables when needed to represent merged cells.
- Extracts chart data from DrawingML charts and renders as data tables.
- Ignores images while keeping nearby caption text intact.
"""
from __future__ import annotations

import argparse
import html
import logging
import posixpath
import re
import sys
import zipfile
from dataclasses import dataclass
from typing import Dict, Iterable, List, Optional, Sequence, Tuple

from docx import Document
from docx.oxml.ns import qn
from docx.table import Table
from docx.text.paragraph import Paragraph
from docx.text.run import Run

# Namespaces used in WordprocessingML and DrawingML
NS_W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
NS_C = "http://schemas.openxmlformats.org/drawingml/2006/chart"
NS_A = "http://schemas.openxmlformats.org/drawingml/2006/main"
NS_R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"

NSMAP = {"w": NS_W, "c": NS_C, "a": NS_A, "r": NS_R}

CAPTION_RE = re.compile(r"^Table\s+\d+[:\s]", re.IGNORECASE)

MONO_FONTS = {
    "Consolas",
    "Courier",
    "Courier New",
    "Menlo",
    "Monaco",
    "Liberation Mono",
    "DejaVu Sans Mono",
    "Source Code Pro",
}


def setup_logging(debug: bool) -> None:
    level = logging.DEBUG if debug else logging.INFO
    logging.basicConfig(level=level, format="[%(levelname)s] %(message)s")


@dataclass
class Cell:
    row: int
    col: int
    rowspan: int
    colspan: int
    md: str
    html: str


@dataclass
class ChartSeries:
    name: str
    categories: List[str]
    values: List[str]
    x_values: List[str]
    y_values: List[str]


@dataclass
class ChartData:
    chart_type: str
    title: str
    series: List[ChartSeries]
    has_cached_values: bool
    rid: str = ""
    note: str = ""

    def to_markdown(self) -> str:
        lines: List[str] = []
        title_part = f": {self.title}" if self.title else ""
        lines.append(f"**Chart ({self.chart_type}){title_part}**")

        if not self.has_cached_values:
            reason = self.note or "no cached values"
            rid = f"; chart relationship {self.rid}" if self.rid else ""
            lines.append(f"<!-- CHART data not available ({reason}){rid} -->")
            return "\n".join(lines)

        if self.chart_type == "scatter":
            lines.append("| Series | X | Y |")
            lines.append("| --- | --- | --- |")
            for ser in self.series:
                max_len = max(len(ser.x_values), len(ser.y_values))
                for i in range(max_len):
                    x_val = ser.x_values[i] if i < len(ser.x_values) else ""
                    y_val = ser.y_values[i] if i < len(ser.y_values) else ""
                    lines.append(
                        f"| {escape_md(ser.name)} | {escape_md(x_val)} | {escape_md(y_val)} |"
                    )
            return "\n".join(lines)

        categories = []
        for ser in self.series:
            if ser.categories:
                categories = ser.categories
                break
        if not categories:
            max_len = max((len(ser.values) for ser in self.series), default=0)
            categories = [str(i + 1) for i in range(max_len)]

        header = ["Category"] + [ser.name or f"Series {i+1}" for i, ser in enumerate(self.series)]
        lines.append("| " + " | ".join(escape_md(h) for h in header) + " |")
        lines.append("| " + " | ".join(["---"] * len(header)) + " |")

        max_len = max((len(ser.values) for ser in self.series), default=0)
        for i in range(max_len):
            cat = categories[i] if i < len(categories) else str(i + 1)
            row = [escape_md(cat)]
            for ser in self.series:
                row.append(escape_md(ser.values[i]) if i < len(ser.values) else "")
            lines.append("| " + " | ".join(row) + " |")

        return "\n".join(lines)

    def to_html(self) -> str:
        lines: List[str] = []
        title_part = f": {html_escape(self.title)}" if self.title else ""
        lines.append(f"<p><strong>Chart ({html_escape(self.chart_type)}){title_part}</strong></p>")

        if not self.has_cached_values:
            reason = self.note or "no cached values"
            rid = f"; chart relationship {self.rid}" if self.rid else ""
            lines.append(f"<!-- CHART data not available ({reason}){rid} -->")
            return "\n".join(lines)

        if self.chart_type == "scatter":
            lines.append("<table>")
            lines.append("  <thead>")
            lines.append("    <tr><th>Series</th><th>X</th><th>Y</th></tr>")
            lines.append("  </thead>")
            lines.append("  <tbody>")
            for ser in self.series:
                max_len = max(len(ser.x_values), len(ser.y_values))
                for i in range(max_len):
                    x_val = ser.x_values[i] if i < len(ser.x_values) else ""
                    y_val = ser.y_values[i] if i < len(ser.y_values) else ""
                    lines.append(
                        "    <tr>"
                        f"<td>{html_escape(ser.name)}</td>"
                        f"<td>{html_escape(x_val)}</td>"
                        f"<td>{html_escape(y_val)}</td>"
                        "</tr>"
                    )
            lines.append("  </tbody>")
            lines.append("</table>")
            return "\n".join(lines)

        categories = []
        for ser in self.series:
            if ser.categories:
                categories = ser.categories
                break
        if not categories:
            max_len = max((len(ser.values) for ser in self.series), default=0)
            categories = [str(i + 1) for i in range(max_len)]

        lines.append("<table>")
        lines.append("  <thead>")
        header = ["Category"] + [ser.name or f"Series {i+1}" for i, ser in enumerate(self.series)]
        header_cells = "".join(f"<th>{html_escape(h)}</th>" for h in header)
        lines.append(f"    <tr>{header_cells}</tr>")
        lines.append("  </thead>")
        lines.append("  <tbody>")

        max_len = max((len(ser.values) for ser in self.series), default=0)
        for i in range(max_len):
            cat = categories[i] if i < len(categories) else str(i + 1)
            cells = [f"<td>{html_escape(cat)}</td>"]
            for ser in self.series:
                cells.append(
                    f"<td>{html_escape(ser.values[i]) if i < len(ser.values) else ''}</td>"
                )
            lines.append("    <tr>" + "".join(cells) + "</tr>")
        lines.append("  </tbody>")
        lines.append("</table>")
        return "\n".join(lines)


class ChartParser:
    """Parse DrawingML chart data from a .docx zip file."""

    def __init__(self, zipf: zipfile.ZipFile, strict: bool = False) -> None:
        self.zipf = zipf
        self.strict = strict
        self.chart_rels = self._load_chart_relationships()
        self.cache: Dict[str, ChartData] = {}

    def _load_chart_relationships(self) -> Dict[str, str]:
        try:
            xml = self.zipf.read("word/_rels/document.xml.rels")
        except KeyError:
            return {}
        import xml.etree.ElementTree as ET

        root = ET.fromstring(xml)
        rels: Dict[str, str] = {}
        for rel in root.findall(".//{*}Relationship"):
            rel_type = rel.get("Type", "")
            if rel_type.endswith("/chart"):
                r_id = rel.get("Id")
                target = rel.get("Target", "")
                if r_id:
                    rels[r_id] = target
        return rels

    def chart_for_rid(self, r_id: str) -> ChartData:
        if r_id in self.cache:
            return self.cache[r_id]

        target = self.chart_rels.get(r_id)
        if not target:
            if self.strict:
                raise ValueError(f"Chart relationship not found for {r_id}")
            data = ChartData("unknown", "", [], False, rid=r_id, note="relationship not found")
            self.cache[r_id] = data
            return data

        chart_path = normalize_chart_path(target)
        try:
            xml = self.zipf.read(chart_path)
        except KeyError:
            if self.strict:
                raise ValueError(f"Chart file not found: {chart_path}")
            data = ChartData("unknown", "", [], False, rid=r_id, note="chart file not found")
            self.cache[r_id] = data
            return data

        data = parse_chart_xml(xml, r_id=r_id)
        self.cache[r_id] = data
        return data


def normalize_chart_path(target: str) -> str:
    if target.startswith("/"):
        target = target.lstrip("/")
    if not target.startswith("word/"):
        return posixpath.normpath(posixpath.join("word", target))
    return posixpath.normpath(target)


def parse_chart_xml(xml: bytes, r_id: str = "") -> ChartData:
    import xml.etree.ElementTree as ET

    root = ET.fromstring(xml)
    plot_area = root.find(".//c:plotArea", NSMAP)
    if plot_area is None:
        return ChartData("unknown", "", [], False, rid=r_id, note="plot area not found")

    chart_type, chart_elem = detect_chart_type(plot_area)
    title = extract_chart_title(root)

    if chart_elem is None:
        return ChartData(chart_type, title, [], False, rid=r_id, note="chart type not found")

    series_list = []
    has_cache = False

    for ser in chart_elem.findall("c:ser", NSMAP):
        name = extract_series_name(ser)
        if chart_type == "scatter":
            x_vals = extract_values(ser.find("c:xVal", NSMAP))
            y_vals = extract_values(ser.find("c:yVal", NSMAP))
            if x_vals or y_vals:
                has_cache = True
            series_list.append(
                ChartSeries(name=name, categories=[], values=[], x_values=x_vals, y_values=y_vals)
            )
        else:
            cats = extract_values(ser.find("c:cat", NSMAP))
            vals = extract_values(ser.find("c:val", NSMAP))
            if cats or vals:
                has_cache = True
            series_list.append(
                ChartSeries(
                    name=name,
                    categories=cats,
                    values=vals,
                    x_values=[],
                    y_values=[],
                )
            )

    note = "" if has_cache else "no cached values"
    return ChartData(chart_type, title, series_list, has_cache, rid=r_id, note=note)


def detect_chart_type(plot_area) -> Tuple[str, Optional[object]]:
    chart_types = [
        "barChart",
        "lineChart",
        "pieChart",
        "scatterChart",
        "areaChart",
        "doughnutChart",
        "radarChart",
        "bubbleChart",
        "surfaceChart",
        "stockChart",
    ]
    for chart_tag in chart_types:
        elem = plot_area.find(f"c:{chart_tag}", NSMAP)
        if elem is not None:
            return chart_tag.replace("Chart", ""), elem
    return "unknown", None


def extract_chart_title(root) -> str:
    title = root.find(".//c:title", NSMAP)
    if title is None:
        return ""
    # Prefer rich text runs
    texts = [t.text for t in title.findall(".//a:t", NSMAP) if t.text]
    if texts:
        return "".join(texts).strip()
    # Fallback to cached string values
    v = title.find(".//c:v", NSMAP)
    if v is not None and v.text:
        return v.text.strip()
    return ""


def extract_series_name(ser) -> str:
    tx = ser.find("c:tx", NSMAP)
    if tx is None:
        return ""
    texts = [t.text for t in tx.findall(".//a:t", NSMAP) if t.text]
    if texts:
        return "".join(texts).strip()
    v = tx.find(".//c:v", NSMAP)
    if v is not None and v.text:
        return v.text.strip()
    return ""


def extract_values(elem) -> List[str]:
    if elem is None:
        return []
    cache = elem.find(".//c:strCache", NSMAP)
    if cache is None:
        cache = elem.find(".//c:numCache", NSMAP)
    if cache is None:
        return []
    values: Dict[int, str] = {}
    for pt in cache.findall("c:pt", NSMAP):
        idx = pt.get("idx")
        v = pt.find("c:v", NSMAP)
        if idx is None or v is None or v.text is None:
            continue
        try:
            values[int(idx)] = v.text
        except ValueError:
            continue
    return [values[i] for i in sorted(values)]


def html_escape(text: str) -> str:
    return html.escape(text, quote=True)


def escape_md(text: str) -> str:
    # Escape characters that commonly alter Markdown rendering.
    replacements = {
        "\\": "\\\\",
        "*": "\\*",
        "_": "\\_",
        "[": "\\[",
        "]": "\\]",
        "`": "\\`",
        "<": "\\<",
        ">": "\\>",
    }
    for key, val in replacements.items():
        text = text.replace(key, val)
    return text


def escape_pipe(text: str) -> str:
    return text.replace("|", "\\|")


def wrap_inline_code_md(text: str) -> str:
    for n in range(1, 5):
        delim = "`" * n
        if delim not in text:
            return f"{delim}{text}{delim}"
    return f"````{text}````"


def is_code_run(run: Run) -> bool:
    try:
        if run.style is not None and run.style.name and "Code" in run.style.name:
            return True
    except Exception:
        pass
    if run.font is not None and run.font.name in MONO_FONTS:
        return True
    # Check rFonts for explicit monospace assignments
    rfonts = run._element.find("w:rPr/w:rFonts", NSMAP)
    if rfonts is not None:
        for attr in ("ascii", "hAnsi", "cs"):
            val = rfonts.get(qn(f"w:{attr}"))
            if val in MONO_FONTS:
                return True
    return False


def paragraph_style_name(paragraph: Paragraph) -> str:
    try:
        if paragraph.style is not None and paragraph.style.name:
            return paragraph.style.name
    except Exception:
        pass
    return ""


def paragraph_is_code(paragraph: Paragraph) -> bool:
    name = paragraph_style_name(paragraph).strip().lower()
    return name in {"code", "code block"} or name.startswith("code ")


def paragraph_is_heading(paragraph: Paragraph) -> Optional[int]:
    name = paragraph_style_name(paragraph)
    if name.lower() == "title":
        return 1
    match = re.match(r"Heading\s+(\d+)", name, re.IGNORECASE)
    if match:
        level = int(match.group(1))
        return min(max(level, 1), 6)
    return None


def paragraph_is_caption(paragraph: Paragraph) -> bool:
    name = paragraph_style_name(paragraph)
    if name.lower() == "caption":
        return True
    text = get_paragraph_text_plain(paragraph).strip()
    return bool(CAPTION_RE.match(text))


def get_paragraph_text_plain(paragraph: Paragraph) -> str:
    texts: List[str] = []
    for child in paragraph._p:
        if child.tag == qn("w:r"):
            texts.append(get_run_text_plain(child))
        elif child.tag == qn("w:hyperlink"):
            texts.append(get_hyperlink_text_plain(child))
    return "".join(texts)


def get_run_text_plain(run_elem) -> str:
    parts: List[str] = []
    for child in run_elem:
        if child.tag == qn("w:t"):
            parts.append(child.text or "")
        elif child.tag == qn("w:tab"):
            parts.append("\t")
        elif child.tag in (qn("w:br"), qn("w:cr")):
            parts.append("\n")
    return "".join(parts)


def get_hyperlink_text_plain(hlink_elem) -> str:
    parts: List[str] = []
    for run_elem in hlink_elem.findall("w:r", NSMAP):
        parts.append(get_run_text_plain(run_elem))
    return "".join(parts)


def get_run_tokens(run_elem) -> List[str]:
    tokens: List[str] = []
    for child in run_elem:
        if child.tag == qn("w:t"):
            tokens.append(child.text or "")
        elif child.tag == qn("w:tab"):
            tokens.append("\t")
        elif child.tag in (qn("w:br"), qn("w:cr")):
            tokens.append("<br>")
    return tokens


def render_run(run_elem, paragraph: Paragraph, format_mode: str) -> str:
    run = Run(run_elem, paragraph)
    tokens = get_run_tokens(run_elem)
    if not tokens:
        return ""
    rendered: List[str] = []
    for tok in tokens:
        if tok == "<br>":
            rendered.append("<br>")
            continue
        if is_code_run(run):
            if format_mode == "md":
                rendered.append(wrap_inline_code_md(tok))
            else:
                rendered.append(f"<code>{html_escape(tok)}</code>")
            continue

        if format_mode == "md":
            text = escape_md(tok)
            if run.bold and run.italic:
                text = f"***{text}***"
            elif run.bold:
                text = f"**{text}**"
            elif run.italic:
                text = f"*{text}*"
        else:
            text = html_escape(tok)
            if run.bold and run.italic:
                text = f"<strong><em>{text}</em></strong>"
            elif run.bold:
                text = f"<strong>{text}</strong>"
            elif run.italic:
                text = f"<em>{text}</em>"
        rendered.append(text)
    return "".join(rendered)


def render_hyperlink(hlink_elem, paragraph: Paragraph, rels: Dict[str, str], format_mode: str) -> str:
    r_id = hlink_elem.get(qn("r:id"))
    target = rels.get(r_id, "") if r_id else ""
    parts: List[str] = []
    for run_elem in hlink_elem.findall("w:r", NSMAP):
        parts.append(render_run(run_elem, paragraph, format_mode))
    text = "".join(parts)
    if not text:
        return ""
    if not target:
        return text
    if format_mode == "md":
        return f"[{text}]({target})"
    return f"<a href=\"{html_escape(target)}\">{text}</a>"


def render_paragraph(paragraph: Paragraph, rels: Dict[str, str], format_mode: str) -> str:
    parts: List[str] = []
    for child in paragraph._p:
        if child.tag == qn("w:r"):
            parts.append(render_run(child, paragraph, format_mode))
        elif child.tag == qn("w:hyperlink"):
            parts.append(render_hyperlink(child, paragraph, rels, format_mode))
    return "".join(parts)


def get_list_info(paragraph: Paragraph, numbering: "NumberingHelper") -> Tuple[bool, str, int]:
    style_name = paragraph_style_name(paragraph)
    if style_name.startswith("List Bullet"):
        return True, "bullet", 0
    if style_name.startswith("List Number"):
        return True, "number", 0

    numPr = paragraph._p.find("./w:pPr/w:numPr", NSMAP)
    if numPr is None:
        return False, "", 0
    numId = numPr.find("w:numId", NSMAP)
    ilvl = numPr.find("w:ilvl", NSMAP)
    if numId is None or ilvl is None:
        return False, "", 0
    try:
        num_id_val = int(numId.get(qn("w:val")))
        ilvl_val = int(ilvl.get(qn("w:val")))
    except (TypeError, ValueError):
        return False, "", 0
    num_fmt = numbering.get_num_fmt(num_id_val, ilvl_val)
    if num_fmt == "bullet":
        return True, "bullet", ilvl_val
    return True, "number", ilvl_val


class NumberingHelper:
    def __init__(self, doc: Document) -> None:
        self.numid_to_abstract: Dict[int, int] = {}
        self.abstract_levels: Dict[int, Dict[int, str]] = {}
        self._parse_numbering(doc)

    def _parse_numbering(self, doc: Document) -> None:
        try:
            numbering = doc.part.numbering_part._element
        except Exception:
            return
        for num in numbering.findall("w:num", NSMAP):
            num_id = num.get(qn("w:numId"))
            abstract = num.find("w:abstractNumId", NSMAP)
            if num_id is None or abstract is None:
                continue
            abs_val = abstract.get(qn("w:val"))
            try:
                self.numid_to_abstract[int(num_id)] = int(abs_val)
            except (TypeError, ValueError):
                continue
        for abs_num in numbering.findall("w:abstractNum", NSMAP):
            abs_id = abs_num.get(qn("w:abstractNumId"))
            if abs_id is None:
                continue
            levels: Dict[int, str] = {}
            for lvl in abs_num.findall("w:lvl", NSMAP):
                ilvl = lvl.get(qn("w:ilvl"))
                fmt = lvl.find("w:numFmt", NSMAP)
                if ilvl is None or fmt is None:
                    continue
                fmt_val = fmt.get(qn("w:val"), "")
                try:
                    levels[int(ilvl)] = fmt_val
                except ValueError:
                    continue
            try:
                self.abstract_levels[int(abs_id)] = levels
            except ValueError:
                continue

    def get_num_fmt(self, num_id: int, ilvl: int) -> str:
        abs_id = self.numid_to_abstract.get(num_id)
        if abs_id is None:
            return "decimal"
        return self.abstract_levels.get(abs_id, {}).get(ilvl, "decimal")


class DocxToMarkdownConverter:
    def __init__(
        self,
        doc: Document,
        zipf: zipfile.ZipFile,
        table_mode: str = "auto",
        strict: bool = False,
        debug: bool = False,
    ) -> None:
        self.doc = doc
        self.zipf = zipf
        self.table_mode = table_mode
        self.strict = strict
        self.debug = debug
        self.numbering = NumberingHelper(doc)
        self.chart_parser = ChartParser(zipf, strict=strict)
        self.hyperlink_rels = self._load_hyperlink_relationships()

    def _load_hyperlink_relationships(self) -> Dict[str, str]:
        rels: Dict[str, str] = {}
        for r_id, rel in self.doc.part.rels.items():
            if rel.reltype.endswith("/hyperlink"):
                rels[r_id] = rel.target_ref
        return rels

    def iter_block_items(self) -> List[Tuple[str, object]]:
        blocks: List[Tuple[str, object]] = []
        for child in self.doc.element.body:
            if child.tag == qn("w:p"):
                blocks.append(("p", Paragraph(child, self.doc)))
            elif child.tag == qn("w:tbl"):
                blocks.append(("tbl", Table(child, self.doc)))
        return blocks

    def convert(self) -> str:
        blocks = self.iter_block_items()
        lines: List[str] = []
        i = 0
        while i < len(blocks):
            block_type, block_obj = blocks[i]
            next_block = blocks[i + 1] if i + 1 < len(blocks) else None

            if block_type == "p":
                para: Paragraph = block_obj  # type: ignore

                # Caption directly before table: attach to table, skip now
                if next_block and next_block[0] == "tbl" and paragraph_is_caption(para):
                    caption_text = render_paragraph(para, self.hyperlink_rels, "md").strip()
                    table_md = self.render_table(next_block[1], caption_text)  # type: ignore
                    self._append_block(lines, table_md)
                    i += 2
                    continue

                if paragraph_is_code(para):
                    code_lines: List[str] = []
                    while i < len(blocks) and blocks[i][0] == "p" and paragraph_is_code(
                        blocks[i][1]  # type: ignore
                    ):
                        code_para: Paragraph = blocks[i][1]  # type: ignore
                        code_text = get_paragraph_text_plain(code_para)
                        code_lines.append(code_text)
                        i += 1
                    code_block = self.render_code_block(code_lines)
                    self._append_block(lines, code_block)
                    continue

                text = render_paragraph(para, self.hyperlink_rels, "md")
                chart_rids = find_chart_rids(para)

                if text.strip():
                    heading_level = paragraph_is_heading(para)
                    if heading_level is not None:
                        text = f"{'#' * heading_level} {text.strip()}"
                    is_list, list_type, level = get_list_info(para, self.numbering)
                    if is_list:
                        indent = "  " * level
                        bullet = "-" if list_type == "bullet" else "1."
                        list_line = f"{indent}{bullet} {text.strip()}"
                        self._append_list_line(lines, list_line)
                    else:
                        self._append_block(lines, text)

                for r_id in chart_rids:
                    chart_data = self.chart_parser.chart_for_rid(r_id)
                    chart_md = chart_data.to_markdown()
                    self._append_block(lines, chart_md)

                i += 1
                continue

            if block_type == "tbl":
                table_md = self.render_table(block_obj)
                self._append_block(lines, table_md)
                i += 1
                continue

            i += 1

        return "\n".join(lines).rstrip() + "\n"

    def render_code_block(self, code_lines: Sequence[str]) -> str:
        body = "\n".join(code_lines)
        return "```text\n" + body + "\n```"

    def render_table(self, table: Table, caption: Optional[str] = None) -> str:
        grid, column_count, has_merge, has_multiline = build_table_grid(
            table,
            self.doc,
            self.hyperlink_rels,
            self.chart_parser,
            self.strict,
        )

        if column_count == 0:
            return ""

        force_html = self.table_mode == "html"
        force_pipe = self.table_mode == "pipe"
        use_html = force_html or (
            self.table_mode == "auto"
            and (has_merge or has_multiline or column_count > 12)
        )

        if force_pipe and (has_merge or column_count > 12):
            if self.strict:
                raise ValueError("Table too complex for pipe mode")
            use_html = True

        if use_html:
            table_text = render_table_html(grid)
        else:
            table_text = render_table_pipe(grid)

        if caption:
            caption_line = f"**{caption.strip()}**"
            return caption_line + "\n" + table_text
        return table_text

    def _append_block(self, lines: List[str], block: str) -> None:
        if not block:
            return
        if lines and lines[-1] != "":
            lines.append("")
        lines.extend(block.split("\n"))

    def _append_list_line(self, lines: List[str], line: str) -> None:
        if not lines:
            lines.append(line)
            return
        # If previous line is a list item, keep contiguous
        if lines[-1].lstrip().startswith("-") or re.match(r"\s*\d+\.\s", lines[-1]):
            lines.append(line)
        else:
            lines.append("")
            lines.append(line)


def find_chart_rids(paragraph: Paragraph) -> List[str]:
    chart_elems = paragraph._p.findall(".//c:chart", NSMAP)
    r_ids = []
    for elem in chart_elems:
        r_id = elem.get(qn("r:id"))
        if r_id:
            r_ids.append(r_id)
    return r_ids


def build_table_grid(
    table: Table,
    doc: Document,
    rels: Dict[str, str],
    chart_parser: ChartParser,
    strict: bool,
) -> Tuple[List[List[Optional[Cell]]], int, bool, bool]:
    tbl_elem = table._tbl
    grid_cols = tbl_elem.findall("w:tblGrid/w:gridCol", NSMAP)
    column_count = len(grid_cols)

    rows_xml = tbl_elem.findall("w:tr", NSMAP)
    if column_count == 0:
        column_count = max(
            (
                sum(
                    int(tc.find("./w:tcPr/w:gridSpan", NSMAP).get(qn("w:val"), "1"))
                    if tc.find("./w:tcPr/w:gridSpan", NSMAP) is not None
                    else 1
                    for tc in tr.findall("w:tc", NSMAP)
                )
                for tr in rows_xml
            ),
            default=0,
        )

    grid: List[List[Optional[Cell]]] = []
    vmerge_map: Dict[int, Cell] = {}
    has_merge = False
    has_multiline = False

    for row_idx, tr in enumerate(rows_xml):
        row_cells: List[Optional[Cell]] = [None] * column_count
        col_idx = 0
        extended_cells: set[int] = set()

        tcs = tr.findall("w:tc", NSMAP)
        for tc in tcs:
            # Skip filled positions
            while col_idx < column_count and row_cells[col_idx] is not None:
                col_idx += 1
            if col_idx >= column_count:
                break

            tc_pr = tc.find("w:tcPr", NSMAP)
            grid_span = 1
            vmerge_elem = None
            if tc_pr is not None:
                span_elem = tc_pr.find("w:gridSpan", NSMAP)
                if span_elem is not None:
                    try:
                        grid_span = int(span_elem.get(qn("w:val"), "1"))
                    except ValueError:
                        grid_span = 1
                vmerge_elem = tc_pr.find("w:vMerge", NSMAP)

            if grid_span > 1:
                has_merge = True

            vmerge_val = None
            if vmerge_elem is not None:
                vmerge_val = vmerge_elem.get(qn("w:val"))

            is_vmerge_continue = vmerge_elem is not None and vmerge_val != "restart"

            if is_vmerge_continue:
                top_cell = vmerge_map.get(col_idx)
                if top_cell is None:
                    # Unexpected; treat as empty standalone cell
                    if strict:
                        raise ValueError("vMerge continuation without a start cell")
                    top_cell = Cell(row_idx, col_idx, 1, grid_span, "", "")
                else:
                    if id(top_cell) not in extended_cells:
                        top_cell.rowspan += 1
                        extended_cells.add(id(top_cell))
                        has_merge = True
                for offset in range(grid_span):
                    if col_idx + offset < column_count:
                        row_cells[col_idx + offset] = top_cell
                        vmerge_map[col_idx + offset] = top_cell
                col_idx += grid_span
                continue

            cell_md, cell_html, cell_multiline = render_cell_content(
                tc, doc, rels, chart_parser, strict
            )
            if cell_multiline:
                has_multiline = True

            cell = Cell(
                row=row_idx,
                col=col_idx,
                rowspan=1,
                colspan=grid_span,
                md=cell_md,
                html=cell_html,
            )

            for offset in range(grid_span):
                if col_idx + offset < column_count:
                    row_cells[col_idx + offset] = cell
                    # If this is not a vMerge restart, clear any existing mapping
                    if vmerge_elem is None:
                        vmerge_map.pop(col_idx + offset, None)

            if vmerge_elem is not None:
                for offset in range(grid_span):
                    if col_idx + offset < column_count:
                        vmerge_map[col_idx + offset] = cell

            col_idx += grid_span

        grid.append(row_cells)

    return grid, column_count, has_merge, has_multiline


def render_cell_content(
    tc,
    doc: Document,
    rels: Dict[str, str],
    chart_parser: ChartParser,
    strict: bool,
) -> Tuple[str, str, bool]:
    parts_md: List[str] = []
    parts_html: List[str] = []
    has_multiline = False

    for child in tc:
        if child.tag == qn("w:p"):
            paragraph = Paragraph(child, doc)
            text_md = render_paragraph(paragraph, rels, "md")
            text_html = render_paragraph(paragraph, rels, "html")
            if "\n" in text_md:
                text_md = text_md.replace("\n", "<br>")
                has_multiline = True
            chart_rids = find_chart_rids(paragraph)
            if text_md.strip():
                parts_md.append(text_md)
            if text_html.strip():
                parts_html.append(text_html)
            for r_id in chart_rids:
                chart_data = chart_parser.chart_for_rid(r_id)
                md_chart = chart_data.to_markdown()
                if "\n" in md_chart:
                    md_chart = md_chart.replace("\n", "<br>")
                    has_multiline = True
                parts_md.append(md_chart)
                parts_html.append(chart_data.to_html())
        elif child.tag == qn("w:tbl"):
            if strict:
                raise ValueError("Nested tables are not supported")
            parts_md.append("<!-- NESTED TABLE omitted -->")
            parts_html.append("<!-- NESTED TABLE omitted -->")

    if len(parts_md) > 1:
        has_multiline = True
    if any("<br>" in part for part in parts_md):
        has_multiline = True

    md = "<br>".join(parts_md)
    html_text = "<br>".join(parts_html)

    return md, html_text, has_multiline


def render_table_html(grid: List[List[Optional[Cell]]]) -> str:
    lines: List[str] = ["<table>"]
    if not grid:
        lines.append("</table>")
        return "\n".join(lines)

    lines.append("  <thead>")
    header_row = grid[0]
    lines.append("    <tr>")
    for col_idx, cell in enumerate(header_row):
        if cell is None or cell.row != 0 or cell.col != col_idx:
            continue
        attrs = []
        if cell.colspan > 1:
            attrs.append(f"colspan=\"{cell.colspan}\"")
        if cell.rowspan > 1:
            attrs.append(f"rowspan=\"{cell.rowspan}\"")
        attr_str = " " + " ".join(attrs) if attrs else ""
        lines.append(f"      <th{attr_str}>{cell.html}</th>")
    lines.append("    </tr>")
    lines.append("  </thead>")
    lines.append("  <tbody>")

    for row_idx, row in enumerate(grid[1:], start=1):
        lines.append("    <tr>")
        for col_idx, cell in enumerate(row):
            if cell is None or cell.row != row_idx or cell.col != col_idx:
                continue
            attrs = []
            if cell.colspan > 1:
                attrs.append(f"colspan=\"{cell.colspan}\"")
            if cell.rowspan > 1:
                attrs.append(f"rowspan=\"{cell.rowspan}\"")
            attr_str = " " + " ".join(attrs) if attrs else ""
            lines.append(f"      <td{attr_str}>{cell.html}</td>")
        lines.append("    </tr>")
    lines.append("  </tbody>")
    lines.append("</table>")
    return "\n".join(lines)


def render_table_pipe(grid: List[List[Optional[Cell]]]) -> str:
    if not grid:
        return ""
    header_row = grid[0]
    headers: List[str] = []
    for col_idx in range(len(header_row)):
        cell = header_row[col_idx]
        if cell is None or cell.row != 0 or cell.col != col_idx:
            headers.append("")
            continue
        headers.append(escape_pipe(cell.md))
    lines = ["| " + " | ".join(headers) + " |"]
    lines.append("| " + " | ".join(["---"] * len(headers)) + " |")

    for row_idx, row in enumerate(grid[1:], start=1):
        row_cells: List[str] = []
        for col_idx in range(len(row)):
            cell = row[col_idx]
            if cell is None or cell.row != row_idx or cell.col != col_idx:
                row_cells.append("")
                continue
            row_cells.append(escape_pipe(cell.md))
        lines.append("| " + " | ".join(row_cells) + " |")
    return "\n".join(lines)


def parse_args(argv: Optional[Sequence[str]] = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Convert .docx to Markdown")
    parser.add_argument("input", help="Input .docx file")
    parser.add_argument("-o", "--output", help="Output .md file")
    parser.add_argument(
        "--table-mode",
        choices=["auto", "html", "pipe"],
        default="auto",
        help="Table rendering mode",
    )
    parser.add_argument("--strict", action="store_true", help="Raise on unsupported constructs")
    parser.add_argument("--debug", action="store_true", help="Enable debug logging")
    return parser.parse_args(argv)


def convert_docx_to_md(
    input_path: str,
    output_path: str,
    table_mode: str,
    strict: bool,
    debug: bool,
) -> None:
    setup_logging(debug)
    logging.info("Reading %s", input_path)
    doc = Document(input_path)
    with zipfile.ZipFile(input_path) as zipf:
        converter = DocxToMarkdownConverter(
            doc=doc,
            zipf=zipf,
            table_mode=table_mode,
            strict=strict,
            debug=debug,
        )
        markdown = converter.convert()
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(markdown)
    logging.info("Wrote %s", output_path)


def main(argv: Optional[Sequence[str]] = None) -> int:
    args = parse_args(argv)
    output = args.output
    if not output:
        if args.input.lower().endswith(".docx"):
            output = args.input[:-5] + ".md"
        else:
            output = args.input + ".md"
    convert_docx_to_md(
        input_path=args.input,
        output_path=output,
        table_mode=args.table_mode,
        strict=args.strict,
        debug=args.debug,
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
