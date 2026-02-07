# DOCX to Markdown Converter

A Python 3.11+ CLI script that converts Word `.docx` documents to a single GitHub-flavored Markdown file, with strong handling of tables, code blocks, and embedded charts.

## Features
- Preserves headings, paragraphs, lists, and code blocks.
- Converts tables with proper handling of merged cells using HTML `<table>` when needed.
- Extracts DrawingML chart data and renders it as Markdown data tables.
- Ignores images while keeping caption text.

## Installation
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Usage
```bash
python docx_to_md.py input.docx -o output.md
```

### Options
- `--table-mode auto|html|pipe` (default: `auto`)
- `--strict` raise on unsupported constructs instead of inserting comments
- `--debug` verbose logging

### Examples
```bash
python docx_to_md.py hbg_sbg_prm_0.62.docx -o hbg_sbg_prm_0.62.md
python docx_to_md.py input.docx -o output.md --table-mode html
```

## Tests
```bash
pytest
```
