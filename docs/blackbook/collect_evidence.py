"""Reproduce blackbook observations locally; providers are disabled in this process."""
from __future__ import annotations

import csv
import io
import json
import os
import random
import sys
import time
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import dotenv

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
BACKEND = ROOT / 'flood-dashboard' / 'backend'
dotenv.load_dotenv = lambda *a, **k: False
os.environ['OPENWEATHER_API_KEY'] = ''
os.environ['ORS_API_KEY'] = ''
os.environ['DATA_PATH'] = str(BACKEND / 'data' / 'national_unified_dataset.csv')
sys.path.insert(0, str(BACKEND))
random.seed(54)
np.random.seed(54)
warnings.filterwarnings('ignore', category=UserWarning)

from fastapi.testclient import TestClient
from app import app
from routers import states
from models.resource_optimizer import optimize_allocation
from models.priority_engine import compute_priority


def collect():
    raw = pd.read_csv(BACKEND / 'data' / 'national_unified_dataset.csv')
    tests = []
    snapshots = {}
    def check(identifier, requirement, method, path, expected, payload=None, validate=None):
        start = time.perf_counter()
        response = client.request(method, path, json=payload) if payload is not None else client.request(method, path)
        ms = (time.perf_counter()-start)*1000
        try:
            data = response.json()
        except Exception:
            data = response.text
        valid = response.status_code == expected and (validate(data) if validate else True)
        tests.append(dict(id=identifier, requirement=requirement, method=method, path=path,
            expected=expected, actual=response.status_code, result='PASS' if valid else 'FAIL', elapsed_ms=round(ms,2)))
        if response.status_code == 200:
            snapshots[identifier] = data
        return response, data

    with TestClient(app) as client:
        check('T01','Service health','GET','/health',200)
        check('T02','FR-01: state catalogue','GET','/api/states',200,validate=lambda d:len(d['states'])==37)
        check('T03','FR-02: district retrieval','GET','/api/states/ASSAM/districts',200,validate=lambda d:d['district_count']>0)
        district = snapshots['T03']['districts'][0]['district']
        check('T04','FR-02: state summary','GET','/api/states/ASSAM/summary',200)
        check('T05','FR-03: unified dashboard','GET','/api/dashboard/ASSAM',200,validate=lambda d:all(k in d for k in ['summary','districts','priorities','resources','alerts']))
        check('T06','FR-04: weather fallback status','GET','/api/weather/status',200,validate=lambda d:not d['active'])
        check('T07','FR-04: bulk weather','GET','/api/weather/bulk?state=ASSAM',200)
        check('T08','FR-04: coordinate weather','GET',f'/api/weather/district/{district}?lat=26.1&lon=91.7',200)
        check('T09','FR-05: ML prediction','POST','/api/predict',200,
            {'state':'ASSAM','district':district,'current_rainfall_mm':10,'forecast_24hr_rain_mm':80},
            validate=lambda d:0<=d['predicted_severity_score']<=10)
        check('T10','FR-06: district priority','GET','/api/priority/ASSAM',200)
        check('T11','FR-07: resource allocation','GET','/api/resources/ASSAM',200)
        check('T12','FR-08: route fallback','POST','/api/route',200,
            {'from_point':{'name':'Guwahati HQ','lat':26.1445,'lon':91.7362},'to_point':{'name':'Dibrugarh','lat':27.4728,'lon':94.9120},'team_size':5,'affected_pop':10000},
            validate=lambda d:d['route']['source']=='haversine_fallback')
        check('T13','FR-09: alerts','GET','/api/alerts?state=ASSAM',200)
        check('T14','FR-10: state GeoJSON','GET','/api/geojson/ASSAM',200,validate=lambda d:d['type']=='FeatureCollection')
        check('T15','FR-10: national GeoJSON','GET','/api/geojson',200)
        response, _ = check('T16','FR-11: CSV report','GET','/api/reports/csv?state=ASSAM',200)
        rows = list(csv.reader(io.StringIO(response.text)))
        csv_info = {'columns':len(rows[0]),'data_rows':len(rows)-1,'header':rows[0]}
        check('T17','FR-12: alert detail','GET',f'/api/alert-detail/ASSAM/{district}',200)
        check('T18','Unknown state handling','GET','/api/states/UNKNOWN/districts',404)
        check('T19','Unknown district handling','POST','/api/predict',404,{'state':'ASSAM','district':'UNKNOWN'})
        check('T20','Malformed prediction handling','POST','/api/predict',422,{})
        check('T21','Missing weather coordinates','GET','/api/weather/district/UNKNOWN',422)
        cleaned = states.get_df()
        dashboard = snapshots['T05']
        plans = snapshots['T11']['allocation_plan']
        pool = snapshots['T11']['total_pool']
        conservation = all(sum(p['allocated_from_pool'][r] for p in plans)<=pool[r] for r in pool)
        tests.append(dict(id='T22',requirement='Pool conservation: all five resource categories',expected='allocated <= pool',actual=conservation,result='PASS' if conservation else 'FAIL'))
        bounded = all(0<=d['modeled_affected_population']<=d['population'] for d in dashboard['districts'])
        tests.append(dict(id='T23',requirement='Modeled affected population bounded by population',expected='0 <= affected <= population',actual=bounded,result='PASS' if bounded else 'FAIL'))
        # This is an offline fixture; no operational inputs or live services are used.
        fixture = dict(district='Example', population=200000, impact_population=50000, urban_rural_ratio=.6,
            resource_gap_score=.5, flood_freq_per_year=1.5, latitude=26.1, longitude=91.7, severity_score=8)
        worked = {'district':fixture,'priority':compute_priority(fixture,8,100,400000),
            'allocation': optimize_allocation([fixture], {'Example':8}, 'ASSAM')}
        data = dict(date='2026-11-19',mode='Offline; no provider keys loaded; saved model left unchanged',
            raw_rows=len(raw),columns=len(raw.columns),cleaned_rows=len(cleaned),source_labels=int(cleaned.State.nunique()),
            duplicate_extra_rows=len(raw)-len(cleaned),geojson_features=len(snapshots['T15']['features']),
            assam_districts=len(dashboard['districts']),domain_operations=len([p for p in app.openapi()['paths'] if p.startswith('/api')]),
            tests=tests,pass_count=sum(t['result']=='PASS' for t in tests),csv=csv_info,
            state_counts=cleaned.groupby('State').size().sort_values(ascending=False).to_dict(),
            severity_counts=pd.cut(cleaned.Severity_Score,[-.001,2,4,6,8,10.01],right=False,labels=['MINIMAL','LOW','MEDIUM','HIGH','CRITICAL']).value_counts(sort=False).to_dict(),
            assam_summary=dashboard['summary'],assam_priority=dashboard['priorities']['ranked_districts'][:10],
            worked_example=worked)
        (HERE/'evidence.json').write_text(json.dumps(data,indent=2,default=str)+'\n',encoding='utf-8')
        (HERE/'sources'/'runtime_snapshots.json').write_text(json.dumps(snapshots,indent=2,default=str)+'\n',encoding='utf-8')
        print(json.dumps({k:data[k] for k in ['raw_rows','cleaned_rows','source_labels','geojson_features','assam_districts','domain_operations','pass_count']},indent=2))
        print('Failures:',[t for t in tests if t['result']=='FAIL'])


if __name__ == '__main__':
    collect()
