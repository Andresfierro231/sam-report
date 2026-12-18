"""Literal compact-receiving copy only. No scientific evaluation or arithmetic."""
from pathlib import Path
import csv, io, json, hashlib, datetime, os, time
STARTED = time.monotonic()
D = Path(__file__).resolve().parent
Q = D.parents[1]
PINNED = [
 ('SAM_NATIVE_SECTION_DIAGNOSTIC_RECEIVING.json','aea6ae69c5566cc886a5796232bced2b4cba55c6326794be4f5a10f41786b48b'),
 ('SAM_NATIVE_GLOBAL_BUDGET_RECEIVING.json','279fd0599b92606a96d750a65512530219049fa17d9e613ae66174cfec87c974'),
 ('SAM_ACTUAL_EVALUATION_RECEIVING.json','db5201b62a1654a40e8bad104c10b2b0ae5f09f7b884d4909d9e285b02d8bb96')]
def atomic(name, text):
    t=D/(name+'.tmp'); t.write_text(text); os.replace(t,D/name)
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
records=[]; refs=[]
for name, h in PINNED:
    p=Q/'operations'/name
    assert digest(p)==h, ('PIN_MISMATCH',str(p))
    records.append(json.loads(p.read_text()))
    refs.append({'path':str(p),'sha256':h})
s,g,a=records
original=s['native_diagnostic_rows']; contexts=s['case_model_assumption_boundary_input_context_before_values']; fields=s['coverage']['copied_quantity_fields']
assert len(original)==320 and len(contexts['case_records'])==10 and len(fields)==15
assert len({(r['case_id'],r['native_model_section']) for r in original})==320
ids={r['case_id'] for r in original}
assert ids=={c['case_id'] for c in contexts['case_records']}=={c['case_id'] for c in g['cases']}
for case in ids: assert len([r for r in original if r['case_id']==case])==32
# Existence checks only for source paths: read no original observations, profiles or fields.
paths=[]
def pathcheck(x):
    if isinstance(x,dict):
        if isinstance(x.get('path'),str) and x['path'].startswith('/'):
            assert Path(x['path']).is_file(),x['path'];paths.append(x['path'])
        for v in x.values():pathcheck(v)
    elif isinstance(x,list):
        for v in x:pathcheck(v)
pathcheck(contexts)
for c in contexts['case_records']:
    assert Path(c['full_actual_case_model_boundary_input_record']).is_file()
assert Path(contexts['comprehensive_primary_case_input_tables']).is_file()
rows=[]
for i,r in enumerate(original):
    assert set(r['quantity_values_copied'])==set(fields)==set(r['source_field_states'])
    assert r['CFD_pair'] is None and r['new_metric_or_target'] is False
    pathcheck(r['source'])
    entry=dict(r)
    entry['receiving_source']={**refs[0],'pointer':f'/native_diagnostic_rows/{i}'}
    entry['cell_provenance']={f:{'original_source':r['source'],'original_pointer':r['source_pointer']+'/'+f,'receiving_source':refs[0],'receiving_pointer':f'/native_diagnostic_rows/{i}/quantity_values_copied/{f}'} for f in fields}
    entry['physical32_CFD_assignment']=None
    entry['paired_heat_pressure_fields']=None
    entry['unmatched_reason']=r['CFD_pair_null_reason']
    rows.append(entry)
flags=[{k:c[k] for k in ['case_id','split','copied_original_gate_flags','original_CFD_match_accepted_unchanged','original_physical_validation_unchanged']} for c in g['cases']]
out={'status':'LITERAL_NATIVE_SECTION_DIAGNOSTIC_COPY_ONLY','pinned_receiving_sources':refs,
 'case_model_assumption_boundary_input_context_before_values':contexts,
 'case_original_gate_and_validity_flags_before_values':flags,
 'actual_evaluation_context_before_values':{k:a[k] for k in ['case_model_assumption_boundary_input_record_before_result_receiving','accepted_reporting_scope','explicitly_not_accepted']},
 'quantity_definitions':s['quantity_definitions'],'quantity_units':s['quantity_units'],
 'interpretation_limits':s['interpretation_limits'],'global_section_scope_notes':g['scope_critical_notes'],
 'source_flags':{k:s[k] for k in ['CFD_physical32_assignment','new_observation_admission','original_flow_fluidT_contract_changed','new_native_field_property_or_parser_calls','new_error_or_score_or_derived_budget_math']},
 'coverage':s['coverage'],'native_diagnostic_rows':rows}
atomic('NATIVE_SECTION_TABLE.json',json.dumps(out,indent=2)+'\n')
headers=['case_id','split','native_model_section']+fields+['source_path','source_sha256','source_pointer','receiving_path','receiving_sha256','receiving_pointer','source_field_states_JSON','cell_provenance_JSON','CFD_pair','CFD_pair_null_reason','physical32_CFD_assignment','paired_heat_pressure_fields','new_metric_or_target']
buf=io.StringIO(newline='');w=csv.DictWriter(buf,fieldnames=headers);w.writeheader()
for i,r in enumerate(rows):
    v={k:r[k] for k in ['case_id','split','native_model_section','CFD_pair_null_reason']};v.update({k:json.dumps(r['quantity_values_copied'][k],allow_nan=False) for k in fields})
    v.update(source_path=r['source']['path'],source_sha256=r['source']['sha256'],source_pointer=r['source_pointer'],receiving_path=refs[0]['path'],receiving_sha256=refs[0]['sha256'],receiving_pointer=r['receiving_source']['pointer'],source_field_states_JSON=json.dumps(r['source_field_states'],sort_keys=True),cell_provenance_JSON=json.dumps(r['cell_provenance'],sort_keys=True),CFD_pair='null',physical32_CFD_assignment='null',paired_heat_pressure_fields='null',new_metric_or_target='false');w.writerow(v)
atomic('NATIVE_SECTION_TABLE.csv',buf.getvalue())
# Round-trip equality, schema and count checks only; zero, null and source-state distinctions retained.
j=json.loads((D/'NATIVE_SECTION_TABLE.json').read_text())
for before,after in zip(original,j['native_diagnostic_rows']):
    for k in before: assert before[k]==after[k]
with (D/'NATIVE_SECTION_TABLE.csv').open(newline='') as f:
    csvrows=list(csv.DictReader(f))
assert len(csvrows)==320
for before,after in zip(original,csvrows):
    for k in fields: assert json.loads(after[k])==before['quantity_values_copied'][k]
    assert json.loads(after['source_field_states_JSON'])==before['source_field_states']
    assert after['CFD_pair']=='null'
atomic('CHECKS.json',json.dumps({'status':'PASS','checks':['three pinned hashes before parsing','10 actual case IDs','32 model sections per case','320 unique case/component pairs','15 exact field names and field states','JSON literal row equality','CSV JSON-scalar roundtrip equality','context and original compact source paths exist','NULL pairings preserved'],'original_source_contents_opened':False,'scientific_evaluation':False,'source_paths_checked':sorted(set(paths))},indent=2)+'\n')
atomic('COMPLETION.json',json.dumps({'status':'COMPLETED_LITERAL_COPY_ONLY','utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'exit_code':0,'elapsed_wall_seconds':time.monotonic()-STARTED,'actual_cases':10,'native_section_rows':320,'scientific_calls':0,'new_metrics':False,'artifacts':{n:digest(D/n) for n in ['NATIVE_SECTION_TABLE.json','NATIVE_SECTION_TABLE.csv','CHECKS.json','copy_native_sections.py']},'limits':'PAPER003004 not complete; no physical32 CFD pairing, new balance math, independent cooling prediction or physical validation.'},indent=2)+'\n')
print('PASS: pinned receiving hashes; 320 literal JSON/CSV rows, 10 cases, original flags and NULL pairings.')
