"""Create implementation diagrams and extract attributed figures from supplied PDFs."""
from __future__ import annotations
import json
import math
import sys
import textwrap
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
ASSETS = HERE/'assets'
ASSETS.mkdir(exist_ok=True)
sys.path.insert(0,str(ROOT/'.report-tools'))
import pymupdf

INK='#15283d'
BLUE='#204d78'
TEAL='#087e8b'
PALE='#eef5fa'
GRAY='#596673'

def font(n,bold=False):
    return ImageFont.truetype('C:/Windows/Fonts/'+('arialbd.ttf' if bold else 'arial.ttf'),n)

def canvas(title, subtitle='',size=(1800,1100)):
    im=Image.new('RGB',size,'white'); d=ImageDraw.Draw(im)
    d.text((65,35),title,font=font(39,True),fill=INK)
    d.text((65,92),subtitle,font=font(23),fill=GRAY)
    d.line((65,140,size[0]-65,140),fill='#d7e3ed',width=3)
    return im,d

def box(d,xy,title,body='',fill=PALE,color=BLUE):
    x,y,w,h=xy
    d.rounded_rectangle((x,y,x+w,y+h),radius=16,fill=fill,outline=color,width=3)
    lines=textwrap.wrap(title,max(14,int(w/18)))
    yy=y+22
    for line in lines:
        d.text((x+w/2,yy),line,font=font(28,True),fill=color,anchor='mt'); yy+=35
    yy+=7
    for line in body.split('\n'):
        for wrapped in textwrap.wrap(line,max(17,int(w/14))):
            d.text((x+w/2,yy),wrapped,font=font(23),fill=INK,anchor='mt'); yy+=30

def arrow(d,start,end,color=TEAL,label=None):
    d.line((start,end),fill=color,width=5)
    a=math.atan2(end[1]-start[1],end[0]-start[0]); l=17
    pts=[end,(end[0]-l*math.cos(a-.5),end[1]-l*math.sin(a-.5)),(end[0]-l*math.cos(a+.5),end[1]-l*math.sin(a+.5))]
    d.polygon(pts,fill=color)
    if label:
        x=(start[0]+end[0])/2; y=(start[1]+end[1])/2
        bb=d.textbbox((0,0),label,font=font(21)); ww=bb[2]-bb[0]
        d.rectangle((x-ww/2-8,y-30,x+ww/2+8,y),fill='white')
        d.text((x,y-28),label,font=font(21),fill=GRAY,anchor='mt')

def architecture():
    im,d=canvas('DRMS: implemented application architecture','React/FastAPI prototype; external providers are optional')
    box(d,(70,190,430,185),'Browser interface','React 19 / React Router\nLeaflet maps / Recharts')
    box(d,(70,445,430,155),'Shared UI state','Zustand + Axios\nSelected state and results')
    box(d,(650,190,485,185),'FastAPI services','16 domain operations\nDashboard, alerts, export')
    box(d,(650,445,485,210),'Planning modules','Heuristic dashboard score\nWeighted priority / greedy pool\nRule-based alerts')
    box(d,(650,725,485,205),'ML prediction endpoint','POST /api/predict\n12-feature XGBoost regressor\nSaved model pipeline')
    box(d,(1290,190,430,185),'Local data artefacts','Unified CSV: 816 raw rows\n732 cleaned district/state pairs\nGeoJSON / joblib')
    box(d,(1290,455,430,170),'Weather integration','OpenWeather endpoints\nSimulated fallback / dashboard')
    box(d,(1290,725,430,170),'Routing integration','OpenRouteService\nHaversine estimate fallback')
    arrow(d,(285,375),(285,445)); arrow(d,(500,520),(650,300),label='HTTP / JSON')
    arrow(d,(890,375),(890,445)); arrow(d,(650,340),(570,340)); arrow(d,(570,340),(570,825)); arrow(d,(570,825),(650,825))
    arrow(d,(1290,285),(1135,285)); arrow(d,(1290,530),(1135,530)); arrow(d,(1290,810),(1170,810)); arrow(d,(1170,810),(1170,350)); arrow(d,(1170,350),(1135,350))
    d.text((70,1010),'Source: current repository. K-Means, SHAP and distributed storage belong to the research study or future extensions.',font=font(24),fill=GRAY)
    im.save(ASSETS/'architecture.png')

def workflow():
    im,d=canvas('DRMS: operator workflow','A planning sequence from geographic selection to export',size=(1800,1030))
    cards=[('Select state','Search the source state/UT list'),('Inspect dashboard','Map, severity and exposure'),('Review district','Rankings and alert detail'),('Check resources','Required / available / gaps'),('Estimate dispatch','Centre, destination and route'),('Export report','CSV with planning indicators')]
    positions=[(70,200),(655,200),(1240,200),(1240,590),(655,590),(70,590)]
    for (title,body),(x,y) in zip(cards,positions): box(d,(x,y,490,220),title,body)
    for a,b in [(0,1),(1,2)]: arrow(d,(positions[a][0]+490,310),(positions[b][0],310))
    arrow(d,(1485,420),(1485,590)); arrow(d,(1240,700),(1145,700)); arrow(d,(655,700),(560,700))
    d.text((70,930),'Operator review is required before any real-world allocation or dispatch.',font=font(26),fill=GRAY)
    im.save(ASSETS/'operator_workflow.png')

def sequence():
    im,d=canvas('State selection: request sequence','The dashboard and map boundaries are requested separately',size=(1800,1110))
    xs=[170,650,1130,1610]
    for x,label in zip(xs,['Operator','React / Zustand','FastAPI','CSV / modules']):
        box(d,(x-140,185,280,90),label)
        d.line((x,285,x,1020),fill='#c3cdd6',width=3)
    for y,a,b,label in [(340,0,1,'Select ASSAM'),(440,1,2,'GET /api/dashboard/ASSAM'),(540,2,3,'Read cached districts + compute'),(640,3,2,'Summary, priorities, resources, alerts'),(740,2,1,'Unified JSON response'),(840,1,2,'GET /api/geojson/ASSAM'),(940,2,1,'Boundaries; update Leaflet map')]:
        arrow(d,(xs[a],y),(xs[b],y),label=label)
    im.save(ASSETS/'request_sequence.png')

def pipeline(filename,title,rows,note):
    im,d=canvas(title,'Inputs, transformations and outputs',size=(1700,1350))
    for i,(heading,body) in enumerate(rows):
        y=185+i*185
        box(d,(270,y,1160,135),heading,body)
        if i<len(rows)-1: arrow(d,(850,y+135),(850,y+185))
    yy=185+len(rows)*185+5
    for line in textwrap.wrap(note,112): d.text((65,yy),line,font=font(23),fill=GRAY); yy+=30
    im.save(ASSETS/filename)

def gantt():
    fig,ax=plt.subplots(figsize=(12,5.4))
    tasks=['Scope and literature','Data inspection and cleaning','Model and scoring design','API and decision modules','Dashboard and map integration','Integration testing','Report and review']
    starts=[0,1,3,4,6,9,11]; durations=[2,3,3,4,4,3,3]
    for i,(s,du) in enumerate(zip(starts,durations)):ax.barh(i,du,left=s,color=TEAL if i%2 else BLUE,height=.62)
    ax.set_yticks(range(len(tasks)),tasks);ax.invert_yaxis();ax.set_xticks(range(15),[f'W{x+1}' for x in range(15)]);ax.grid(axis='x',alpha=.18);ax.set_axisbelow(True)
    ax.set_title('Indicative 15-week delivery schedule',fontsize=16,pad=18);ax.set_xlabel('Relative week; proposed sequence, not a historical timesheet')
    for sp in ['top','right','left']:ax.spines[sp].set_visible(False)
    fig.tight_layout();fig.savefig(ASSETS/'gantt.png',dpi=190,bbox_inches='tight');plt.close(fig)

def charts():
    e=json.loads((HERE/'evidence.json').read_text())
    fig,axs=plt.subplots(1,2,figsize=(11.5,4.5),gridspec_kw={'width_ratios':[1,1.7]})
    axs[0].bar(['Raw','Cleaned'],[e['raw_rows'],e['cleaned_rows']],color=[BLUE,TEAL]);axs[0].set_title('District records');axs[0].set_ylabel('Rows')
    for i,v in enumerate([e['raw_rows'],e['cleaned_rows']]):axs[0].text(i,v+12,str(v),ha='center')
    counts=e['severity_counts']; axs[1].bar(list(counts),list(counts.values()),color=['#56845c','#88ab66','#e6b347','#da813b','#c44b42']);axs[1].set_title('Historical severity by configured thresholds');axs[1].tick_params(axis='x',labelsize=9)
    for i,v in enumerate(counts.values()):axs[1].text(i,v+3,str(v),ha='center')
    for ax in axs:
        ax.spines[['top','right']].set_visible(False); ax.grid(axis='y',alpha=.18);ax.set_axisbelow(True)
    fig.tight_layout();fig.savefig(ASSETS/'data_profile.png',dpi=200,bbox_inches='tight');plt.close(fig)
    s=list(e['state_counts'].items())[:10]
    fig,ax=plt.subplots(figsize=(10.8,5.2)); ax.barh([a.title() for a,b in s][::-1],[b for a,b in s][::-1],color=BLUE);ax.set_xlabel('Cleaned district/state entries');ax.set_title('Ten largest source state/UT groups by record count');ax.spines[['top','right']].set_visible(False)
    fig.tight_layout();fig.savefig(ASSETS/'state_coverage.png',dpi=200,bbox_inches='tight');plt.close(fig)
    matrix=np.array([[8,3,0],[3,18,0],[0,1,0]])
    # Derived from the supplied paper's Fig. 4; not a new experiment.
    fig,ax=plt.subplots(figsize=(7,5));ax.imshow(matrix,cmap='Blues',vmin=0,vmax=18)
    for (i,j),v in np.ndenumerate(matrix):ax.text(j,i,str(v),ha='center',va='center',fontsize=22,color='white' if v>10 else INK)
    ax.set_xticks(range(3),['LOW','MEDIUM','HIGH']);ax.set_yticks(range(3),['LOW','MEDIUM','HIGH']);ax.set_xlabel('Predicted class');ax.set_ylabel('Actual class');ax.set_title('Assam study: published confusion-matrix counts')
    fig.tight_layout();fig.savefig(ASSETS/'paper_confusion_redrawn.png',dpi=190,bbox_inches='tight');plt.close(fig)

def extract():
    paper=next(p for p in (ROOT/'docs').glob('*.pdf') if not p.name.startswith('template'))
    doc=pymupdf.open(paper)
    names={19:'paper_block_architecture',21:'paper_modular_architecture',24:'paper_dataflow',29:'paper_confusion',30:'paper_feature_importance',31:'paper_elbow_silhouette',34:'paper_clusters',35:'paper_agreement',38:'paper_severity_map',39:'paper_risk_map',42:'paper_dashboard'}
    manifest=[]
    for xref,name in names.items():
        info=doc.extract_image(xref); path=ASSETS/(name+'.png')
        from io import BytesIO
        Image.open(BytesIO(info['image'])).convert('RGB').save(path)
        pages=[i+1 for i,p in enumerate(doc) if any(im[0]==xref for im in p.get_images())]
        manifest.append({'file':path.name,'source':paper.name,'source_pages':pages,'xref':xref})
    doc[0].get_pixmap(matrix=pymupdf.Matrix(1.7,1.7)).save(ASSETS/'paper_title_page.png')
    template=pymupdf.open(next((ROOT/'docs').glob('template*.pdf')))
    # Crop the institutional mark from the user-supplied cover template.
    p=template[4]
    p.get_pixmap(matrix=pymupdf.Matrix(4,4),clip=pymupdf.Rect(266,184,346,296)).save(ASSETS/'vesit_logo.png')
    (HERE/'sources'/'figure_manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')

if __name__=='__main__':
    extract();architecture();workflow();sequence()
    pipeline('data_workflow.png','Runtime data preparation',[
        ('Load source CSV','816 rows; 40 columns in the repository snapshot'),
        ('Normalise identifiers','Trim and uppercase state labels; clean district names'),
        ('Repair coordinates and remove duplicates','Apply configured fixes; keep highest-population district/state entry'),
        ('Impute numeric missing values','Use column medians; cache the cleaned DataFrame'),
        ('Serve district data','732 unique district/state pairs across 37 source labels')],
        'Training reads the raw CSV separately. A shared cleaning-and-splitting pipeline is a recommended improvement.')
    pipeline('ml_workflow.png','XGBoost training and inference',[
        ('Prepare training features','Historical values plus four derived weather variables; Gaussian augmentation'),
        ('Split and fit','80/20 random split; StandardScaler + XGBRegressor (200 trees, depth 6)'),
        ('Persist the fitted pipeline','Local flood_model.joblib; evaluation should be saved separately'),
        ('Accept district and rainfall inputs','POST /api/predict resolves district values and builds the same feature order'),
        ('Score and interpret','Clamp severity to 0–10; apply thresholds; return factors and heuristic probability')],
        'This path is distinct from the main dashboard adjustment formula; the report does not assert a new ML accuracy score.')
    pipeline('allocation_workflow.png','Severity-ordered resource allocation',[
        ('Estimate local capacity and demand','Five categories: rescue teams, boats, medical units, camps and helicopters'),
        ('Build a planning pool','Sum district capacities and multiply by 1.5 for the assumed state reserve'),
        ('Order districts by severity','Highest adjusted severity is processed first; this is not the weighted priority order'),
        ('Allocate each resource type','gap = max(0, demand − local); allocation = min(gap, remaining pool)'),
        ('Report gaps, status, travel and cost','Retain remaining pool; calculate unmet percentage and planning estimates')],
        'Greedy allocation respects its modeled pool but does not establish a globally optimal or field-validated dispatch plan.')
    gantt();charts();print('Generated report assets:',len(list(ASSETS.glob('*.png'))))
