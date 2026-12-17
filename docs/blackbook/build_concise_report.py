"""Build the condensed edition while keeping the original report reproducible."""
import json
import re
import sys
from pathlib import Path
from docx.shared import Pt
from docx.oxml.ns import qn
import build_report as report

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / '.report-tools'))


def extract_supporting_documents():
    expected = ['appendix_conference_certificate.png', 'appendix_review_sheet_1.png',
                'appendix_review_sheet_2.jpeg', 'appendix_review_comments.jpeg']
    if all((report.ASSETS / name).is_file() for name in expected):
        return expected
    import pymupdf
    source = Path(r'C:\Users\ajayl\Downloads\DRMS_Group_54_Blackbook_Report (1).pdf')
    names = ['appendix_conference_certificate', 'appendix_review_sheet_1',
             'appendix_review_sheet_2', 'appendix_review_comments']
    with pymupdf.open(source) as pdf:
        images = [pdf.extract_image(item[0]) for i in (75, 76)
                  for item in pdf[i].get_images(full=True)]
        assert len(images) == len(names), 'Check the supplied appendix before rebuilding.'
        for name, item in zip(names, images):
            target = report.ASSETS / (name + '.' + item['ext'])
            target.write_bytes(item['image'])
    return names


def main():
    extract_supporting_documents()
    report.OUTPUT = report.HERE / 'DRMS_Group_54_Blackbook_Report_Concise.docx'
    report.CONTENT = report.HERE / 'report_content_concise.md'
    report.SUMMARY = report.HERE / 'build_summary_concise.json'
    report.FIGURE_MAX_HEIGHT = 4.65
    report.TABLE_CELL_SPACING = 3
    original_table = report.table
    column_widths = {
        'Table 2.1': [1.35, 2.05, 2.8],
        'Table 3.1': [.55, 3.0, 2.65],
        'Table 3.3': [1.1, 2.9, 2.2],
        'Table 4.2': [.55, 3.7, 1.95],
        'Table 5.3': [2.85, 1.75, 1.6],
        'Table 7.6': [2.0, .55, .55, .65, 2.45],
    }
    def compact_table(caption, headers, rows, font=10.5, widths=None):
        key = caption.split(':')[0]
        return original_table(caption, headers, rows, font=font,
                              widths=widths or column_widths.get(key))
    report.table = compact_table
    report.style()
    report.doc.styles['Normal'].paragraph_format.space_after = Pt(4)
    for name in ['Heading 1', 'Heading 2', 'Heading 3', 'Heading 4']:
        pf = report.doc.styles[name].paragraph_format
        pf.space_before = Pt(9)
        pf.space_after = Pt(6)
    report.cover()
    report.frontmatter()
    abstract_style = report.doc.styles.add_style('Abstract Heading', 1)
    abstract_style.base_style = report.doc.styles['Front Heading']
    for paragraph in report.doc.paragraphs:
        if paragraph.text == 'ABSTRACT':
            paragraph.style = abstract_style
    # Keep the main index to chapter/section level. Detailed subheadings remain
    # in the chapters and PDF navigation without adding a third index page.
    for field in report.doc.element.iter(qn('w:instrText')):
        if 'TOC' in field.text and '\\o' in field.text:
            field.text = ' TOC \\o "1-2" \\h \\z \\t "Abstract Heading,1" '
    # The provided PDF includes presentation evidence, so the declaration and
    # evidence register in this edition acknowledge the certificate.
    for paragraph in report.doc.paragraphs:
        if paragraph.text.startswith('The supplied research manuscript, reproduced figures'):
            paragraph.text = ('The supplied research manuscript, reproduced figures, conference '
                              'presentation certificate, review sheets and repository evidence '
                              'are identified in this report. Research findings, software checks, '
                              'estimates and proposed extensions are distinguished. We understand '
                              'that violations of academic integrity may lead to disciplinary '
                              'action under the applicable institutional rules.')
    report.content()
    for paragraph in report.doc.paragraphs:
        if re.match(r'^\[\d+\]', paragraph.text):
            paragraph.paragraph_format.space_after = Pt(5)
    report.validate()


if __name__ == '__main__':
    main()
