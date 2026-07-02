#!/usr/bin/env python3
"""Extract common office/source files into a JSON summary for PPT generation."""

from __future__ import annotations

import argparse
import csv
import json
import re
import subprocess
import sys
import zipfile
from pathlib import Path
from typing import Any
from xml.etree import ElementTree as ET


XML_NS = {
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
    "w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
}


def clean_text(value: str | None) -> str:
    if not value:
        return ""
    return re.sub(r"\s+", " ", value).strip()


def natural_key(path: str) -> list[Any]:
    return [int(part) if part.isdigit() else part for part in re.split(r"(\d+)", path)]


def xml_root(zf: zipfile.ZipFile, name: str) -> ET.Element | None:
    try:
        return ET.fromstring(zf.read(name))
    except Exception:
        return None


def drawing_text(root: ET.Element) -> list[str]:
    return [clean_text(node.text) for node in root.findall(".//a:t", XML_NS) if clean_text(node.text)]


def word_paragraph_text(paragraph: ET.Element) -> str:
    parts = [node.text or "" for node in paragraph.findall(".//w:t", XML_NS)]
    return clean_text("".join(parts))


def extract_markdown(path: Path) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8", errors="replace")
    headings = []
    for match in re.finditer(r"^(#{1,6})\s+(.+?)\s*$", text, re.MULTILINE):
        headings.append({"level": len(match.group(1)), "text": clean_text(match.group(2))})
    tables = [line for line in text.splitlines() if line.count("|") >= 2][:20]
    images = re.findall(r"!\[[^\]]*\]\(([^)]+)\)", text)
    return {
        "type": "markdown",
        "path": str(path),
        "headings": headings[:80],
        "table_line_count": len(tables),
        "table_preview": tables[:10],
        "images": images[:40],
        "text_preview": clean_text(text[:4000]),
    }


def extract_text(path: Path) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8", errors="replace")
    lines = [clean_text(line) for line in text.splitlines() if clean_text(line)]
    return {
        "type": "text",
        "path": str(path),
        "line_count": len(lines),
        "lines_preview": lines[:80],
        "text_preview": clean_text(text[:4000]),
    }


def extract_csv(path: Path, max_rows: int = 30) -> dict[str, Any]:
    rows: list[list[str]] = []
    total = 0
    with path.open("r", encoding="utf-8-sig", errors="replace", newline="") as fh:
        reader = csv.reader(fh)
        for row in reader:
            total += 1
            if len(rows) < max_rows:
                rows.append(row)
    return {
        "type": "csv",
        "path": str(path),
        "row_count": total,
        "column_count": max((len(row) for row in rows), default=0),
        "header": rows[0] if rows else [],
        "rows_preview": rows[:max_rows],
    }


def extract_docx(path: Path) -> dict[str, Any]:
    result: dict[str, Any] = {"type": "docx", "path": str(path)}
    with zipfile.ZipFile(path) as zf:
        root = xml_root(zf, "word/document.xml")
        if root is None:
            result["error"] = "word/document.xml not found or unreadable"
            return result

        paragraphs = []
        for paragraph in root.findall(".//w:p", XML_NS):
            text = word_paragraph_text(paragraph)
            if not text:
                continue
            style = paragraph.find(".//w:pStyle", XML_NS)
            style_name = style.attrib.get(f"{{{XML_NS['w']}}}val") if style is not None else None
            paragraphs.append({"text": text, "style": style_name})

        tables = []
        for table in root.findall(".//w:tbl", XML_NS):
            rows = []
            for tr in table.findall(".//w:tr", XML_NS):
                cells = [word_paragraph_text(tc) for tc in tr.findall("./w:tc", XML_NS)]
                if any(cells):
                    rows.append(cells)
            if rows:
                tables.append({"row_count": len(rows), "column_count": max(map(len, rows)), "preview": rows[:12]})

        media = [name for name in zf.namelist() if name.startswith("word/media/")]
        result.update(
            {
                "paragraph_count": len(paragraphs),
                "paragraphs_preview": paragraphs[:120],
                "tables": tables[:20],
                "image_count": len(media),
                "images": media[:40],
            }
        )
    return result


def xlsx_shared_strings(zf: zipfile.ZipFile) -> list[str]:
    root = xml_root(zf, "xl/sharedStrings.xml")
    if root is None:
        return []
    values = []
    for si in root:
        parts = [node.text or "" for node in si.findall(".//{*}t")]
        values.append(clean_text("".join(parts)))
    return values


def xlsx_cell_value(cell: ET.Element, shared: list[str]) -> str:
    cell_type = cell.attrib.get("t")
    if cell_type == "inlineStr":
        return clean_text("".join(node.text or "" for node in cell.findall(".//{*}t")))
    value = cell.find("./{*}v")
    if value is None or value.text is None:
        return ""
    if cell_type == "s":
        try:
            return shared[int(value.text)]
        except Exception:
            return value.text
    return clean_text(value.text)


def extract_xlsx_zip(path: Path, max_rows: int = 30) -> dict[str, Any]:
    with zipfile.ZipFile(path) as zf:
        shared = xlsx_shared_strings(zf)
        sheet_files = sorted(
            [name for name in zf.namelist() if re.match(r"xl/worksheets/sheet\d+\.xml$", name)],
            key=natural_key,
        )
        sheets = []
        for idx, sheet_name in enumerate(sheet_files, start=1):
            root = xml_root(zf, sheet_name)
            if root is None:
                continue
            rows = []
            total_rows = 0
            max_cols = 0
            for row in root.findall(".//{*}row"):
                values = [xlsx_cell_value(cell, shared) for cell in row.findall("./{*}c")]
                if any(values):
                    total_rows += 1
                    max_cols = max(max_cols, len(values))
                    if len(rows) < max_rows:
                        rows.append(values)
            sheets.append(
                {
                    "name": f"Sheet{idx}",
                    "xml_path": sheet_name,
                    "non_empty_rows": total_rows,
                    "max_columns_seen": max_cols,
                    "rows_preview": rows,
                }
            )
    return {"type": "xlsx", "path": str(path), "engine": "zip-xml", "sheets": sheets}


def extract_xlsx(path: Path) -> dict[str, Any]:
    try:
        from openpyxl import load_workbook  # type: ignore
    except Exception:
        return extract_xlsx_zip(path)

    workbook = load_workbook(path, data_only=True, read_only=True)
    sheets = []
    for sheet in workbook.worksheets:
        rows = []
        non_empty = 0
        for row in sheet.iter_rows(values_only=True):
            values = ["" if value is None else str(value) for value in row]
            while values and values[-1] == "":
                values.pop()
            if not values:
                continue
            non_empty += 1
            if len(rows) < 30:
                rows.append(values)
        sheets.append(
            {
                "name": sheet.title,
                "max_row": sheet.max_row,
                "max_column": sheet.max_column,
                "non_empty_rows": non_empty,
                "rows_preview": rows,
            }
        )
    workbook.close()
    return {"type": "xlsx", "path": str(path), "engine": "openpyxl", "sheets": sheets}


def extract_pptx(path: Path) -> dict[str, Any]:
    slides = []
    with zipfile.ZipFile(path) as zf:
        slide_files = sorted(
            [name for name in zf.namelist() if re.match(r"ppt/slides/slide\d+\.xml$", name)],
            key=natural_key,
        )
        for slide_no, slide_name in enumerate(slide_files, start=1):
            root = xml_root(zf, slide_name)
            if root is None:
                continue
            texts = drawing_text(root)
            pic_count = len(root.findall(".//p:pic", XML_NS))
            graphic_frames = len(root.findall(".//p:graphicFrame", XML_NS))
            slides.append(
                {
                    "slide": slide_no,
                    "text": texts[:80],
                    "picture_count": pic_count,
                    "graphic_frame_count": graphic_frames,
                }
            )
    return {"type": "pptx", "path": str(path), "slide_count": len(slides), "slides": slides}


def extract_pdf(path: Path) -> dict[str, Any]:
    try:
        completed = subprocess.run(
            ["pdftotext", "-layout", str(path), "-"],
            check=True,
            capture_output=True,
            text=True,
            timeout=60,
        )
        text = completed.stdout
        return {
            "type": "pdf",
            "path": str(path),
            "engine": "pdftotext",
            "text_preview": clean_text(text[:6000]),
            "char_count": len(text),
        }
    except Exception as exc:
        return {"type": "pdf", "path": str(path), "error": f"PDF text extraction unavailable: {exc}"}


def extract_file(path: Path) -> dict[str, Any]:
    suffix = path.suffix.lower()
    try:
        if suffix in {".md", ".markdown"}:
            return extract_markdown(path)
        if suffix in {".txt", ".log"}:
            return extract_text(path)
        if suffix == ".csv":
            return extract_csv(path)
        if suffix in {".xlsx", ".xlsm"}:
            return extract_xlsx(path)
        if suffix == ".docx":
            return extract_docx(path)
        if suffix == ".pptx":
            return extract_pptx(path)
        if suffix == ".pdf":
            return extract_pdf(path)
        return {"type": "unsupported", "path": str(path), "suffix": suffix}
    except Exception as exc:
        return {"type": "error", "path": str(path), "error": str(exc)}


def collect_files(paths: list[Path]) -> list[Path]:
    files: list[Path] = []
    supported = {".md", ".markdown", ".txt", ".log", ".csv", ".xlsx", ".xlsm", ".docx", ".pptx", ".pdf"}
    for path in paths:
        if path.is_dir():
            for child in sorted(path.rglob("*")):
                if child.is_file() and child.suffix.lower() in supported:
                    files.append(child)
        elif path.is_file():
            files.append(path)
    return files


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", nargs="+", help="Files or folders to extract")
    parser.add_argument("--out", help="Write JSON summary to this path")
    args = parser.parse_args()

    input_paths = [Path(value).expanduser() for value in args.inputs]
    files = collect_files(input_paths)
    summary = {"file_count": len(files), "files": [extract_file(path) for path in files]}
    payload = json.dumps(summary, ensure_ascii=False, indent=2)

    if args.out:
        out = Path(args.out)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(payload + "\n", encoding="utf-8")
    else:
        print(payload)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
