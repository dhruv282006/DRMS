"""Launch an isolated local application for report screenshots without provider calls."""
import os
import random
import sys
from pathlib import Path
import dotenv
dotenv.load_dotenv = lambda *a, **k: False
root = Path(__file__).resolve().parents[2]
backend = root/'flood-dashboard'/'backend'
os.environ['OPENWEATHER_API_KEY'] = ''
os.environ['ORS_API_KEY'] = ''
os.environ['DATA_PATH'] = str(backend/'data'/'national_unified_dataset.csv')
sys.path.insert(0,str(backend))
random.seed(54)
import uvicorn
uvicorn.run('app:app',host='127.0.0.1',port=8000,log_level='warning')
