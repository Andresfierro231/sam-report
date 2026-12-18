"""Copy exact MainSAM original scalar records and masks; never calculate discrepancies."""
from __future__ import annotations
import hashlib,json,math,os,time
from pathlib import Path
from datetime import datetime,timezone
BASE=Path(__file__).resolve().parent
Q=BASE.parents[2]
TRAIN=('salt_1','salt_2','salt_3','salt_4')
TEST=('salt2_lo5q','salt2_hi5q','salt2_lo10q','salt2_hi10q','salt4_lo10q','salt4_hi10q')
LANES=('search_00','search_01','search_02')
FIELDS=('sam_source_id','cfd_source_id','input_source_id','code_source_id','gate_source_id','observer_source_id')
class Invalid(ValueError):pass

def need(ok,reason):
 if not ok:raise Invalid(reason)

def canonical(v):return json.dumps(v,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def sha(v):return hashlib.sha256(canonical(v)).hexdigest()
def scalar(v):return isinstance(v,(int,float)) and not isinstance(v,bool) and math.isfinite(v)
def atomic(p,v):
 need(p.resolve().is_relative_to(BASE),'write boundary')
 tmp=p.with_suffix('.tmp');tmp.write_text(json.dumps(v,indent=2,allow_nan=False)+'\n');os.replace(tmp,p)

def pointer(obj,path):
 need(isinstance(path,str) and path.startswith('/'),'invalid JSON pointer')
 for token in path[1:].split('/'):
  token=token.replace('~1','/').replace('~0','~')
  obj=obj[int(token)] if isinstance(obj,list) else obj[token]
 return obj

class Store:
 def __init__(self,refs):
  self.refs={};self.docs={};self.manifest={}
  for r in refs:
   p=str(Path(r['path']).resolve());need(p not in self.refs or self.refs[p]['sha256']==r['sha256'],'conflicting pinned source')
   self.refs[p]=r
 def get(self,ref):
  p=str(Path(ref['path']).resolve());need(p in self.refs and self.refs[p]['sha256']==ref['sha256'],'unbound source/hash')
  if p not in self.docs:
   f=Path(p);need(f.stat().st_size<16*1024*1024,'compact source bound')
   raw=f.read_bytes();h=hashlib.sha256(raw).hexdigest();need(h==ref['sha256'],'changed source digest')
   self.docs[p]=json.loads(raw);self.manifest[p]={'path':p,'sha256':h,'bytes':len(raw),'logical_access':'specified scalar records and source metadata only; no profile traversal or metric arithmetic'}
  return self.docs[p]


def scalar_join(g,table,matrix,lane):
 need(lane in LANES and lane in g['primary_lane_owners'],'wrong lane')
 stem,leaf=g['prediction_pointer'].rsplit('/',1);need(leaf=='predicted','prediction pointer must select original predicted scalar')
 for name,field in [('observation_id_pointer','id'),('case_id_pointer','case_id'),('support_pointer','support'),('target_pointer','target')]:
  need(g[name]==stem+'/'+field,'prediction/identity pointer stems differ')
 record=pointer(table,stem);need(sha(record)==g['original_record_sha256'],'original scalar record hash mismatch')
 need(record['id']==g['observation_id'] and record['case_id']==g['case_id'],'wrong observation/case ID')
 target=pointer(matrix,g['target_definition_pointer'])
 need(target['id']==record['id'] and target['case_id']==record['case_id'],'target ID mismatch')
 need(target['admitted'] is True,'target not originally admitted')
 for key in ('family','units','support','operator_limit'):
  need(record[key]==g[key] and target[key]==g[key],'source family/unit/support/operator limit mismatch:'+key)
 for key in ('source_operator','window_s','window_missing_reason'):
  need(target.get(key)==g.get(key),'window/source operator mismatch:'+key)
 need(pointer(table,g['target_pointer'])==target['value'],'original target scalar differs from frozen target')
 prediction=pointer(table,g['prediction_pointer'])
 need(prediction==g['prediction_value_copied_no_recalculation'],'guidance scalar mirror mismatch')
 need(scalar(prediction) and scalar(target['value']),'nonfinite/missing original scalar')
 return prediction,target['value'],target


def gate_join(rec,completion,command):
 if completion.get('actual_case_record')!=rec['accepted_actual_case_record'] or command.get('actual_case_record')!=rec['accepted_actual_case_record']:
  return False,'Actual CASE_RECORD completion/CLI identity not joined'
 if completion.get('input_sha256')!=rec['executed_input']['sha256'] or command.get('input_sha256')!=rec['executed_input']['sha256']:
  return False,'Actual deck hash not joined to completion/CLI'
 if completion.get('accepted_compact_output_sha256',{}).get('OBSERVABLES.json')!=rec['observables']['sha256']:
  return False,'Original accepted compact observation digest not joined'
 if completion.get('status')!='DECLARED_REDUCED_MODEL_GATES_PASS' or not all(completion.get(k) is True for k in ('native_process_accepted','cleanup_verified','declared_reduced_model_acceptance')):
  return False,'Exact original completion gate collection is not passed; no substitute gate or value'
 return True,None


def flow_mask(g,f):
 need(f['observation_id']==g['observation_id'] and f['case_id']==g['case_id'],'flow support ID mismatch')
 need(f['native_support']==g['support'] and f['source_operator']==g['source_operator'],'flow support/operator mismatch')
 need(f['window_s']==g['window_s'] and f['source_window_missing_reason']==g['window_missing_reason'],'flow window mismatch')
 need(g['case_id'] in f['expected_case_ids'] and g['observation_id'] in f['expected_observation_ids'],'flow expected roster mismatch')
 need(len(set(f['expected_case_ids']))==len(f['expected_case_ids']) and set(f['expected_case_ids'])<=set(TRAIN+TEST),'foreign/duplicate expected roster')
 need(scalar(f['weight']) and f['weight']>0,'source positive weight absent')
 return f


def run():
 need(not (BASE/'COMPLETION.json').exists(),'completed adapter_v2 must not be rerun without coordinator dispatch')
 start=time.monotonic();plan=json.loads((BASE/'SOURCE_BINDING_PLAN.json').read_text());need(plan['status']=='SOURCE_ONLY_PLAN_BEFORE_PRODUCTION_PARSE','plan absent')
 st=Store(plan['read_allowlist']);meta=lambda n:st.get(plan['metadata'][n])
 guidance=meta('operations/SAM_ADAPTER_ELIGIBILITY_GUIDANCE.json');custody=meta('operations/SAM_TERMINAL_OBSERVATION_CUSTODY.json')
 contract=meta('METRICS_CONTRACT.json');freeze=meta('FREEZE_RECEIPT.json');review=meta('operations/numerics_review/evaluator_v2/REVIEW.json')
 need(review['status']=='ACCEPTED_WITH_QUALIFICATIONS' and not review['required_current_core_revisions'],'core review pending')
 need(not freeze['actual_evaluation_released'] and not contract['actual_evaluation_gate']['released'],'not a production metric release')
 cases=custody['unique_actual_case_records'];need(len(cases)==10 and {r['case_id'] for r in cases}==set(TRAIN+TEST),'exact custody roster')
 records=guidance['records'];need(len(records)==36 and len({r['observation_id'] for r in records})==36,'exact unique observation roster')
 src=guidance['accepted_source_ancestry'];matrix=st.get(src['frozen_matrix']);training=st.get(src['training_receipt']);candidate=st.get(src['training_candidate'])
 shared=st.get(src['terminal_assessment_receipt']);typed=st.get(src['typed_terminal_result']);assessment=st.get(src['standalone_original_assessment'])
 need(shared['all_three_exact_training_freezes_bound'] and shared['all_six_original_declared_gates_accepted'],'accepted shared-six ancestry not bound')
 need(typed['metrics']['original_scorer_assessment']==assessment,'standalone assessment not equal to accepted typed original assessment')
 source_registry={};context={};typed_rows=[];masks={};extra={};gaps=[];observation_context={}
 def sid(ref):
  key=ref['path'];info={'uri':key,'sha256':ref['sha256']}
  need(key not in source_registry or source_registry[key]==info,'source registry conflict');source_registry[key]=info;return key
 original_code=guidance['flow_dimensional_support'][0]['weight_source']
 for rec in cases:
  case=rec['case_id'];completion=st.get(rec['completion']);oks=[];commands=[]
  need({a['search_id'] for a in rec['archive_aliases']}==set(LANES),'case lane roster mismatch')
  for a in rec['archive_aliases']:
   cmd=st.get(a['native_command']);ok,why=gate_join(rec,completion,cmd);oks.append((a['search_id'],ok,why));commands.append({'lane':a['search_id'],'source':a['native_command'],'argv':cmd['argv']})
  if case in TRAIN:
   rr=[r for r in candidate['receipts'] if r['case']==case];ar=[r for r in training['seed_incumbent_exact_four_cases'] if r['case']==case]
   need(len(rr)==1 and len(ar)==1 and ar[0]['actual_case_record']==rec['accepted_actual_case_record'],'accepted training actual case ancestry mismatch')
   need(rr[0]['completion_sha256']==rec['completion']['sha256'] and rr[0]['observables_sha256']==rec['observables']['sha256'],'accepted training case digest mismatch')
  else:
   rr=[r for r in typed['rows'] if r['case']==case];need(len(rr)==1 and rr[0]['status']=='ACCEPTED' and rr[0]['custody_verified'],'accepted typed case custody mismatch')
   need(rr[0]['receipt']['completion_sha256']==rec['completion']['sha256'] and rr[0]['receipt']['observables_sha256']==rec['observables']['sha256'],'accepted assessment case digest mismatch')
  context[case]={'actual_case_record':rec['accepted_actual_case_record'],'executed_deck':rec['executed_input'],'completion':rec['completion'],
   'CLI_alias_bindings':commands,'accepted_receiving_authority':rec['training_or_assessment_authority'],
   'model_and_inputs':'Actual CASE_RECORD and executed deck above govern equations, geometry, material laws, BCs and controls; no later template substituted.',
   'original_gate_id':rec['completion']['path']+'#/declared_reduced_model_acceptance',
   'gate_collection_locators':['/status','/declared_reduced_model_acceptance','/native_process_accepted','/cleanup_verified']}
  own=[g for g in records if g['case_id']==case];need({g['observation_id'] for g in own}==set(rec['original_row_ids']),'original case observation roster mismatch')
  for g in own:
   need(g['actual_case_record']==rec['accepted_actual_case_record'] and g['completion']['sha256']==rec['completion']['sha256'],'guidance actual case/completion mismatch')
   table=st.get(g['prediction_source']);need(g['target_definition_source']['sha256']==src['frozen_matrix']['sha256'],'wrong target source hash')
   if g['family']=='flow':
    ff=[f for f in guidance['flow_dimensional_support'] if f['observation_id']==g['observation_id']];need(len(ff)==1,'flow mask source missing')
    fm=flow_mask(g,ff[0]);base_stratum=fm['stratum_id'];expected_cases=fm['expected_case_ids'];expected_ids=fm['expected_observation_ids'];weight=fm['weight'];weight_role=fm['weight_role'];window_id=fm['window_kind']
   else:
    need(g['family']=='fluid_temperature','new family excluded')
    base_stratum='temperature_individual_original_observation:'+g['observation_id'];expected_cases=[case];expected_ids=[g['observation_id']];weight=1.0
    weight_role='One comparison normalization identity only; not uncertainty, sampling, area, probability or cross-point weight. Coordinator authorized individual-observation strata.'
    window_id=json.dumps({'source_operator':g['source_operator'],'window_s':g['window_s'],'window_missing_reason':g['window_missing_reason']},sort_keys=True)
   for lane,ok,why in oks:
    sam,cfd,target=scalar_join(g,table,matrix,lane)
    if 'typed_result_alias' in g:
     alias=g['typed_result_alias'];need(alias['source']['sha256']==src['typed_terminal_result']['sha256'],'typed result alias digest mismatch')
     need(pointer(typed,alias['pointer'])==sam,'accepted typed alias scalar mismatch')
    stratum=lane+':'+base_stratum
    exec_ref=src['training_receipt'] if case in TRAIN else src['terminal_assessment_receipt']
    execution=exec_ref['path']+('#seed_incumbent_exact_four_cases' if case in TRAIN else '#assessment_request_id')
    refs={'sam_source_id':g['prediction_source'],'cfd_source_id':g['target_definition_source'],'input_source_id':rec['executed_input'],
          'code_source_id':original_code,'gate_source_id':rec['completion'],'observer_source_id':g['prediction_source']}
    spec={'case_id':case,'support_id':g['observation_id'],'execution_id':execution,'original_gate_id':context[case]['original_gate_id'],
     'gate_status':'PASS' if ok else 'UNAVAILABLE','role':'predicted','operator_id':g['source_operator'],'window_operator_id':window_id,
     'support_definition_id':g['target_definition_source']['path']+'#'+g['target_definition_pointer']+'/support',
     'orientation_id':g['support']['field'],'units':g['units'],'weight':weight,'source_hashes':{k:r['sha256'] for k,r in refs.items()}}
    spec.update({k:sid(r) for k,r in refs.items()})
    row=spec|{'row_id':lane+':'+g['observation_id'],'stratum_id':stratum,'lane':lane,'sam':sam if ok else None,'cfd':cfd if ok else None,
     'availability':'AVAILABLE' if ok else 'UNAVAILABLE','null_reason':why}
    typed_rows.append(row)
    observation_context[row['row_id']]={'case_context_ref':case,'original_observation_id':g['observation_id'],
     'prediction_source':g['prediction_source'],'prediction_pointer':g['prediction_pointer'],
     'original_record_sha256':g['original_record_sha256'],'target_definition_source':g['target_definition_source'],
     'target_definition_pointer':g['target_definition_pointer'],'target_source_metadata':target['source'],
     'guidance_source':plan['metadata']['operations/SAM_ADAPTER_ELIGIBILITY_GUIDANCE.json'],
     'prediction_role':g['prediction_role'],'support':g['support'],'typed_result_alias':g.get('typed_result_alias')}
    if stratum not in masks:
     masks[stratum]={'stratum_id':stratum,'lane':lane,'family':g['family'],'units':g['units'],'operator_id':g['source_operator'],
      'window_operator_id':window_id,'expected_cases':expected_cases,'expected':[]}
     extra[stratum]={'source_expected_observation_ids':expected_ids,'weight_role':weight_role,'source_guidance':plan['metadata']['operations/SAM_ADAPTER_ELIGIBILITY_GUIDANCE.json'],
      'comparison_scope':'Single original scalar observation only; no cross-temperature pooling.' if g['family']=='fluid_temperature' else 'MainSAM literal flow operator/window case group only.',
      'relative_metrics':None,'relative_null_reason':'No source-qualified near-zero resolution; no new relative threshold.',
      'window_limits':g['window_missing_reason'],'source_operator_limits':g['operator_limit']}
    need(masks[stratum]['expected_cases']==expected_cases and extra[stratum]['source_expected_observation_ids']==expected_ids,'inconsistent expected source mask')
    masks[stratum]['expected'].append(spec)
    if why:gaps.append({'row_id':row['row_id'],'reason':why})
 for key,mask in masks.items():
  got=[x['support_id'] for x in mask['expected']]
  need(len(got)==len(set(got)) and set(got)==set(extra[key]['source_expected_observation_ids']),'expected mask has missing/duplicate/foreign observations')
  need({x['case_id'] for x in mask['expected']}==set(mask['expected_cases']),'expected stratum case roster mismatch')
 shared_registry={}
 for group,cs in [('training_receipt',TRAIN),('terminal_assessment_receipt',TEST)]:
  ref=src[group];eid=ref['path']+('#seed_incumbent_exact_four_cases' if group=='training_receipt' else '#assessment_request_id')
  shared_registry[eid]={'lanes':list(LANES),'case_ids':list(cs),'accepted_ancestry_sha256':ref['sha256']}
 bundle={'dataset_kind':'ACTUAL_SAVED_SOURCE_ADAPTER_NOT_EVALUATED','roster':{'training':list(TRAIN),'retrospective_exposed_tests':list(TEST)},
  'sources':source_registry,'strata':list(masks.values()),'rows':typed_rows,'shared_executions':shared_registry}
 need(len(typed_rows)==108 and len({r['row_id'] for r in typed_rows})==108,'canonical row roster mismatch')
 dataset={'schema':'paper007.adapter_v2.source_bound_scalar_pairs.v1','status':'COPIED_ORIGINAL_SCALARS_AND_MASKS_NO_SCORING',
  'case_context_before_values':context,'observation_context_before_values':observation_context,'bundle':bundle,'stratum_context':extra,'unresolved_gate_joins':gaps,
  'limits':{'actual_discrepancy_metrics':False,'no_temperature_pooling':True,'shared_six_one_accepted_execution':True,'inventory_counts_not_performance':True}}
 atomic(BASE/'DATASET.json',dataset);atomic(BASE/'EXPECTED_MASKS.json',{'schema':'paper007.source_masks.v1','sources':source_registry,'strata':list(masks.values()),'shared_executions':shared_registry,'stratum_context':extra,'actual_evaluation_enabled':False})
 atomic(BASE/'SOURCE_MANIFEST.json',{'read_sources':st.manifest,'pinned_only_sources':source_registry,'code':{n:hashlib.sha256((BASE/n).read_bytes()).hexdigest() for n in ['adapter.py','test_adapter.py']},'plan_sha256':hashlib.sha256((BASE/'SOURCE_BINDING_PLAN.json').read_bytes()).hexdigest()})
 receipt={'status':'SOURCE_BOUND_SCALARS_MASKS_COMPLETE_INDEPENDENT_ADAPTER_REVIEW_PENDING','utc':datetime.now(timezone.utc).isoformat(),'exit_code':0,'elapsed_s':time.monotonic()-start,
  'outputs':{n:{'path':str(BASE/n),'sha256':hashlib.sha256((BASE/n).read_bytes()).hexdigest()} for n in ['DATASET.json','EXPECTED_MASKS.json','SOURCE_MANIFEST.json']},
  'inventory_only':{'unique_cases':10,'unique_original_scalar_records':36,'labelled_views':108,'flow_source_groups':8,'individual_temperature_groups':26},
  'unresolved_gate_joins':gaps,'actual_error_or_metric_math':0,'profile_field_native_property_calls':0,'actual_evaluation_enabled':False,
  'next':'Independent adapter/schema/source-mask receiving; explicit coordinator dispatch still required before actual differences/metrics. Unsupported pooledT/relative metrics remain unavailable.'}
 atomic(BASE/'RECEIPT.json',receipt);atomic(BASE/'COMPLETION.json',receipt)
 print(json.dumps({'status':receipt['status'],'actual_error_or_metric_math':0,'unresolved_gate_joins':len(gaps)}))

if __name__=='__main__':
 try:run()
 except (Invalid,OSError,KeyError,TypeError,ValueError) as exc:
  atomic(BASE/'FAILURE.json',{'status':'FAILED_CLOSED','reason':str(exc),'actual_metric_math':0});raise
