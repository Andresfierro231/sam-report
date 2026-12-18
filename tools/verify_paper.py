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
fig=json.loads((R/'data/FIGURE_RECEIPT.json').read_text());build=json.loads((R/'BUILD_RECEIPT.json').read_text());render=json.loads((R/'RENDER_RECEIPT.json').read_text())
if fig['rows']!=200 or fig['cases']!=cases or fig['layout_outside_canvas']:problems.append('figure scope/layout')
for name,h in fig['artifacts'].items():
 if H(R/name)!=h:problems.append('figure hash '+name)
if H(R/'REPORT.md')!=render['REPORT_md_sha256'] or H(R/'main.tex')!=render['main_tex_sha256']:problems.append('render identity')
if build['exit_code'] or build['warnings'] or not build.get('valid_for_current_report'):problems.append('build checks')
initial=subprocess.check_output(['git','show','55b7716809220428921837f6c9983bbca06ba836:main.tex'],cwd=R)
if (R/'history/initial_main.tex').read_bytes()!=initial:problems.append('initial author source changed')
# Copy-selected input manifest; source_index remains the immutable full evidence identity.
(R/'data/INPUT_MANIFEST.json').write_text(json.dumps({'scope':'SECONDARY legacy input/export and as-run provenance; not primary-lane execution proof or a new run','cases':cases,'files':[q for q in idx if q['copy'].startswith('inputs/')]},indent=2)+'\n')
# Credential-like patterns, without printing contents. No raw/bulk scientific payload permitted.
secret=re.compile(rb'(?:github_pat_[A-Za-z0-9_]{20,}|ghp_[A-Za-z0-9]{20,}|sk-proj-[A-Za-z0-9_-]{20,}|-----BEGIN (?:OPENSSH |RSA |EC )?PRIVATE KEY-----|Authorization: Bearer [A-Za-z0-9_-]{20,})')
for folder in ['inputs','sources','tools','data','history','contracts']:
 for p in (R/folder).rglob('*'):
  if p.is_file():
   if p.stat().st_size>2500000:problems.append('oversize '+str(p.relative_to(R)))
   if p.suffix not in ['.pdf'] and secret.search(p.read_bytes()):problems.append('credential-like pattern '+str(p.relative_to(R)))
x={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'PASS' if not problems else 'FAIL','cases':cases,'all_six_tests_in_main_paper':True,'source_input_records':len(idx),'initial_main_preserved':True,'checks':['immutable compact source hashes','actual deck/completion identities','case-before-result order','exact published heat/pressure rows','generated document local links','figure scope/bounds/hashes','current render and compile identity','no build warnings','initial author content preserved','bounded payload/credential-pattern check'],'problems':problems,'new_scoring':False,'native_calls':0,'visual_inspection':False,'analysis_status':'Working paper; named matched/path/metrics tasks remain incomplete'}
(R/'PAPER_CHECKS.json').write_text(json.dumps(x,indent=2)+'\n');print(json.dumps(x,indent=2));raise SystemExit(bool(problems))
