#!/usr/bin/env python3
"""Bounded source/transcription/layout/build checks; no scientific evaluation."""
from pathlib import Path
import json,hashlib,csv,re,subprocess,resource,os,datetime
os.sched_setaffinity(0,sorted(os.sched_getaffinity(0))[:4]);resource.setrlimit(resource.RLIMIT_AS,(4*1024**3,4*1024**3))
R=Path(__file__).resolve().parents[1];H=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest();problems=[]
idx=json.loads((R/'SOURCE_INDEX.json').read_text())['entries']
for q in idx:
 if H(R/q['copy'])!=q['sha256']:problems.append('preserved copy hash '+q['id'])
for q in json.loads((R/'data/CONTRACT_IMPORT.json').read_text())['imports']:
 if H(R/q['copy'])!=q['sha256']:problems.append('source contract hash '+q['copy'])
scope=json.loads((R/'data/PAPER_SCOPE.json').read_text());report=(R/'REPORT.md').read_text();cases=scope['training']+scope['retrospective_tests']
assert len(scope['training'])==4 and len(scope['retrospective_tests'])==6
for c in cases:
 d=R/'inputs/as_run'/c;co=json.loads((d/'completion.json').read_text())
 if H(d/'input.i')!=co['input_sha256']:problems.append('actual deck/completion '+c)
 if '### '+c+':' not in report:problems.append('main case missing '+c)
 if report.index('### '+c+':')>report.index('## Legacy solver acceptance'):problems.append('case after result '+c)
for src in [R/'sources/heat_result_report.md',R/'sources/pressure/PRESSURE_LOSS_DISTRIBUTIONS.md']:
 s=src.read_text()
 if 'heat_result' in src.name:s=s.split('## Full data and reproducibility')[0]
 for l in s.splitlines():
  need=l.startswith('| salt') if 'heat_result' in src.name else l.startswith('| pipe_')
  if need and l not in report:problems.append('published row transcription '+l[:40])
for name in ['REPORT.md','README.md','MODEL_AND_INPUTS.md','SOURCE_INDEX.md']:
 for url in re.findall(r'\[[^\]]*\]\(([^)]+)\)',(R/name).read_text()):
  if '://' not in url and not url.startswith('#') and not (R/url.split('#')[0]).exists():problems.append('missing link '+name+' '+url)
# Accepted actual outputs are copied, not numerically re-evaluated.
actual=json.loads((R/'accepted/actual_scalars/RESULTS.json').read_text());completion=json.loads((R/'accepted/actual_scalars/COMPLETION.json').read_text());receiving=json.loads((R/'accepted/actual_scalars/MainSAM_RECEIVING.json').read_text())
assert H(R/'accepted/actual_scalars/RESULTS.json')==completion['result_sha256']==receiving['actual_result']['sha256']
for imp in json.loads((R/'data/ACTUAL_RESULTS_IMPORT.json').read_text())['imports']:
 if H(R/imp['copy'])!=imp['sha256']:problems.append('accepted import identity '+imp['copy'])
for row in json.loads((R/'data/PRIMARY_FLOW_TABLE.json').read_text())['rows']:
 source=actual['result']['strata'][row['stratum_id']]
 for key in ['full_cohort','expected_case_ids','expected_support_ids','missing_support_ids','relative_metrics','ratio_share_residual']:
  if row[key]!=source[key]:problems.append('flow transcription '+row['stratum_id']+' '+key)
for row in json.loads((R/'data/PRIMARY_TEMPERATURE_TABLE.json').read_text())['rows']:
 for lane,view in row['labelled_views'].items():
  source=actual['result']['strata'][view['stratum_id']]
  if view['full_cohort']!=source['full_cohort'] or len(source['expected_support_ids'])!=1:problems.append('individual T transcription '+view['stratum_id'])
if report.index('full primary case/model/boundary/input tables')>report.index('#### search_00 flow'):problems.append('primary cases not before metric tables')
if len(actual['result']['strata'])!=102 or actual['result']['counts']['labelled_rows']!=108:problems.append('accepted result coverage')
for lane in ['search_00','search_01','search_02']:
 for case in cases:
  base=R/'inputs/primary'/lane/'as_run'/case
  if H(base/'input.i')!=json.loads((base/'completion.json').read_text())['input_sha256']:problems.append('primary deck/completion '+lane+' '+case)
for q in json.loads((R/'data/NATIVE_ACCOUNTING_IMPORT.json').read_text())['imports']:
 if H(R/q['copy'])!=q['sha256']:problems.append('issued native accounting hash '+q['copy'])
fig=json.loads((R/'data/FIGURE_RECEIPT.json').read_text());build=json.loads((R/'BUILD_RECEIPT.json').read_text());render=json.loads((R/'RENDER_RECEIPT.json').read_text())
if fig['rows']!=200 or fig['cases']!=cases or fig['layout_outside_canvas']:problems.append('figure scope/layout')
for name,h in fig['artifacts'].items():
 if H(R/name)!=h:problems.append('figure hash '+name)
if H(R/'REPORT.md')!=render['REPORT_md_sha256'] or H(R/'main.tex')!=render['main_tex_sha256']:problems.append('render identity')
if build['exit_code'] or build['warnings'] or not build.get('valid_for_current_report'):problems.append('build checks')
initial=subprocess.check_output(['git','show','55b7716809220428921837f6c9983bbca06ba836:main.tex'],cwd=R)
if (R/'history/initial_main.tex').read_bytes()!=initial:problems.append('initial author source changed')
# Copy-selected input manifest; source_index remains the immutable full evidence identity.
(R/'data/INPUT_MANIFEST.json').write_text(json.dumps({'scope':'Separate legacy and selected primary exact input/provenance; no coefficient-only equivalence','cases':cases,'files':[q for q in idx if q['copy'].startswith('inputs/')],'primary_files':[q for q in json.loads((R/'data/ACTUAL_RESULTS_IMPORT.json').read_text())['imports'] if q['copy'].startswith('inputs/primary/')],'primary_reader_case_tables':'PRIMARY_CASE_AND_INPUTS.md','accepted_result_index':'data/ACTUAL_RESULTS_IMPORT.json'},indent=2)+'\n')
# Credential-like patterns, without printing contents. No raw/bulk scientific payload permitted.
secret=re.compile(rb'(?:github_pat_[A-Za-z0-9_]{20,}|ghp_[A-Za-z0-9]{20,}|sk-proj-[A-Za-z0-9_-]{20,}|-----BEGIN (?:OPENSSH |RSA |EC )?PRIVATE KEY-----|Authorization: Bearer [A-Za-z0-9_-]{20,})')
for folder in ['inputs','sources','tools','data','history','contracts','accepted']:
 for p in (R/folder).rglob('*'):
  if p.is_file():
   if p.stat().st_size>2500000:
    allowed={q['copy']:q for q in json.loads((R/'data/NATIVE_ACCOUNTING_IMPORT.json').read_text())['imports'] if q['copy'].endswith(('NATIVE_SECTION_TABLE.json','NATIVE_SECTION_TABLE.csv'))}
    rec=allowed.get(str(p.relative_to(R)))
    if not rec or p.stat().st_size!=rec['bytes'] or H(p)!=rec['sha256']:problems.append('oversize '+str(p.relative_to(R)))
   if p.suffix not in ['.pdf'] and secret.search(p.read_bytes()):problems.append('credential-like pattern '+str(p.relative_to(R)))
x={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'PASS' if not problems else 'FAIL','cases':cases,'all_six_tests_in_main_paper':True,'source_input_records':len(idx),'initial_main_preserved':True,'checks':['immutable compact source hashes','actual deck/completion identities','case-before-result order','exact published heat/pressure rows','generated document local links','figure scope/bounds/hashes','current render and compile identity','no build warnings','initial author content preserved','bounded payload/credential-pattern check'],'problems':problems,'writer_new_scoring':False,'accepted_actual_metric_groups':102,'accepted_unique_pairs':36,'accepted_labelled_views':108,'native_calls':0,'visual_inspection':False,'analysis_status':'Accepted scalar comparison integrated; diagnostic/path/pressure/wall-profile work remains incomplete'}
(R/'PAPER_CHECKS.json').write_text(json.dumps(x,indent=2)+'\n');print(json.dumps(x,indent=2));raise SystemExit(bool(problems))
