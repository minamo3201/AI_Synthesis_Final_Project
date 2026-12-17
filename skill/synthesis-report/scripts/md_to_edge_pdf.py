#!/usr/bin/env python3
"""Render the project's small Markdown subset to PDF using installed Edge.

This is a no-install Windows fallback for PDF page-count validation. It does
not convert the DOCX; it renders the same Markdown source to a separate PDF.
Supported blocks match the report writer: headings, paragraphs, lists, simple
tables, local images, and explicit page breaks.
"""
from __future__ import annotations

import argparse
import base64
import html
import mimetypes
import re
import subprocess
import tempfile
import time
from pathlib import Path
from urllib.parse import quote


def inline(text: str) -> str:
    text = html.escape(text, quote=False)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    text = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r'<a href="\2">\1</a>', text)
    return text


def normalize_table_rows(rows: list[list[str]]) -> list[list[str]]:
    if not rows:
        return rows
    width = len(rows[0])
    normalized = [rows[0]]
    for row in rows[1:]:
        if len(row) > width:
            row = row[:width - 1] + [" | ".join(row[width - 1:])]
        elif len(row) < width:
            row = row + [""] * (width - len(row))
        normalized.append(row)
    return normalized


def image_data(path: Path) -> str:
    mime = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
    return f"data:{mime};base64,{base64.b64encode(path.read_bytes()).decode('ascii')}"


def render_html(source: Path) -> str:
    lines = source.read_text(encoding="utf-8-sig").splitlines()
    base = source.parent
    body: list[str] = []
    paragraph: list[str] = []

    def flush() -> None:
        if paragraph:
            body.append("<p>" + inline(" ".join(x.strip() for x in paragraph)) + "</p>")
            paragraph.clear()

    i = 0
    while i < len(lines):
        raw = lines[i]
        line = raw.strip()
        if not line:
            flush(); i += 1; continue
        if line == "<!-- pagebreak -->":
            flush(); body.append('<div class="pagebreak"></div>'); i += 1; continue
        if line.startswith("```") or line.startswith("~~~"):
            flush()
            fence = line[:3]
            i += 1
            code_lines = []
            while i < len(lines) and not lines[i].strip().startswith(fence):
                code_lines.append(lines[i]); i += 1
            if i < len(lines):
                i += 1
            body.append("<pre><code>" + html.escape("\n".join(code_lines)) + "</code></pre>")
            continue
        heading = re.match(r"^(#{1,3})\s+(.*)$", line)
        if heading:
            flush(); level = len(heading.group(1))
            tag = "h1" if level == 1 else "h2" if level == 2 else "h3"
            body.append(f"<{tag}>{inline(heading.group(2))}</{tag}>")
            i += 1; continue
        image = re.match(r"^!\[(.*?)\]\((.*?)\)(?:\{width=([\d.]+)\})?$", line)
        if image:
            flush()
            target = (base / image.group(2)).resolve()
            if not target.is_file():
                raise FileNotFoundError(f"image referenced by Markdown is missing: {image.group(2)}")
            width_cm = float(image.group(3)) if image.group(3) else 15.0
            alt = html.escape(image.group(1), quote=True)
            body.append(f'<figure><img src="{image_data(target)}" alt="{alt}" style="width:{width_cm}cm"><figcaption>{inline(image.group(1))}</figcaption></figure>')
            i += 1; continue
        if line.startswith("|"):
            flush(); rows: list[list[str]] = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                current = lines[i].strip()
                if not re.match(r"^\|[\s:|\-]+\|$", current):
                    rows.append([cell.strip() for cell in current.strip("|").split("|")])
                i += 1
            if rows:
                rows = normalize_table_rows(rows)
                header = rows[0]
                table = ["<table><thead><tr>"]
                table.extend(f"<th>{inline(cell)}</th>" for cell in header)
                table.append("</tr></thead><tbody>")
                for row in rows[1:]:
                    table.append("<tr>" + "".join(f"<td>{inline(cell)}</td>" for cell in row) + "</tr>")
                table.append("</tbody></table>")
                body.append("".join(table))
            continue
        item = re.match(r"^(-|\d+\.)\s+(.*)$", line)
        if item:
            flush(); ordered = item.group(1)[0].isdigit(); tag = "ol" if ordered else "ul"
            entries = []
            while i < len(lines):
                match = re.match(r"^\s*(-|\d+\.)\s+(.*)$", lines[i].strip())
                if not match or match.group(1)[0].isdigit() != ordered: break
                entries.append("<li>" + inline(match.group(2)) + "</li>"); i += 1
            body.append(f"<{tag}>" + "".join(entries) + f"</{tag}>")
            continue
        paragraph.append(raw); i += 1
    flush()
    css = """@page{size:A4;margin:18mm 22mm}body{font-family:Arial,'Malgun Gothic',sans-serif;font-size:10pt;line-height:1.25;color:#18252d}h1{font-size:20pt;color:#162b48;margin:0 0 14pt}h2{font-size:14pt;color:#006d70;margin:18pt 0 7pt;break-after:avoid}h3{font-size:11.5pt;color:#162b48;margin:14pt 0 5pt;break-after:avoid}p{margin:0 0 6pt}table{border-collapse:collapse;width:100%;margin:10pt 0;break-inside:avoid;font-size:9pt}th,td{border:0.6pt solid #87939c;padding:5pt;vertical-align:top}th{background:#d9ebeb;text-align:left}figure{margin:8pt auto 4pt;text-align:center;break-inside:avoid}img{max-width:100%;height:auto}figcaption{font-size:9pt;color:#47596b;margin-top:3pt}li{margin:0 0 3pt}a{color:#075a75;overflow-wrap:anywhere}code{font-family:Consolas,monospace;font-size:9pt}pre{white-space:pre-wrap;overflow-wrap:anywhere;background:#f2f4f6;padding:7pt;font-size:8.5pt;break-inside:avoid}.pagebreak{break-before:page}"""
    return '<!doctype html><html lang="ko"><meta charset="utf-8"><title>' + html.escape(source.stem) + '</title><style>' + css + '</style><body>' + "\n".join(body) + "</body></html>"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("markdown", type=Path)
    ap.add_argument("pdf", type=Path)
    ap.add_argument("--edge", type=Path, help="Edge executable; auto-detected on Windows by default")
    ap.add_argument("--timeout", type=int, default=120)
    ap.add_argument("--settle-timeout", type=int, default=15)
    args = ap.parse_args()
    source = args.markdown.resolve(); output = args.pdf.resolve()
    edge = args.edge
    if edge is None:
        candidates = [Path("C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"), Path("C:/Program Files/Microsoft/Edge/Application/msedge.exe")]
        edge = next((x for x in candidates if x.is_file()), None)
    if edge is None or not edge.is_file():
        raise SystemExit("Microsoft Edge executable not found; specify --edge")
    output.parent.mkdir(parents=True, exist_ok=True)
    cache = Path(".cache/edge-pdf-render").resolve(); cache.mkdir(parents=True, exist_ok=True)
    html_path = cache / f"{source.stem}.html"
    html_path.write_text(render_html(source), encoding="utf-8", newline="\n")
    profile = Path(tempfile.mkdtemp(prefix="edge-profile-", dir=cache)).resolve()
    command = [str(edge), "--headless", "--disable-gpu", "--disable-extensions", "--no-first-run", "--no-pdf-header-footer", f"--user-data-dir={profile}", f"--print-to-pdf={output}", html_path.as_uri()]
    started = time.monotonic()
    try:
        proc = subprocess.run(command, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=args.timeout, check=False)
    except subprocess.TimeoutExpired as e:
        raise SystemExit(f"Edge exceeded {args.timeout}s timeout; no retry. stdout={e.stdout!r} stderr={e.stderr!r}")
    deadline = time.monotonic() + args.settle_timeout
    previous_size = -1; stable = 0
    while time.monotonic() < deadline:
        if output.is_file() and output.stat().st_size > 1024:
            size = output.stat().st_size
            stable = stable + 1 if size == previous_size else 0
            if stable >= 2: break
            previous_size = size
        time.sleep(0.5)
    if proc.returncode != 0:
        raise SystemExit(f"Edge exit={proc.returncode}; stderr={proc.stderr[-2000:]}")
    if not output.is_file() or output.stat().st_size <= 1024:
        raise SystemExit(f"Edge returned exit=0 but did not produce a stable PDF; stderr={proc.stderr[-2000:]}")
    print(f"pdf={output} bytes={output.stat().st_size} elapsed_seconds={time.monotonic()-started:.2f}")
    if proc.stderr.strip(): print("edge_stderr=" + proc.stderr[-2000:])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
