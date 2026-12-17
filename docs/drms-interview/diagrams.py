"""Render code-native DRMS architecture diagrams for print and screen."""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
INK = '#17324d'
TEAL = '#087f8c'
BLUE = '#163d68'


def font(size, bold=False):
    return ImageFont.truetype(str(Path('C:/Windows/Fonts') / ('arialbd.ttf' if bold else 'arial.ttf')), size)


def canvas(title, subtitle, height=1500):
    im = Image.new('RGB', (2100, height), '#f3f6fb')
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, 2100, 150), fill=BLUE)
    d.text((60, 32), title, font=font(44, True), fill='white')
    d.text((60, 96), subtitle, font=font(24), fill='#cfe6f2')
    return im, d


def box(d, x, y, w, h, title, lines, colour=BLUE):
    d.rounded_rectangle((x, y, x+w, y+h), radius=18, fill='white', outline=colour, width=3)
    d.rounded_rectangle((x, y, x+w, y+12), radius=5, fill=colour)
    d.text((x+24, y+28), title, font=font(30, True), fill=colour)
    for i, line in enumerate(lines):
        d.text((x+24, y+78+i*37), line, font=font(25), fill=INK)


def arrow(d, points, colour=TEAL, width=5):
    d.line(points, fill=colour, width=width)
    x,y = points[-1]
    px,py = points[-2]
    if abs(x-px)>abs(y-py):
        delta = -15 if x>px else 15
        triangle = [(x,y),(x+delta,y-10),(x+delta,y+10)]
    else:
        delta = -15 if y>py else 15
        triangle = [(x,y),(x-10,y+delta),(x+10,y+delta)]
    d.polygon(triangle, fill=colour)


def make_diagrams():
    im,d = canvas('DRMS | Actual application architecture', 'Current implementation: planning heuristics and model inference are separate paths', 1540)
    box(d,60,190,1980,190,'Browser | React 19 single-page application',[
        '7 pages: dashboard, weather, analytics, resources, routing, alerts, reports',
        'Zustand shared state | Axios + fetch | Leaflet + GeoJSON | Recharts | Tailwind'])
    arrow(d,[(1050,380),(1050,440)])
    box(d,60,440,1980,165,'HTTP boundary | FastAPI + Uvicorn',[
        '16 domain /api endpoints + service info + health | Pydantic request models | CORS'])
    arrow(d,[(550,605),(550,685)],BLUE)
    arrow(d,[(1550,605),(1550,685)],'#7c3aed')
    box(d,60,685,950,250,'Dashboard / detail / report planning',[
        'Historical severity + simulated rainfall formula',
        'Weighted priority | Greedy resource allocation',
        'Rule alerts | Cost / exposure estimates',
        'Main map colours: historical severity field'],BLUE)
    box(d,1090,685,950,250,'POST /api/predict | ML inference',[
        'District history + supplied / simulated rainfall',
        '12-feature frame -> fitted scaler -> XGBoost',
        'Numerical severity -> configured risk bands',
        'Probability / confidence fields are heuristic'],'#7c3aed')
    arrow(d,[(550,935),(550,995)])
    arrow(d,[(1300,935),(1300,963),(850,963),(850,995)],'#7c3aed')
    arrow(d,[(2040,520),(2070,520),(2070,1100),(2040,1100)],TEAL)
    box(d,60,995,950,215,'Data / process memory',[
        'CSV: 816 raw -> 732 unique district/state pairs',
        '37 source state/UT labels | GeoJSON index',
        'Saved joblib pipeline | No database or login'])
    box(d,1090,995,950,215,'Provider services / fallbacks',[
        'Weather endpoints: OpenWeather or simulation',
        'Routing: ORS driving-car or Haversine estimate',
        'Provider status is not per-result provenance'],TEAL)
    d.rounded_rectangle((60,1270,2040,1470),radius=18,fill='#fff5dc',outline='#c98716',width=3)
    d.text((90,1298),'Read the arrows as request dependencies, not a single ML pipeline.',font=font(30,True),fill='#805500')
    for i,line in enumerate([
        'The main dashboard does not call XGBoost. Dedicated weather endpoints can use live data.',
        'Resource quantities, travel cost and straight-line routes are modelled planning estimates.',
        'No implemented Express, MongoDB, JWT, bcrypt, OAuth, OTP or durable dispatch workflow.'
    ]):
        d.text((90,1354+i*34),line,font=font(24),fill=INK)
    im.save(ROOT/'DRMS_Architecture.png',dpi=(240,240),optimize=True)

    im,d = canvas('DRMS | Two request flows you can explain', 'State selection uses dashboard planning; XGBoost has its own prediction request', 1640)
    d.text((65,192),'A. Main dashboard workflow',font=font(34,True),fill=BLUE)
    rows=[
        ('1','Select state','StateSelector -> Zustand selectState; reset old data and set loading'),
        ('2','GET /api/dashboard/{state_name}','Dev proxy -> FastAPI -> filter cleaned in-memory district dataframe'),
        ('3','Build planning results','Simulate weather -> adjust severity -> rank -> allocate -> generate alerts'),
        ('4','Return JSON and update store','Districts, summary, priorities, resources, alerts and provider status'),
        ('5','Fetch boundaries separately','GET /api/geojson/{state_name} -> match district names -> render polygons'),
    ]
    for i,(num,title,body) in enumerate(rows):
        y=250+i*175
        box(d,65,y,1970,135,title,[body])
        d.ellipse((1900,y+20,1970,y+90),fill=TEAL)
        d.text((1923,y+31),num,font=font(34,True),fill='white')
        if i<4: arrow(d,[(1050,y+135),(1050,y+173)])
    d.text((65,1160),'B. Separate model inference workflow',font=font(34,True),fill='#7c3aed')
    box(d,65,1220,1970,230,'POST /api/predict',[
        'Validate request -> find district -> choose supplied rainfall or simulate missing values',
        'Build the 12 features in fixed order -> loaded pipeline predicts -> clamp to [0,10]',
        'Apply risk bands -> attach heuristic advisory fields -> return JSON'], '#7c3aed')
    d.text((65,1500),'Training happens separately: raw CSV -> synthetic features -> split -> fit -> joblib artefact.',font=font(26),fill=INK)
    d.text((65,1550),'A shared future scoring contract should carry input snapshot, source and model version.',font=font(26),fill=TEAL)
    im.save(ROOT/'DRMS_Request_Flow.png',dpi=(240,240),optimize=True)


if __name__ == '__main__':
    make_diagrams()
