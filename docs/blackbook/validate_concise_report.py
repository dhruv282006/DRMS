"""Verify the exported report and compare every generated index entry to PDF pages."""
import json
import re
import sys
import unicodedata
from pathlib import Path
from zipfile import ZipFile
from lxml import etree
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / '.report-tools'))
import pymupdf

NS = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
W = '{' + NS['w'] + '}'
normalize = lambda s: re.sub(r'\s+', '', unicodedata.normalize('NFKC', s))


def main():
    pdf = pymupdf.open(HERE / 'DRMS_Group_54_Blackbook_Report_Concise.pdf')
    with ZipFile(HERE / 'DRMS_Group_54_Blackbook_Report_Concise.docx') as archive:
        assert archive.testzip() is None
        root = etree.fromstring(archive.read('word/document.xml'))
    summary = json.loads((HERE / 'build_summary_concise.json').read_text())
    bodies = [p.get_text(clip=pymupdf.Rect(45, 52, p.rect.width-40, 787), sort=True) for p in pdf]
    normalized = [normalize(s) for s in bodies]
    errors = []
    contents_pages = set()
    entries = []
    for p in root.xpath('//w:p', namespaces=NS):
        style = p.find('w:pPr/w:pStyle', NS)
        if style is None or style.get(W+'val') not in ('TOC1', 'TOC2', 'TOC3'):
            continue
        s = ''.join('\t' if e.tag == W+'tab' else (e.text or '')
                    for e in p.iter() if e.tag in (W+'t', W+'tab'))
        match = re.match(r'^(.*?)\t\s*([ivxlcdm]+|\d+)\s*$', s, re.I)
        if match:
            entries.append((match[1].strip(), match[2]))
    for i, body in enumerate(bodies):
        if any(t in body for t in ('TABLE OF CONTENTS', 'LIST OF FIGURES', 'LIST OF TABLES')):
            contents_pages.add(i)
    # Continuation pages contain several separate dotted index lines.
    for i, body in enumerate(bodies):
        if len(re.findall(r'\.{4,}', body)) >= 3:
            contents_pages.add(i)
    checks = []
    for title, listed in entries:
        matches = [i for i, text in enumerate(normalized)
                   if i not in contents_pages and normalize(title) in text]
        actual = []
        for i in matches:
            footer = pdf[i].get_text(clip=pymupdf.Rect(0, 785, 600, 842), sort=True)
            end = re.search(r'\|\s*([ivxlcdm]+|\d+)\s*$', footer.strip(), re.I)
            if end:
                actual.append(end[1])
        passed = listed in actual
        checks.append({'entry': title, 'listed': listed, 'actual': actual,
                       'pdf_pages': [i+1 for i in matches], 'pass': passed})
        if not passed:
            errors.append({'error': 'Index page mismatch', **checks[-1]})
    chapter_pages = [i+1 for i, body in enumerate(bodies)
                     if i not in contents_pages and re.match(r'^\s*CHAPTER\s+[1-8]\s*:', body)]
    if len(chapter_pages) != 8:
        errors.append({'error': 'Expected eight chapters', 'pages': chapter_pages})
    if not entries or not any(title == 'ABSTRACT' for title, _ in entries):
        errors.append({'error': 'Index must include the abstract and chapter/section entries'})
    for i, body in enumerate(bodies):
        if len(body.strip()) < 10 and not pdf[i].get_images():
            errors.append({'error': 'Blank page', 'page': i+1})
        for bad in ('Error! Bookmark', 'Error! Reference', 'No table of contents entries found'):
            if bad in body:
                errors.append({'error': bad, 'page': i+1})
    for caption in summary['figures_list']:
        pages = [i for i, body in enumerate(normalized)
                 if i not in contents_pages and normalize(caption) in body]
        if not any(pdf[i].get_images() for i in pages):
            errors.append({'error': 'Caption/image separated or missing', 'caption': caption})
    # Retain the exact original image payloads of all supplied supporting scans.
    source = pymupdf.open(r'C:\Users\ajayl\Downloads\DRMS_Group_54_Blackbook_Report (1).pdf')
    original_images = [source.extract_image(item[0])['image']
                       for i in (75, 76) for item in source[i].get_images(full=True)]
    asset_images = [p.read_bytes() for p in sorted((HERE/'assets').glob('appendix_*'))]
    if not all(im in asset_images for im in original_images):
        errors.append({'error': 'Supplied supporting image payload changed'})
    preview = HERE/'preview'
    font = ImageFont.truetype('C:/Windows/Fonts/arial.ttf', 18)
    for start in range(0, len(pdf), 12):
        sheet = Image.new('RGB', (1200, 1760), '#cbd3dc')
        draw = ImageDraw.Draw(sheet)
        for j, i in enumerate(range(start, min(start+12, len(pdf)))):
            pix = pdf[i].get_pixmap(matrix=pymupdf.Matrix(.65, .65))
            thumb = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
            thumb.thumbnail((390, 410))
            x, y = j%3*400+5, j//3*440+25
            sheet.paste(thumb, (x, y))
            draw.text((x, y-22), f'PDF page {i+1}', fill='black', font=font)
        sheet.save(preview/f'concise_sheet_{start+1:02}.png')
    result = {'pdf_pages': len(pdf), 'errors': errors,
              'chapter_start_pages': chapter_pages, 'index_entries_checked': len(checks),
              'figures_checked': summary['figures'], 'tables': summary['tables'],
              'supporting_documents_preserved': len(original_images),
              'fonts': sorted({font[3] for page in pdf for font in page.get_fonts()}),
              'index_checks': checks}
    (HERE/'validation_concise.json').write_text(json.dumps(result, indent=2), encoding='utf-8')
    print(json.dumps({k: v for k, v in result.items() if k != 'index_checks'}, indent=2))


if __name__ == '__main__':
    main()
