"""Reproduce guide facts without loading secrets, model artefacts or providers."""

from __future__ import annotations

import ast
import contextlib
import io
import json
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
BACKEND = ROOT / 'flood-dashboard' / 'backend'


def tree(path):
    return ast.parse(path.read_text(encoding='utf-8-sig'))


def literal_assignment(module, name):
    for node in module.body:
        if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == name for t in node.targets):
            return ast.literal_eval(node.value)
    raise ValueError(name)


def mounted_operations():
    """Follow the app's actual include_router statements using static AST data."""
    app_tree = tree(BACKEND / 'app.py')
    router_imports = {}
    included = []
    service_routes = []
    for node in app_tree.body:
        if isinstance(node, ast.ImportFrom) and node.module and node.module.startswith('routers.'):
            for alias in node.names:
                if alias.name == 'router':
                    router_imports[alias.asname or alias.name] = BACKEND / (node.module.replace('.', '/') + '.py')
        if isinstance(node, ast.Expr) and isinstance(node.value, ast.Call):
            call = node.value
            if isinstance(call.func, ast.Attribute) and call.func.attr == 'include_router':
                included.append(call.args[0].id)
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            for dec in node.decorator_list:
                if isinstance(dec, ast.Call) and isinstance(dec.func, ast.Attribute) and dec.func.attr in {'get','post','put','patch','delete'}:
                    service_routes.append({'method':dec.func.attr.upper(),'path':ast.literal_eval(dec.args[0])})
    operations = []
    for alias in included:
        path = router_imports[alias]
        module = tree(path)
        prefix = ''
        for node in module.body:
            if isinstance(node, ast.Assign) and isinstance(node.value, ast.Call) and isinstance(node.value.func, ast.Name) and node.value.func.id == 'APIRouter':
                prefix = next((ast.literal_eval(k.value) for k in node.value.keywords if k.arg == 'prefix'), '')
        for node in module.body:
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                for dec in node.decorator_list:
                    if isinstance(dec, ast.Call) and isinstance(dec.func, ast.Attribute) and dec.func.attr in {'get','post','put','patch','delete'}:
                        operations.append({'method':dec.func.attr.upper(),'path':prefix+ast.literal_eval(dec.args[0]),'handler':node.name,'source':path.relative_to(ROOT).as_posix()})
    return operations, service_routes


def main():
    path = BACKEND / 'data' / 'national_unified_dataset.csv'
    raw = pd.read_csv(path)
    module = tree(BACKEND / 'routers' / 'states.py')
    wanted = {'clean_district_name','fix_invalid_coordinates','deduplicate_districts'}
    selected = ast.Module(body=[n for n in module.body if isinstance(n, ast.FunctionDef) and n.name in wanted], type_ignores=[])
    scope = {'pd':pd,'np':np,'COORDINATE_FIXES':literal_assignment(module,'COORDINATE_FIXES')}
    exec(compile(selected, str(BACKEND/'routers'/'states.py'), 'exec'),scope)
    cleaned = raw.copy()
    cleaned['State'] = cleaned['State'].str.strip().str.upper()
    cleaned['District'] = cleaned['District'].apply(scope['clean_district_name'])
    normalised = cleaned.copy()
    duplicate_groups = int((normalised.groupby(['District','State']).size()>1).sum())
    log = io.StringIO()
    with contextlib.redirect_stdout(log):
        cleaned = scope['fix_invalid_coordinates'](cleaned)
        cleaned = scope['deduplicate_districts'](cleaned)
    numeric = cleaned.select_dtypes(include=[np.number]).columns
    cleaned[numeric] = cleaned[numeric].fillna(cleaned[numeric].median())
    predictor = tree(BACKEND/'models'/'flood_predictor.py')
    features = literal_assignment(predictor,'FEATURES')
    operations, service_routes = mounted_operations()
    declared = json.loads((ROOT/'flood-dashboard'/'frontend'/'package.json').read_text())
    report = {
        'verification_date':'2026-10-30',
        'method':'Static code inspection and runtime cleaning functions compiled in isolation; no config imports, secret reads, provider requests or training.',
        'raw_rows':len(raw),'raw_columns':len(raw.columns),
        'normalised_duplicate_extra_rows':int(normalised.duplicated(['State','District']).sum()),
        'duplicate_groups':duplicate_groups,
        'cleaned_unique_district_state_pairs':len(cleaned),
        'source_state_labels':sorted(cleaned['State'].unique().tolist()),
        'source_state_label_count':int(cleaned['State'].nunique()),
        'features':features,'feature_count':len(features),
        'training_target':literal_assignment(predictor,'TARGET'),
        'training_uses_raw_csv':True,
        'training_split_counts_for_current_input':{'train':652,'test':164},
        'domain_api_operation_count':len(operations),'domain_operations':operations,
        'manual_service_routes':service_routes,
        'model_artifact_present':(BACKEND/'models'/'flood_model.joblib').is_file(),
        'model_accuracy':'Not asserted; no verified evaluation report supplied.',
        'dockerfile_present_at_yaml_reference':(ROOT/'flood-dashboard'/'Dockerfile').is_file(),
        'frontend_declared_dependencies':declared['dependencies'],
        'cleaning_log':log.getvalue().splitlines(),
    }
    assert (len(raw),len(cleaned),cleaned.State.nunique(),len(features),len(operations)) == (816,732,37,12,16), 'Project changed: update the guide facts.'
    assert len({(op['method'],op['path']) for op in operations}) == len(operations)
    output = HERE/'project_evidence.json'
    output.write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    print(f'Verified {len(raw)} raw / {len(cleaned)} unique records, {cleaned.State.nunique()} source labels, {len(features)} features, {len(operations)} domain endpoints.')
    print(output)


if __name__ == '__main__':
    main()
