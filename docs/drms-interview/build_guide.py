"""Build the DRMS Word/HTML/PDF interview guide. Run from any directory.

Requires python-docx, Pillow and BeautifulSoup4. --pdf also needs Chrome/Edge.
This standalone builder preserves the separately authored donation guide.
"""

from __future__ import annotations

import html
import math
import re
from pathlib import Path

from bs4 import BeautifulSoup, NavigableString
from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor
from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "DRMS_Project_Interview_Guide.md"
BLUE = "163D68"
TEAL = "087F8C"
INK = "243448"
MUTED = "536579"


from diagrams import make_diagrams


def inline(value):
    value = html.escape(value, quote=True)
    value = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', value)
    value = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", value)
    value = re.sub(r"`([^`]+)`", r"<code>\1</code>", value)
    return value


def markdown_to_html(value):
    lines = value.splitlines()
    output, i, heading_id = [], 0, 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        if line.startswith("```"):
            block = []
            i += 1
            while i < len(lines) and not lines[i].startswith("```"):
                block.append(lines[i])
                i += 1
            output.append("<pre><code>"+html.escape("\n".join(block))+"</code></pre>")
            i += 1
            continue
        match = re.match(r"^(#{1,6})\s+(.*)$", line)
        if match:
            level = len(match.group(1))
            heading_id += 1
            output.append(f'<h{level} id="heading_{heading_id}">{inline(match.group(2))}</h{level}>')
            i += 1
            continue
        if line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-+:?", c) for c in cells):
                    rows.append(cells)
                i += 1
            output.append("<table><thead><tr>"+"".join("<th>"+inline(c)+"</th>" for c in rows[0])+"</tr></thead><tbody>")
            for cells in rows[1:]:
                output.append("<tr>"+"".join("<td>"+inline(c)+"</td>" for c in cells)+"</tr>")
            output.append("</tbody></table>")
            continue
        img = re.fullmatch(r"!\[([^\]]*)\]\(([^)]+)\)", line)
        if img:
            output.append(f'<figure><img alt="{html.escape(img.group(1))}" src="{html.escape(img.group(2))}"></figure>')
            i += 1
            continue
        if line.startswith(">"):
            items = []
            while i < len(lines) and lines[i].startswith(">"):
                items.append(lines[i].lstrip("> "))
                i += 1
            output.append("<blockquote><p>"+"<br>".join(inline(x) for x in items)+"</p></blockquote>")
            continue
        if re.match(r"^(- |\d+\. )", line):
            ordered = not line.startswith("- ")
            tag = "ol" if ordered else "ul"
            items = []
            while i < len(lines) and re.match(r"^(\d+\. )" if ordered else r"^- ", lines[i]):
                item = re.sub(r"^(?:- |\d+\. )", "", lines[i])
                item = item.replace("[ ]", "☐")
                items.append("<li>"+inline(item)+"</li>")
                i += 1
            output.append(f"<{tag}>"+"".join(items)+f"</{tag}>")
            continue
        paragraph = [line]
        i += 1
        while i < len(lines) and lines[i].strip() and not re.match(r"^(#|\||```|>|- |\d+\. |!\[)", lines[i]):
            paragraph.append(lines[i])
            i += 1
        output.append("<p>"+inline(" ".join(paragraph))+"</p>")
    return "\n".join(output)


def shade(cell, fill):
    pr = cell._tc.get_or_add_tcPr()
    elem = OxmlElement("w:shd")
    elem.set(qn("w:fill"), fill)
    pr.append(elem)


def add_link(paragraph, label, target):
    link = OxmlElement("w:hyperlink")
    if target.startswith("#"):
        link.set(qn("w:anchor"), target[1:])
    else:
        rel = paragraph.part.relate_to(target,
            "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink",
            is_external=True)
        link.set(qn("r:id"), rel)
    run = OxmlElement("w:r")
    props = OxmlElement("w:rPr")
    color = OxmlElement("w:color")
    color.set(qn("w:val"), TEAL)
    props.append(color)
    underline = OxmlElement("w:u")
    underline.set(qn("w:val"), "single")
    props.append(underline)
    run.append(props)
    text = OxmlElement("w:t")
    text.text = label
    run.append(text)
    link.append(run)
    paragraph._p.append(link)


def append_inline(paragraph, node, bold=False, italic=False):
    if isinstance(node, NavigableString):
        run = paragraph.add_run(str(node))
        run.bold, run.italic = bold, italic
        return
    if node.name == "a":
        add_link(paragraph, node.get_text(), node.get("href", ""))
    elif node.name == "br":
        paragraph.add_run().add_break()
    elif node.name == "code":
        run = paragraph.add_run(node.get_text())
        run.font.name = "Consolas"
        run.font.size = Pt(9)
    else:
        for child in node.children:
            append_inline(paragraph, child, bold or node.name in ("strong", "b"),
                          italic or node.name in ("em", "i"))


def field(paragraph, instruction):
    run = paragraph.add_run()
    elem = OxmlElement("w:fldSimple")
    elem.set(qn("w:instr"), instruction)
    run._r.addnext(elem)


def make_docx(soup):
    doc = Document()
    section = doc.sections[0]
    section.page_width, section.page_height = Inches(8.27), Inches(11.69)
    section.top_margin = Inches(.7)
    section.bottom_margin = Inches(.65)
    section.left_margin = section.right_margin = Inches(.72)
    section.header_distance = section.footer_distance = Inches(.3)

    styles = doc.styles
    normal = styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(10.5)
    normal.font.color.rgb = RGBColor.from_string(INK)
    normal.paragraph_format.line_spacing = 1.12
    normal.paragraph_format.space_after = Pt(7)
    normal.paragraph_format.widow_control = True
    for style_name, size, color in (("Title", 36, BLUE), ("Heading 1", 21, BLUE),
                                    ("Heading 2", 14, TEAL), ("Heading 3", 11.5, BLUE)):
        st = styles[style_name]
        st.font.name = "Calibri"
        st.font.size = Pt(size)
        st.font.color.rgb = RGBColor.from_string(color)
        st.font.bold = True
        st.paragraph_format.keep_with_next = True
        st.paragraph_format.space_before = Pt(14)
        st.paragraph_format.space_after = Pt(7)

    section.different_first_page_header_footer = True
    header = section.header.paragraphs[0]
    header.text = "DRMS FLOOD DASHBOARD  /  INTERVIEW PREPARATION"
    header.runs[0].font.size = Pt(8)
    header.runs[0].font.color.rgb = RGBColor.from_string(MUTED)
    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    footer.add_run("Code-verified edition  |  ")
    field(footer, "PAGE")
    footer.add_run(" / ")
    field(footer, "NUMPAGES")
    for run in footer.runs:
        run.font.size = Pt(8)
        run.font.color.rgb = RGBColor.from_string(MUTED)

    # Cover page and a compact linked navigation page.
    doc.add_paragraph("PROJECT INTERVIEW PLAYBOOK", "Subtitle")
    doc.add_paragraph("DRMS Flood\nPlanning Dashboard", "Title")
    p = doc.add_paragraph("Explain your work. Understand your stack.\nHandle the next question.")
    p.paragraph_format.space_after = Pt(25)
    for run in p.runs:
        run.font.size = Pt(17)
        run.font.color.rgb = RGBColor.from_string(TEAL)
    doc.add_paragraph("REACT  ·  FASTAPI  ·  XGBOOST  ·  GEOSPATIAL DATA")
    doc.add_paragraph("160 interview questions with answered follow-ups\n12 extended mock-interview conversations\n2 architecture and request-flow diagrams\nVerified facts, technology explanations and practice exercises")
    doc.add_paragraph("Prepared for Ajay\n30 October 2026")
    note = doc.add_paragraph()
    note.add_run("CODE-VERIFIED PROJECT EDITION\n").bold = True
    note.add_run("Based on the flood dashboard source code and dataset. Personal ownership must be confirmed by you. Heuristic planning paths and the dedicated XGBoost endpoint are distinguished throughout.")
    note.paragraph_format.space_before = Pt(18)
    doc.add_page_break()

    doc.add_heading("Find your topic", 1)
    headings = [el for el in soup.find_all("h2") if re.match(r"^\d+\.", el.get_text())]
    for heading in headings:
        p = doc.add_paragraph()
        add_link(p, heading.get_text(), "#"+heading["id"])
    doc.add_paragraph("Start with verified facts, personal ownership, introductions and architecture. Practise the spoken answers and answered follow-ups aloud.")
    doc.add_paragraph("Answer rule: use completed-work language only for work you actually did. Use ‘I would’ for proposals. Replace bracketed fields with facts from your code.")
    doc.add_page_break()

    def write_paragraph(parent, node, style=None):
        p = parent.add_paragraph(style=style)
        for child in node.children:
            append_inline(p, child)
        return p

    bookmark_id = 1
    for el in soup.children:
        if isinstance(el, NavigableString):
            continue
        if el.name in ("h1", "h2", "h3"):
            if el.name == "h1":
                continue
            level = 1 if el.name == "h2" else (3 if re.match(r"Q\d{3}\.", el.get_text()) else 2)
            p = doc.add_heading(el.get_text(), level)
            if el.name == "h2" and re.match(r"^\d+\.", el.get_text()):
                p.paragraph_format.page_break_before = True
            start = OxmlElement("w:bookmarkStart")
            start.set(qn("w:id"), str(bookmark_id))
            start.set(qn("w:name"), el["id"])
            end = OxmlElement("w:bookmarkEnd")
            end.set(qn("w:id"), str(bookmark_id))
            p._p.insert(1 if p._p.pPr is not None else 0, start)
            p._p.append(end)
            bookmark_id += 1
        elif el.name == "p":
            write_paragraph(doc, el)
        elif el.name in ("ul", "ol"):
            for item in el.find_all("li", recursive=False):
                write_paragraph(doc, item, "List Number" if el.name == "ol" else "List Bullet")
        elif el.name == "blockquote":
            for item in el.find_all("p", recursive=False):
                p = write_paragraph(doc, item)
                p.paragraph_format.left_indent = Inches(.2)
                for run in p.runs:
                    run.italic = True
                    run.font.color.rgb = RGBColor.from_string(MUTED)
        elif el.name == "pre":
            p = doc.add_paragraph()
            p.paragraph_format.keep_together = True
            p.paragraph_format.left_indent = Inches(.12)
            p.paragraph_format.space_before = Pt(5)
            run = p.add_run(el.get_text())
            run.font.name = "Consolas"
            run.font.size = Pt(8.3)
            pr = p._p.get_or_add_pPr()
            sh = OxmlElement("w:shd")
            sh.set(qn("w:fill"), "F0F4F8")
            pr.append(sh)
        elif el.name == "figure":
            img = el.find("img")
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.add_run().add_picture(str(ROOT / img["src"]), width=Inches(6.65))
            caption = doc.add_paragraph(img["alt"])
            caption.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for run in caption.runs:
                run.font.size = Pt(8.5)
                run.italic = True
        elif el.name == "table":
            rows = el.find_all("tr")
            columns = len(rows[0].find_all(["th", "td"], recursive=False))
            table = doc.add_table(rows=0, cols=columns)
            table.alignment = WD_TABLE_ALIGNMENT.CENTER
            table.style = "Table Grid"
            for row_idx, row in enumerate(rows):
                cells = table.add_row().cells
                for cell, source_cell in zip(cells, row.find_all(["th", "td"], recursive=False)):
                    p = cell.paragraphs[0]
                    p.paragraph_format.space_after = Pt(5)
                    p.paragraph_format.space_before = Pt(4)
                    p.paragraph_format.line_spacing = 1.05
                    for child in source_cell.children:
                        append_inline(p, child)
                    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.TOP
                    for run in p.runs:
                        run.font.size = Pt(8.6 if columns >= 4 else 9)
                        if row_idx == 0:
                            run.bold = True
                            run.font.color.rgb = RGBColor(255, 255, 255)
                    if row_idx == 0:
                        shade(cell, BLUE)
                    elif row_idx % 2:
                        shade(cell, "F1F5FA")
                tr_pr = table.rows[-1]._tr.get_or_add_trPr()
                avoid_split = OxmlElement("w:cantSplit")
                tr_pr.append(avoid_split)
                if row_idx == 0:
                    repeat = OxmlElement("w:tblHeader")
                    tr_pr.append(repeat)
            doc.add_paragraph()

    doc.core_properties.title = "DRMS Flood Dashboard — Interview Preparation Guide"
    doc.core_properties.subject = "Code-verified disaster-relief dashboard interview questions and spoken answers"
    doc.core_properties.author = "Prepared for Ajay"
    doc.core_properties.keywords = "React, FastAPI, XGBoost, GeoJSON, disaster relief, interview"
    doc.save(ROOT / "DRMS_Project_Interview_Guide.docx")


def print_pdf():
    import os
    import shutil
    import subprocess
    import tempfile

    candidates = [
        Path(os.environ.get('PROGRAMFILES', 'C:/Program Files')) / 'Google/Chrome/Application/chrome.exe',
        Path(os.environ.get('PROGRAMFILES(X86)', 'C:/Program Files (x86)')) / 'Microsoft/Edge/Application/msedge.exe',
    ]
    browser = next((p for p in candidates if p.is_file()), None)
    if browser is None:
        raise RuntimeError('Chrome or Edge is required for --pdf; DOCX and HTML were built.')
    temp_root = Path(tempfile.gettempdir()).resolve()
    profile = Path(tempfile.mkdtemp(prefix='drms-guide-', dir=temp_root)).resolve()
    pdf = ROOT / 'DRMS_Project_Interview_Guide.pdf'
    try:
        result = subprocess.run([
            str(browser), '--headless=new', '--disable-gpu', '--no-first-run',
            '--no-sandbox', '--disable-gpu-sandbox', '--in-process-gpu',
            '--disable-software-rasterizer',
            '--disable-extensions', '--disable-background-networking',
            '--allow-file-access-from-files', '--no-pdf-header-footer',
            '--generate-pdf-document-outline',
            '--user-data-dir='+str(profile), '--print-to-pdf='+str(pdf),
            (ROOT / 'DRMS_Project_Interview_Guide.html').as_uri(),
        ], capture_output=True, timeout=60,
           creationflags=getattr(subprocess, 'CREATE_NO_WINDOW', 0))
        if result.returncode or not pdf.is_file() or pdf.stat().st_size < 100_000:
            raise RuntimeError('PDF printing failed: '+result.stderr.decode(errors='replace')[-1500:])
    finally:
        # Validate the resolved target before recursively removing this task's profile.
        assert profile.parent == temp_root and profile.name.startswith('drms-guide-')
        shutil.rmtree(profile, ignore_errors=True)


def main():
    import argparse
    import json

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--pdf', action='store_true', help='Also print HTML to PDF using Chrome/Edge')
    args = parser.parse_args()
    content = SOURCE.read_text(encoding='utf-8')
    questions = re.findall(r'^### Q(\d{3})\.', content, flags=re.MULTILINE)
    assert questions == [f'{i:03}' for i in range(1,161)], 'Question IDs must be complete and sequential.'
    assert len(re.findall(r'^### Chain \d+\.', content, flags=re.MULTILINE)) == 12
    make_diagrams()
    fragment = markdown_to_html(content)
    soup = BeautifulSoup(fragment, 'html.parser')
    chapters = [el for el in soup.find_all('h2') if re.match(r'^\d+\.',el.get_text())]
    assert len(chapters) == 16
    for el in chapters:
        el['class'] = 'chapter'
    for el in soup.find_all('h3'):
        if re.match(r'Q\d{3}\.',el.get_text()):
            el['class'] = 'question'
    for img in soup.find_all('img'):
        assert (ROOT / img['src']).is_file(), img['src']
    navigation = ''.join(f'<a href="#{h["id"]}">{html.escape(h.get_text())}</a>' for h in chapters)
    print_navigation = ('<section class="print-index"><h2>Find your topic</h2><ol>'+
                        ''.join(f'<li><a href="#{h["id"]}">{html.escape(h.get_text())}</a></li>' for h in chapters)+
                        '</ol><p>Start with Sections 1–3, then practise the questions and follow-up conversations aloud. '
                        'Use the personal-ownership placeholders only after filling in your actual work.</p></section>')
    html_fragment = str(soup)
    first_chapter = str(chapters[0])
    html_fragment = html_fragment.replace(first_chapter, print_navigation+first_chapter, 1)
    css = '''
    :root{color-scheme:light}*{box-sizing:border-box}
    body{margin:0;background:#edf2f7;color:#243448;font:16px/1.65 'Segoe UI',Arial,sans-serif}
    main{max-width:1100px;margin:24px auto;padding:48px 62px;background:white;border-radius:12px;box-shadow:0 4px 24px #163d6812}
    h1,h2,h3{color:#163d68;line-height:1.3;scroll-margin-top:24px}
    h1{font-size:40px}h2{margin-top:42px;font-size:27px;border-bottom:2px solid #dfebf4;padding-bottom:10px}
    h3{font-size:20px;margin-top:30px}.question{color:#087f8c}
    p{margin:12px 0 16px}li{margin:7px 0}a{color:#087f8c;text-underline-offset:3px}
    table{border-collapse:collapse;width:100%;font-size:14px;line-height:1.45;margin:22px 0}
    th,td{border:1px solid #d5dfeb;text-align:left;vertical-align:top;padding:10px}
    th{background:#163d68;color:white}tr:nth-child(even){background:#f1f5fa}
    figure{margin:28px 0}img{width:100%;height:auto}
    pre{background:#eff4f9;padding:16px;border-radius:6px;font:13px/1.55 Consolas,monospace;white-space:pre-wrap;overflow-wrap:anywhere}
    code{overflow-wrap:anywhere}blockquote{border-left:4px solid #087f8c;margin:22px 0;padding:4px 20px;background:#f2f8fa}
    nav{max-width:1100px;margin:24px auto 0;background:#163d68;padding:20px 28px;border-radius:12px}
    nav a{display:inline-block;margin:5px 16px 5px 0;color:white;font-size:14px}
    .hint{max-width:1100px;margin:20px auto;color:#536579;font-size:14px}.print-index{display:none}
    @media(max-width:700px){main{margin:12px;padding:22px}nav{margin:12px}h1{font-size:30px}table{font-size:11px}th,td{padding:6px}}
    @media print{
      @page{size:A4;margin:17mm 15mm 19mm;@bottom-center{content:'DRMS Interview Guide | ' counter(page);font:8pt Arial;color:#536579}}
      body{background:white;font:10pt/1.42 Arial,sans-serif;color:#243448}
      main{max-width:none;padding:0;margin:0;border-radius:0;box-shadow:none}
      nav,.hint{display:none}h1{font-size:29pt;margin:15mm 0 10mm}
      .print-index{display:block;break-before:page;break-after:page}.print-index h2{margin-top:0}
      .print-index ol{list-style:none;padding-left:0}
      .print-index li{margin:10pt 0}
      h2{font-size:18pt}h2.chapter{break-before:page;margin-top:0}
      h3{font-size:12pt;margin-top:18pt;break-after:avoid}
      p{orphans:3;widows:3;margin:7pt 0 10pt}
      table{font-size:8pt;line-height:1.35;table-layout:fixed}
      th,td{padding:6px;overflow-wrap:anywhere}thead{display:table-header-group}
      th{background:#e7edf6;color:#163d68}tr{break-inside:avoid}
      pre,figure{break-inside:avoid}pre{font-size:8pt}
      img{max-height:198mm;object-fit:contain}a{color:#087f8c}
    }
    '''
    page = ('<!doctype html><html lang="en"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            '<title>DRMS Project Interview Guide</title><style>'+css+'</style></head><body>'
            '<nav aria-label="Guide sections">'+navigation+'</nav><main>'+html_fragment+'</main>'
            '<p class="hint">Search Q001 through Q160 with browser Find. All answers and follow-ups are included in the Word and PDF copies.</p>'
            '</body></html>')
    (ROOT/'DRMS_Project_Interview_Guide.html').write_text(page,encoding='utf-8')
    make_docx(soup)
    if args.pdf:
        print_pdf()
    report = {'questions':len(questions),'extended_cross_question_chains':12,
              'numbered_sections':len(chapters),'source_words':len(content.split()),
              'files':{p.name:p.stat().st_size for p in ROOT.iterdir() if p.is_file()}}
    (ROOT/'build_report.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(report,indent=2))


if __name__ == '__main__':
    main()


