"""Build the editable blackbook in the formatting specified by the supplied VESIT template."""
from __future__ import annotations
import json
import re
from pathlib import Path
from docx import Document
from docx.enum.section import WD_SECTION_START
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Mm, Pt, RGBColor
from PIL import Image

HERE=Path(__file__).resolve().parent
ASSETS=HERE/'assets'
OUTPUT=HERE/'DRMS_Group_54_Blackbook_Report.docx'
CONTENT=HERE/'report_content.md'
SUMMARY=HERE/'build_summary.json'
FIGURE_MAX_HEIGHT=6.6
TABLE_CELL_SPACING=5
TITLE='Disaster Relief Management System (DRMS)'
STUDENTS=[('Dhruv Bajaj','D17-A / 03'),('Ankita Kukreja','D17-A / 36'),('Ajay Lakshawani','D17-A / 37')]
MENTOR='Ms. Prerna Solanke'
BLUE='193B5A'
doc=Document()
figures=[]
tables=[]

def style():
    s=doc.sections[0]
    s.page_width=Mm(210);s.page_height=Mm(297)
    s.left_margin=Inches(1.15);s.right_margin=Inches(.85)
    s.top_margin=Inches(.85);s.bottom_margin=Inches(.8)
    s.header_distance=Inches(.35);s.footer_distance=Inches(.35)
    normal=doc.styles['Normal']; normal.font.name='Times New Roman';normal.font.size=Pt(12)
    pf=normal.paragraph_format;pf.alignment=WD_ALIGN_PARAGRAPH.JUSTIFY;pf.line_spacing=1.5;pf.space_after=Pt(7)
    for name,size in [('Heading 1',20),('Heading 2',16),('Heading 3',14),('Heading 4',14)]:
        st=doc.styles[name];st.font.name='Times New Roman';st.font.size=Pt(size);st.font.bold=name!='Heading 4';st.font.color.rgb=RGBColor(0,0,0)
        st.paragraph_format.alignment=WD_ALIGN_PARAGRAPH.LEFT
        st.paragraph_format.line_spacing=1.15;st.paragraph_format.space_before=Pt(13);st.paragraph_format.space_after=Pt(9);st.paragraph_format.keep_with_next=True
    doc.styles['Heading 1'].paragraph_format.page_break_before=True
    for name in ['Front Heading','Figure Caption','Table Caption','Equation','Code Block']:
        if name not in doc.styles:doc.styles.add_style(name,1)
        st=doc.styles[name];st.font.name='Times New Roman';st.font.size=Pt(11 if 'Caption' in name else 12)
        st.paragraph_format.line_spacing=1.1;st.paragraph_format.space_after=Pt(8)
    st=doc.styles['Front Heading'];st.font.size=Pt(16);st.font.bold=True;st.paragraph_format.alignment=WD_ALIGN_PARAGRAPH.CENTER;st.paragraph_format.space_after=Pt(20)
    for name in ['Figure Caption','Table Caption']:
        st=doc.styles[name];st.paragraph_format.alignment=WD_ALIGN_PARAGRAPH.CENTER
    doc.styles['Table Caption'].font.bold=True;doc.styles['Table Caption'].paragraph_format.keep_with_next=True
    doc.styles['Code Block'].font.size=Pt(10)
    for name in ['TOC 1','TOC 2','TOC 3']:
        if name not in doc.styles:doc.styles.add_style(name,1)
        st=doc.styles[name];st.font.name='Times New Roman';st.font.size=Pt(11);st.paragraph_format.line_spacing=1.05;st.paragraph_format.space_after=Pt(4)
    # Theme font attributes take precedence over literal font names in Word.
    # Remove them so the departmental Times New Roman rule survives rendering.
    for st in doc.styles:
        if st.type in (1,2):
            st.font.name='Times New Roman'
            fonts=st.element.get_or_add_rPr().get_or_add_rFonts()
            for attr in ['asciiTheme','hAnsiTheme','eastAsiaTheme','cstheme','csTheme']:
                fonts.attrib.pop(qn('w:'+attr),None)
            for attr in ['ascii','hAnsi','eastAsia','cs']:
                fonts.set(qn('w:'+attr),'Times New Roman')
    doc.core_properties.title=TITLE+' — Capstone Project–II Blackbook'
    doc.core_properties.subject='Group 54 | Department of Computer Engineering | AY 2026–27'
    doc.core_properties.author='Dhruv Bajaj; Ankita Kukreja; Ajay Lakshawani'
    doc.core_properties.keywords='DRMS, flood risk, capstone, Group 54, VESIT'
    settings=doc.settings.element
    update=OxmlElement('w:updateFields');update.set(qn('w:val'),'true');settings.append(update)

def p(text='',style=None,center=False,bold=False,size=None):
    para=doc.add_paragraph(style=style)
    if center:para.alignment=WD_ALIGN_PARAGRAPH.CENTER
    run=para.add_run(text);run.bold=True if bold else None
    if size:run.font.size=Pt(size)
    return para

def field(para,instruction,placeholder=''):
    run=para.add_run();a=OxmlElement('w:fldChar');a.set(qn('w:fldCharType'),'begin');run._r.append(a)
    instr=OxmlElement('w:instrText');instr.set(qn('xml:space'),'preserve');instr.text=' '+instruction+' ';para.add_run()._r.append(instr)
    sep=OxmlElement('w:fldChar');sep.set(qn('w:fldCharType'),'separate');para.add_run()._r.append(sep)
    if placeholder:para.add_run(placeholder)
    end=OxmlElement('w:fldChar');end.set(qn('w:fldCharType'),'end');para.add_run()._r.append(end)

def footer(section,number=True,fmt='decimal'):
    section.header.is_linked_to_previous=False;section.footer.is_linked_to_previous=False
    h=section.header.paragraphs[0];h.alignment=WD_ALIGN_PARAGRAPH.CENTER
    r=h.add_run('VESIT | Department of Computer Engineering | Capstone Project–II | AY 2026–27');r.italic=True;r.font.size=Pt(9)
    fp=section.footer.paragraphs[0];fp.alignment=WD_ALIGN_PARAGRAPH.CENTER
    r=fp.add_run('Capstone Project–II Blackbook | Group 54 | Academic Year 2026–27');r.font.size=Pt(9)
    if number:
        fp.add_run('  |  ');field(fp,'PAGE')
        pg=section._sectPr.find(qn('w:pgNumType'))
        if pg is None:pg=OxmlElement('w:pgNumType');section._sectPr.append(pg)
        pg.set(qn('w:fmt'),fmt);pg.set(qn('w:start'),'1')

def page(title):
    pa=p(title,'Front Heading');pa.paragraph_format.page_break_before=True

def shade(cell,fill):
    sh=OxmlElement('w:shd');sh.set(qn('w:fill'),fill);cell._tc.get_or_add_tcPr().append(sh)

def table(caption,headers,rows,font=10.5,widths=None):
    if caption:p(caption,'Table Caption');tables.append(caption)
    tb=doc.add_table(rows=1, cols=len(headers));tb.alignment=WD_TABLE_ALIGNMENT.CENTER;tb.style='Table Grid';tb.autofit=False
    if widths:
        for cell,w in zip(tb.rows[0].cells,widths):cell.width=Inches(w)
        for col,w in zip(tb.columns,widths):col.width=Inches(w)
    else:
        for col in tb.columns:col.width=Inches(6.27/len(headers))
    for c,t in zip(tb.rows[0].cells,headers):
        c.text=str(t);shade(c,'E9EEF3')
        for run in c.paragraphs[0].runs:run.bold=True
    rep=OxmlElement('w:tblHeader');rep.set(qn('w:val'),'true');tb.rows[0]._tr.get_or_add_trPr().append(rep)
    for index,row in enumerate(rows):
        cells=tb.add_row().cells
        for c,t in zip(cells,row):c.text=str(t)
    for row in tb.rows:
        no_split=OxmlElement('w:cantSplit');row._tr.get_or_add_trPr().append(no_split)
        for c in row.cells:
            c.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
            for pa in c.paragraphs:
                pa.alignment=WD_ALIGN_PARAGRAPH.LEFT;pa.paragraph_format.line_spacing=1.08;pa.paragraph_format.space_after=Pt(TABLE_CELL_SPACING);pa.paragraph_format.space_before=Pt(TABLE_CELL_SPACING)
                for r in pa.runs:r.font.name='Times New Roman';r.font.size=Pt(font)
    doc.add_paragraph().paragraph_format.space_after=Pt(1)
    return tb

def figure(caption,filename):
    path=ASSETS/filename
    if not path.is_file():raise FileNotFoundError(path)
    im=Image.open(path);w,h=im.size
    maxw=6.24;maxh=FIGURE_MAX_HEIGHT
    width=min(maxw,maxh*w/h)
    pa=doc.add_paragraph();pa.alignment=WD_ALIGN_PARAGRAPH.CENTER;pa.paragraph_format.keep_with_next=True;pa.paragraph_format.line_spacing=1
    run=pa.add_run();run.add_picture(str(path),width=Inches(width))
    # Provide descriptive alt text in the drawing properties.
    for elem in run._r.iter():
        if elem.tag.endswith('}docPr'):elem.set('descr',caption)
    p(caption,'Figure Caption');figures.append(caption)

def signature(label):
    p('\n_______________________________',center=True)
    p(label,center=True)

def cover():
    footer(doc.sections[0],False)
    for txt,bold,size in [
        ('VIVEKANAND EDUCATION SOCIETY’S',True,14),('INSTITUTE OF TECHNOLOGY',True,14),
        ('An Autonomous Institute Affiliated to the University of Mumbai',False,11),
        ('DEPARTMENT OF COMPUTER ENGINEERING',True,13)]:
        pa=p(txt,center=True,bold=bold,size=size);pa.paragraph_format.line_spacing=1;pa.paragraph_format.space_after=Pt(7)
    pa=doc.add_paragraph();pa.alignment=WD_ALIGN_PARAGRAPH.CENTER;pa.paragraph_format.space_after=Pt(9);pa.add_run().add_picture(str(ASSETS/'vesit_logo.png'),height=Inches(1.03))
    for txt,size in [('CAPSTONE PROJECT–II',16),('PROJECT REPORT',14),('DISASTER RELIEF MANAGEMENT SYSTEM',17),('(DRMS)',16)]:
        pa=p(txt,center=True,bold=True,size=size);pa.paragraph_format.line_spacing=1.05;pa.paragraph_format.space_after=Pt(7)
    pa=p('A Data-Driven Intelligent Framework for Disaster Risk Assessment\nand Resource Allocation Optimization',center=True,size=12);pa.paragraph_format.line_spacing=1.1;pa.paragraph_format.space_after=Pt(13)
    for txt in ['Submitted in partial fulfilment of the requirements for the','Bachelor of Engineering (B.E.) Degree in Computer Engineering','Semester VII | Academic Year 2026–27','Group No. 54']:
        pa=p(txt,center=True,bold=txt.startswith('Bachelor') or txt.startswith('Group'),size=11);pa.paragraph_format.line_spacing=1;pa.paragraph_format.space_after=Pt(7)
    pa=p('Submitted by',center=True,bold=True);pa.paragraph_format.space_before=Pt(5);pa.paragraph_format.space_after=Pt(5)
    for name,roll in STUDENTS:
        pa=p(name+' — '+roll,center=True);pa.paragraph_format.line_spacing=1;pa.paragraph_format.space_after=Pt(6)
    pa=p('Project Mentor',center=True,bold=True);pa.paragraph_format.space_before=Pt(7);pa.paragraph_format.space_after=Pt(4)
    pa=p(MENTOR,center=True,bold=True);pa.paragraph_format.line_spacing=1;pa.paragraph_format.space_after=Pt(3)
    pa=p('Assistant Professor, Department of Computer Engineering',center=True,size=11);pa.paragraph_format.line_spacing=1;pa.paragraph_format.space_after=Pt(9)
    p('A. Y. 2026–27',center=True,bold=True)

def frontmatter():
    section=doc.add_section(WD_SECTION_START.NEW_PAGE);footer(section,True,'lowerRoman')
    p('CERTIFICATE','Front Heading')
    p('VIVEKANAND EDUCATION SOCIETY’S\nINSTITUTE OF TECHNOLOGY',center=True,bold=True,size=14)
    p('An Autonomous Institute Affiliated to the University of Mumbai\nDepartment of Computer Engineering',center=True)
    p('This is to certify that Dhruv Bajaj (D17-A / 03), Ankita Kukreja (D17-A / 36) and Ajay Lakshawani (D17-A / 37), members of Group 54 of Fourth Year Computer Engineering, have carried out the project entitled “'+TITLE+'” as part of Capstone Project–II for Semester VII during Academic Year 2026–27 under the guidance of '+MENTOR+', Assistant Professor, Department of Computer Engineering.')
    p('The report is submitted in partial fulfilment of the requirements for the Bachelor of Engineering (B.E.) Degree in Computer Engineering.')
    table('', ['Programme Outcomes','Grade / assessment'],[['PO1–PO11, PSO1 and PSO2','________________________']],widths=[4.3,1.9])
    signature(MENTOR+'\nProject Mentor')
    p('Date: ____________________    Place: Mumbai')
    page('PROJECT REPORT APPROVAL')
    p('For the Bachelor of Engineering (Computer Engineering)',center=True,bold=True)
    p('The project report entitled “'+TITLE+'” submitted by Dhruv Bajaj (D17-A / 03), Ankita Kukreja (D17-A / 36) and Ajay Lakshawani (D17-A / 37), Group 54, is presented for approval towards the Bachelor of Engineering Degree in Computer Engineering for Academic Year 2026–27.')
    for title in ['Internal Examiner','External Examiner','Head of the Department','Principal']:
        pa=p('\n________________________________\n'+title);pa.alignment=WD_ALIGN_PARAGRAPH.RIGHT;pa.paragraph_format.line_spacing=1.15;pa.paragraph_format.space_after=Pt(16)
    p('Date: ____________________\nPlace: ____________________')
    page('DECLARATION')
    p('We declare that this written submission represents our ideas in our own words and that, wherever the ideas or words of others have been included, the original sources have been adequately cited and referenced. We declare that we have adhered to the principles of academic honesty and integrity and have not knowingly misrepresented, fabricated or falsified ideas, data, facts or sources in this submission.')
    p('The supplied research manuscript, reproduced figures, external literature and repository evidence have been identified in the report. Reported research findings, newly reproduced software checks, estimates and proposed extensions are distinguished. We understand that violations of academic integrity may lead to disciplinary action under the applicable institutional rules.')
    for name,roll in STUDENTS:signature(name+' — '+roll)
    p('Date: ____________________\nPlace: Mumbai')
    page('ACKNOWLEDGEMENT')
    p('We express our sincere gratitude to our project mentor, '+MENTOR+', Assistant Professor in the Department of Computer Engineering, for her guidance and suggestions in shaping the Disaster Relief Management System and its research direction.')
    p('We thank Vivekanand Education Society’s Institute of Technology, the Principal, the Head of the Department and the teaching and non-teaching staff of the Department of Computer Engineering for providing an academic environment in which this capstone work could be developed and presented.')
    p('We acknowledge the researchers and organizations whose methods, publications and disaster-related data inform the project. Their contributions are cited in the report. We are also grateful to our families and peers for their encouragement during the project and documentation work.')
    p('The project has helped us connect data engineering, machine learning, software integration and responsible communication of analytical results. We appreciate the opportunity to develop these skills through Capstone Project–II.')
    p('\nDhruv Bajaj\nAnkita Kukreja\nAjay Lakshawani\nGroup 54 | D17-A',center=True,bold=True)
    page('COURSE OUTCOMES AND PROJECT MAPPING')
    p('The course outcomes below follow the supplied Capstone Project–II template [12]. The evidence column connects them to DRMS; mapping strengths indicate relevance and are not grades or certified attainment.')
    cos=[
        ('CO1','Implement and integrate all modules of the proposed system effectively.','React/FastAPI, data, maps and planning-module integration.'),
        ('CO2','Perform testing, debugging, validation and performance optimization of the developed solution.','Local API checks, invariants, browser evidence and build review.'),
        ('CO3','Analyze project outcomes using appropriate engineering tools and metrics.','Data profiling, scoring formulas and study-metric reconciliation.'),
        ('CO4','Demonstrate deployment readiness, usability, security, scalability and sustainability considerations.','Architecture review, constraints and sustainability improvement plan.'),
        ('CO5','Analyze, interpret and present research outcomes effectively using appropriate research methodologies, analytical tools and presentation techniques.','Assam manuscript review, attributed figures and limitations.'),
        ('CO6','Present and defend the complete project professionally through demonstrations, presentations and comprehensive technical documentation.','Blackbook, workflow diagrams, screenshots and reproducible evidence.')]
    table('Table F.1: Course outcomes and DRMS evidence',['CO','Course outcome','Project connection'],cos,widths=[.5,3.3,2.4])
    page('CO–PO–PSO MAPPING')
    p('Proposed project mapping, using the template scale: 3 = high correlation; 2 = moderate; 1 = low; — = no direct correlation. The mentor may revise this mapping during evaluation.')
    mapping=[['CO1',2,3,3,'—',3,'—','—','—',3,'—',2,3,3],['CO2',2,3,2,3,3,'—','—','—',2,'—',2,3,2],['CO3',2,3,2,3,3,'—','—','—','—',2,2,3,2],['CO4',2,2,3,2,3,2,3,2,'—','—',3,3,3],['CO5',2,3,'—',3,3,'—','—',2,'—',3,2,2,2],['CO6','—','—','—','—',2,'—','—',2,3,3,2,2,2]]
    table('Table F.2: CO–PO–PSO correlation matrix',['CO']+[f'PO{x}' for x in range(1,12)]+['PSO1','PSO2'],mapping,font=8.0)
    p('Project-specific justification',bold=True,size=14)
    p('Problem analysis and engineering design are reflected in district-data integration, feature preparation and API contracts. Engineering-tool use is reflected in Python, React, geospatial visualization and local verification. Teamwork and communication are supported by the integrated project demonstration and this report. Social responsibility and sustainability are addressed through data boundaries, explicit uncertainty and the assessment in Section 7.7. Deployment-related mappings indicate consideration of those topics; they do not certify production readiness.')
    page('TABLE OF CONTENTS')
    field(p(), 'TOC \\o "1-3" \\h \\z \\u','The table of contents is generated from the report headings.')
    page('LIST OF FIGURES')
    field(p(),'TOC \\h \\z \\t "Figure Caption,1"','The list of figures is generated from the numbered captions.')
    page('LIST OF TABLES')
    field(p(),'TOC \\h \\z \\t "Table Caption,1"','The list of tables is generated from the numbered captions.')
    page('LIST OF ABBREVIATIONS')
    table('', ['Abbreviation','Meaning'],[
        ['API','Application Programming Interface'],['ASGI','Asynchronous Server Gateway Interface'],['CSV','Comma-Separated Values'],['DFSI','Dataset indicator named DFSI; expansion requires original provenance'],['DRMS','Disaster Relief Management System'],['GIS','Geographic Information System'],['GeoJSON','Geographic JavaScript Object Notation'],['IDRN','India Disaster Resource Network'],['IFI','India Flood Inventory'],['IMD','India Meteorological Department'],['ML','Machine Learning'],['NIDM','National Institute of Disaster Management'],['ORS','OpenRouteService'],['SDG','Sustainable Development Goal'],['SHAP','SHapley Additive exPlanations'],['UI','User Interface'],['UT','Union Territory'],['XGBoost','Extreme Gradient Boosting']],widths=[1.2,5.0])
    page('ABSTRACT')
    abstract='''Flood-response planning requires decision-makers to connect hazard information with population exposure, district priorities and limited relief capacity. The Disaster Relief Management System addresses this integration problem through a district-oriented planning prototype. The project combines a React interface, FastAPI services, local tabular and geographic data, a dedicated machine-learning prediction endpoint and rule-based response modules. Users can select a state, inspect severity maps and alerts, examine estimated resource gaps, explore dispatch routes and export a planning report.

The reviewed repository contains 816 source records with 40 columns. Runtime cleaning retains 732 unique district/state pairs across 37 source geographic labels. A twelve-feature XGBoost regression pipeline estimates numerical severity, while the main dashboard uses a separate historical-severity adjustment with simulated rainfall. Weighted ranking and severity-ordered greedy allocation provide inspectable planning outputs. The supplied research manuscript contributes an Assam study of 33 districts using classification, clustering and model explanation; its findings and images are distinguished from the current web implementation.

Local verification passed 23 API and data checks, and the frontend production build completed successfully. These results establish execution of the prototype workflow, rather than independent predictive accuracy or field effectiveness. Principal limitations include incomplete source provenance, estimated inventories, inconsistent scoring paths and limited research-study class support. The work provides a foundation for integrated disaster planning, with future priorities in consistent data contracts, independent validation, verified operational inventories and constrained allocation.'''
    for para in abstract.split('\n\n'):p(para)
    p('Keywords: disaster management; flood risk; XGBoost; geospatial dashboard; resource allocation; decision support.',bold=True)
    (HERE/'sources'/'abstract_word_count.txt').write_text(str(len(abstract.split())),encoding='utf-8')

def runtime_tests():
    e=json.loads((HERE/'evidence.json').read_text())
    rows=[]
    for t in e['tests']:
        method=t.get('method','Invariant')
        requirement=t['requirement']
        # Keep the report readable while the complete request details remain in evidence.json.
        rows.append([t['id'],requirement,method,str(t['expected']),str(t['actual']),t['result']])
    table('Table 6.1: Offline API checks and data-invariant results on 19 November 2026',['ID','Scenario','Method','Expected','Observed','Result'],rows,font=9.7,widths=[.43,2.35,.6,.94,.91,.65])

def timings():
    e=json.loads((HERE/'evidence.json').read_text());ids=['T03','T05','T09','T11','T12','T15','T16']
    rows=[[t['path'],f"{t['elapsed_ms']:.2f}",'Single offline TestClient request'] for t in e['tests'] if t['id'] in ids]
    table('Table 7.1: Selected single-request local elapsed times',['Route','Elapsed, ms','Interpretation'],rows,widths=[3.1,1,2.1])

def content():
    section=doc.add_section(WD_SECTION_START.NEW_PAGE);footer(section,True,'decimal')
    lines=CONTENT.read_text(encoding='utf-8').splitlines()
    i=0
    while i<len(lines):
        line=lines[i].strip()
        if not line:i+=1;continue
        if line=='@runtime_tests':runtime_tests();i+=1;continue
        if line=='@timing_table':timings();i+=1;continue
        if line.startswith('@table '):
            caption=line[7:];i+=1;rows=[]
            while i<len(lines) and lines[i].startswith('|'):
                cells=[c.strip() for c in lines[i].strip().strip('|').split('|')]
                if not all(re.fullmatch(':?-+:?',c) for c in cells):rows.append(cells)
                i+=1
            table(caption,rows[0],rows[1:]);continue
        m=re.match(r'^!\[(.+)\]\(([^)]+)\)$',line)
        if m:figure(m.group(1),m.group(2));i+=1;continue
        m=re.match(r'^(#{1,4})\s+(.+)$',line)
        if m:
            level=len(m.group(1));doc.add_heading(m.group(2),level=level);i+=1;continue
        paragraphs=[line];i+=1
        while i<len(lines) and lines[i].strip() and not re.match(r'^(#|@|!\[|\|)',lines[i]):paragraphs.append(lines[i].strip());i+=1
        para=p(' '.join(paragraphs))
        if line.startswith('[') and re.match(r'^\[\d+\]',line):
            para.paragraph_format.line_spacing=1.15;para.paragraph_format.space_after=Pt(12)

def validate():
    text='\n'.join(x.text for x in doc.paragraphs)
    assert len([x for x in doc.paragraphs if x.style.name=='Heading 1' and x.text.startswith('CHAPTER')])==8
    assert len(figures)==len(set(figures))
    assert len(tables)==len(set(tables))
    assert all(name in text for name,_ in STUDENTS)
    assert 'Ms. Prerna Solanke' in text
    assert 200<=int((HERE/'sources'/'abstract_word_count.txt').read_text())<=300
    for para in doc.paragraphs:
        assert '[ENTER' not in para.text
    doc.save(OUTPUT)
    result={'docx':OUTPUT.name,'chapters':8,'figures':len(figures),'tables':len(tables),'paragraphs':len(doc.paragraphs),'abstract_words':int((HERE/'sources'/'abstract_word_count.txt').read_text()),'body_words':len(CONTENT.read_text(encoding='utf-8').split()),'figures_list':figures,'tables_list':tables}
    SUMMARY.write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in result.items() if not isinstance(v,list)},indent=2))

if __name__=='__main__':
    style();cover();frontmatter();content();validate()
