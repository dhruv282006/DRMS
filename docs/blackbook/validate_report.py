"""Inspect the Word-generated PDF for fields, pagination and image/caption placement."""
import json
import re
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
sys.path.insert(0,str(ROOT/'.report-tools'))
import pymupdf

def main():
    pdf=pymupdf.open(HERE/'DRMS_Group_54_Blackbook_Report.pdf')
    preview=HERE/'preview';preview.mkdir(exist_ok=True)
    pages=[];errors=[];chapter_pages=[]
    for i,page in enumerate(pdf):
        text=page.get_text(sort=True)
        # Header and footer are outside the principal text region.
        body=page.get_text(clip=pymupdf.Rect(50,53,page.rect.width-45,page.rect.height-54),sort=True)
        pages.append({'page':i+1,'body_chars':len(body),'first_lines':body.splitlines()[:4],'images':len(page.get_images())})
        for bad in ['Error! Bookmark not defined','Error! Reference source not found','No table of contents entries found','[ENTER THE APPROVED']:
            if bad in text:errors.append({'page':i+1,'error':bad})
        if len(body.strip())<10:errors.append({'page':i+1,'error':'Nearly blank page'})
        if re.search(r'^\s*CHAPTER\s+[1-8]\s*:',body[:180]) and i>12:chapter_pages.append(i+1)
    first=list(range(min(12,len(pdf))))
    sample=sorted(set([max(0,n-1) for n in chapter_pages]+[25,32,38,45,52,60,68,74,len(pdf)-1]))
    font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',18)
    def sheet(indices,name):
        tw,th=310,455
        im=Image.new('RGB',(tw*3,th*((len(indices)+2)//3)),'#cbd3dc');d=ImageDraw.Draw(im)
        for j,i in enumerate(indices):
            if i>=len(pdf):continue
            pix=pdf[i].get_pixmap(matrix=pymupdf.Matrix(1,1))
            thumb=Image.frombytes('RGB',[pix.width,pix.height],pix.samples)
            thumb.thumbnail((tw-12,th-30))
            x=(j%3)*tw+6;y=(j//3)*th+25
            im.paste(thumb,(x,y));d.text((x,y-22),f'PDF page {i+1}',fill='black',font=font)
        im.save(preview/name)
    sheet(first,'front_matter_contact_sheet.png');sheet(sample,'chapter_contact_sheet.png')
    for index in [0,1,6,17,chapter_pages[0]-1 if chapter_pages else 20]:
        if index<len(pdf):pdf[index].get_pixmap(matrix=pymupdf.Matrix(1.4,1.4)).save(preview/f'page_{index+1:02d}.png')
    summary=json.loads((HERE/'build_summary.json').read_text(encoding='utf-8'))
    if len(chapter_pages)!=8:
        errors.append({'error':'Expected eight chapter-opening pages','observed':len(chapter_pages)})
    caption_checks=[]
    normalise=lambda s:re.sub(r'\s+',' ',s).strip()
    page_text=[normalise(page.get_text(sort=True)) for page in pdf]
    for caption in summary['figures_list']:
        needle=normalise(caption)
        matches=[i for i,text in enumerate(page_text) if i+1>=min(chapter_pages) and needle in text]
        with_images=[i for i in matches if pdf[i].get_images()]
        caption_checks.append({'caption':caption,'pages':[i+1 for i in matches],'same_page_image':bool(with_images)})
        if not with_images:errors.append({'error':'Figure caption or same-page image not found','caption':caption})
    font_names=sorted({font[3] for page in pdf for font in page.get_fonts()})
    report={'pdf_pages':len(pdf),'errors':errors,'chapter_start_pages':chapter_pages,'figures_checked':len(caption_checks),'figure_caption_checks':caption_checks,'pdf_fonts':font_names,'pages':pages}
    (HERE/'validation.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in report.items() if k not in ['pages','figure_caption_checks']},indent=2))
    print('First 16 page headings:',[(p['page'],p['first_lines'][:2]) for p in pages[:16]])

if __name__=='__main__':main()
