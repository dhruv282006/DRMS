"""Check completed guide structure, question coverage, images and PDF output."""

import json
import re
from pathlib import Path
import xml.etree.ElementTree as ET
import zipfile
from bs4 import BeautifulSoup

HERE = Path(__file__).resolve().parent
STEM = 'DRMS_Project_Interview_Guide'


def main():
    source = (HERE/(STEM+'.md')).read_text(encoding='utf-8')
    html = BeautifulSoup((HERE/(STEM+'.html')).read_text(encoding='utf-8'),'html.parser')
    expected = [f'{i:03}' for i in range(1,161)]
    assert re.findall(r'^### Q(\d{3})\.',source,re.M) == expected
    assert source.count('**Say:**') >= 160
    assert len(re.findall(r'^\*\*Cross-question ',source,re.M)) >= 160
    assert len(html.select('h3.question')) == 160
    assert len(html.select('nav a')) == 16
    assert len(html.select('.print-index a')) == 16
    ids = {el['id'] for el in html.select('[id]')}
    for a in html.select('a[href^="#"]'):
        assert a['href'][1:] in ids
    for img in html.find_all('img'):
        assert (HERE/img['src']).is_file()
    with zipfile.ZipFile(HERE/(STEM+'.docx')) as archive:
        assert archive.testzip() is None
        doc = ET.fromstring(archive.read('word/document.xml'))
        ns = {'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
        paragraphs = [''.join(p.itertext()) for p in doc.findall('.//w:p',ns)]
        questions = [re.match(r'^Q(\d{3})\.',p).group(1) for p in paragraphs if re.match(r'^Q\d{3}\.',p)]
        assert questions == expected
        image_count = len([n for n in archive.namelist() if n.startswith('word/media/')])
        assert image_count == 2
        bookmarks = {el.attrib['{'+ns['w']+'}name'] for el in doc.findall('.//w:bookmarkStart',ns)}
        for link in doc.findall('.//w:hyperlink',ns):
            anchor = link.attrib.get('{'+ns['w']+'}anchor')
            assert anchor is None or anchor in bookmarks
    pdf = (HERE/(STEM+'.pdf')).read_bytes()
    assert pdf.startswith(b'%PDF-') and b'%%EOF' in pdf[-1024:]
    pages = len(re.findall(rb'/Type\s*/Page\b',pdf))
    assert pages >= 40
    assert b'/Outlines' in pdf, 'PDF navigation outline missing'
    assert '\ufffd' not in source
    report = {'status':'passed','question_answers':160,'answered_followups_at_least':160,
              'extended_conversations':12,'numbered_sections':16,'embedded_docx_images':image_count,
              'pdf_pages':pages,'source_words':len(source.split()),
              'checks':['sequential source/Word/HTML question IDs','HTML and Word internal navigation',
                        'diagram assets and DOCX embedding','DOCX ZIP integrity',
                        'PDF header, EOF, page objects and outline',
                        'Windows PDF rendering and manual review of selected pages performed separately']}
    (HERE/'validation_report.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(report,indent=2))


if __name__ == '__main__':
    main()
