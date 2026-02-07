import os
import zipfile

import pytest
from docx import Document
from docx.enum.style import WD_STYLE_TYPE

from docx_to_md import DocxToMarkdownConverter


@pytest.fixture()
def temp_docx(tmp_path):
    def _make(doc: Document, name: str = "sample.docx") -> str:
        path = tmp_path / name
        doc.save(path)
        return str(path)

    return _make


def ensure_style(doc: Document, name: str, style_type) -> None:
    if name not in [s.name for s in doc.styles]:
        doc.styles.add_style(name, style_type)


def test_table_caption_attached(temp_docx):
    doc = Document()
    ensure_style(doc, "Caption", WD_STYLE_TYPE.PARAGRAPH)
    cap = doc.add_paragraph("Table 1: Change log")
    cap.style = "Caption"
    table = doc.add_table(rows=1, cols=2)
    table.cell(0, 0).text = "Col A"
    table.cell(0, 1).text = "Col B"

    path = temp_docx(doc, "caption.docx")
    with zipfile.ZipFile(path) as zipf:
        converter = DocxToMarkdownConverter(Document(path), zipf)
        md = converter.convert()

    lines = md.splitlines()
    idx = lines.index("**Table 1: Change log**")
    assert lines[idx + 1].startswith("|")


def test_code_block_grouping(temp_docx):
    doc = Document()
    ensure_style(doc, "Code", WD_STYLE_TYPE.PARAGRAPH)
    p1 = doc.add_paragraph("line 1")
    p1.style = "Code"
    p2 = doc.add_paragraph("line 2")
    p2.style = "Code"

    path = temp_docx(doc, "code.docx")
    with zipfile.ZipFile(path) as zipf:
        converter = DocxToMarkdownConverter(Document(path), zipf)
        md = converter.convert()

    assert "```text" in md
    assert "line 1" in md
    assert "line 2" in md


def test_merged_table_uses_html(temp_docx):
    doc = Document()
    table = doc.add_table(rows=2, cols=2)
    table.cell(0, 0).text = "A"
    table.cell(0, 1).text = "B"
    table.cell(1, 0).text = "C"
    table.cell(1, 1).text = "D"
    # Horizontal merge first row
    table.cell(0, 0).merge(table.cell(0, 1))

    path = temp_docx(doc, "merge.docx")
    with zipfile.ZipFile(path) as zipf:
        converter = DocxToMarkdownConverter(Document(path), zipf)
        md = converter.convert()

    assert "<table>" in md
    assert "colspan=\"2\"" in md
