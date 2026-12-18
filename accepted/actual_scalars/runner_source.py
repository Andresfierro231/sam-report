#!/usr/bin/env python3.11
"""Default source-only plan; actual calculation needs exact reviewed coordinator release."""
from __future__ import annotations
import argparse,ast,hashlib,importlib.util,json,os,time
from datetime import datetime,timezone
from pathlib import Path
BASE=Path(__file__).resolve().parent
AUTHORITY='/root/paper_ops'
SCOPE={'families':['flow','fluid_temperature'],'diagnostic_scoring':False,'temperature_pooling':False,
       'relative_metrics':False,'heat_shares':False,'physical_residuals':False}
class Invalid(ValueError):pass

def need(ok,why):
 if not ok:raise Invalid(why)
def digest(b):return hashlib.sha256(b).hexdigest()
def objhash(obj):return digest(json.dumps(obj,sort_keys=True,separators=(',',':'),allow_nan=False).encode())
def now():return datetime.now(timezone.utc).isoformat()
def pin(path):
 p=Path(path);b=p.read_bytes();return {'path':str(p.resolve()),'sha256':digest(b),'bytes':len(b)}
def atomic(p,v):
 need(p.resolve().is_relative_to(BASE),'write outside runner boundary');p.parent.mkdir(parents=True,exist_ok=True)
 t=p.with_name(p.name+f'.{os.getpid()}.tmp')
 with t.open('w') as h:json.dump(v,h,indent=2,allow_nan=False);h.write('\n');h.flush();os.fsync(h.fileno())
 os.replace(t,p)

class Verified:
 def __init__(self):self.cache={}
 def read(self,ref):
  path=ref['path'];need(Path(path).is_absolute(),'absolute artifact route required')
  if path not in self.cache:
   p=Path(path);need(p.stat().st_size<32*1024*1024,'compact bound');b=p.read_bytes();self.cache[path]=(digest(b),b)
  sha,b=self.cache[path];need(sha==ref['sha256'],'stale source/code digest:'+path)
  return json.loads(b)

def bundle_masks(bundle):return {k:bundle[k] for k in ('roster','strata','shared_executions')}

def locked_plan(lock,reader):
 need(lock['schema']=='paper007.production_lock.v2' and lock['scope']==SCOPE,'lock scope/schema')
 pins=lock['pins']
 for name in ('core','dataset','expected_masks','source_manifest','metrics_freeze','metrics_contract','adapter_code','runner'):
  need(name in pins and pin(pins[name]['path'])['sha256']==pins[name]['sha256'],'changed locked artifact:'+name)
 data=reader.read(pins['dataset']);masks=reader.read(pins['expected_masks']);bundle=data['bundle']
 need(bundle['dataset_kind']=='ACTUAL_SAVED_SOURCE_ADAPTER_NOT_EVALUATED','wrong actual dataset kind')
 need(bundle['strata']==masks['strata'] and bundle['sources']==masks['sources'] and bundle['shared_executions']==masks['shared_executions'],'dataset/masks conflict')
 need(all(st['family'] in ('flow','fluid_temperature') for st in bundle['strata']),'unsupported family')
 need(all(st['family']!='fluid_temperature' or (len(st['expected_cases'])==1 and len(st['expected'])==1) for st in bundle['strata']),'pooled T forbidden')
 need(set(data['case_context_before_values'])==set(bundle['roster']['training']+bundle['roster']['retrospective_exposed_tests']),'missing case-model context')
 hashes={'bundle':objhash(bundle),'source_registry':objhash(bundle['sources']),'expected_mask':objhash(bundle_masks(bundle))}
 mapping={'dataset_file':'dataset','expected_masks_file':'expected_masks','source_manifest_file':'source_manifest',
  'metrics_freeze_file':'metrics_freeze','metrics_contract_file':'metrics_contract','core_code':'core','adapter_code':'adapter_code','runner_code':'runner'}
 hashes.update({k:pins[name]['sha256'] for k,name in mapping.items()})
 capabilities=[n.name for n in ast.parse(Path(pins['core']['path']).read_text()).body if isinstance(n,ast.FunctionDef)]
 plan={'status':'PLAN_ONLY_NO_ACTUAL_CORE_CALL','source_pins':pins,'required_core_API':'evaluate_admitted','API_available':'evaluate_admitted' in capabilities,
  'canonical_content_hashes_before_review_bindings':hashes,'independent_review_candidates':lock['review_candidates'],
  'context_before_future_metrics':{'dataset':pins['dataset'],'case_model_route':'/case_context_before_values','observation_route':'/observation_context_before_values'},
  'inventory':{'actual_case_records':10,'archive_lane_views':30,'accepted_shared_six_assessment_once':True,'not_independent_repetitions':True},
  'roster':bundle['roster'],'scope':SCOPE,'strata':[{'stratum_id':s['stratum_id'],'lane':s['lane'],'family':s['family'],'operator_id':s['operator_id'],
    'window_operator_id':s['window_operator_id'],'expected_case_ids':s['expected_cases'],'expected_support_ids':[x['support_id'] for x in s['expected']],
    'expected_row_count':len(s['expected'])} for s in bundle['strata']],
  'missing_reasons':[{'row_id':r['row_id'],'reason':r['null_reason']} for r in bundle['rows'] if r['availability']!='AVAILABLE'],
  'actual_evaluation_enabled':False,'dispatch_required':True}
 return plan,data


def validate_release(release,lock,plan,reader):
 need(set(release)=={'schema','issuer','status','pins','dispatch'},'release schema')
 need(release['schema']=='paper007.production_release.v2' and release['issuer']==AUTHORITY and release['status']=='ACTUAL_EVALUATION_RELEASED','unreleased/foreign coordinator authority')
 need(set(release['pins'])==set(lock['pins'])|{'core_review','adapter_review'},'release pin set')
 for k,ref in lock['pins'].items():need(release['pins'][k]==ref,'stale release pin:'+k)
 core_review=reader.read(release['pins']['core_review']);adapter_review=reader.read(release['pins']['adapter_review'])
 need(core_review.get('status') in ('ACCEPTED','ACCEPTED_WITH_QUALIFICATIONS') and not core_review.get('required_current_core_revisions',[]),'unaccepted core review')
 need(core_review.get('code',{}).get('evaluator.py',{}).get('sha256')==lock['pins']['core']['sha256'],'review does not bind exact core')
 need(core_review.get('composition',{}).get('status') in ('ACCEPTED','ACCEPTED_WITH_QUALIFICATIONS') and
      core_review['composition'].get('runner_sha256')==lock['pins']['runner']['sha256'],'review does not accept exact runner composition')
 need(adapter_review.get('status') in ('ACCEPTED','ACCEPTED_WITH_QUALIFICATIONS') and not adapter_review.get('required_adapter_revisions',[]),'unaccepted adapter review')
 for name,key in [('DATASET.json','dataset'),('EXPECTED_MASKS.json','expected_masks'),('SOURCE_MANIFEST.json','source_manifest'),('adapter.py','adapter_code')]:
  need(adapter_review.get('artifacts',{}).get(name,{}).get('sha256')==lock['pins'][key]['sha256'],'review does not bind exact adapter artifact:'+name)
 dispatch=release['dispatch'];need(set(dispatch)=={'schema','issuer','status','dispatch_id','hashes','scope','output_dir'},'dispatch schema')
 need(dispatch['schema']=='paper007.admitted_dispatch.v1' and dispatch['issuer']==AUTHORITY and dispatch['status']=='ACTUAL_EVALUATION_RELEASED' and bool(dispatch['dispatch_id']),'dispatch authority')
 need(dispatch['scope']==SCOPE,'unsupported dispatch scope')
 hashes=plan['canonical_content_hashes_before_review_bindings']|{'core_review_file':release['pins']['core_review']['sha256'],'adapter_review_file':release['pins']['adapter_review']['sha256']}
 need(dispatch['hashes']==hashes,'stale bundle/mask/source/code/freeze/review dispatch hash')
 out=Path(dispatch['output_dir']).resolve();need(out.is_relative_to(BASE/'runs') and out!=BASE/'runs','unique version output outside boundary')
 return dispatch,out,{'core':core_review['status'],'adapter':adapter_review['status']}


def claim_or_cache(out,dispatch):
 identity=objhash(dispatch)
 if out.exists():
  need((out/'CLAIM.json').exists() and (out/'COMPLETION.json').exists(),'partial output exists; no automatic replay')
  claim=json.loads((out/'CLAIM.json').read_text());done=json.loads((out/'COMPLETION.json').read_text())
  need(claim['dispatch_sha256']==identity and done['dispatch_sha256']==identity and done['exit_code']==0,'other/incomplete dispatch output')
  need(pin(out/'RESULTS.json')['sha256']==done['result_sha256'],'cache result changed');return True,identity
 out.parent.mkdir(parents=True,exist_ok=True);out.mkdir()
 with (out/'CLAIM.json').open('x') as h:json.dump({'dispatch_sha256':identity,'dispatch_id':dispatch['dispatch_id'],'issuer':AUTHORITY,'utc':now()},h,indent=2);h.write('\n');h.flush();os.fsync(h.fileno())
 return False,identity


def authorization(bundle,dispatch,review_statuses,out):
 return {'schema':'paper007.admitted_authorization.v1','mode':'PRODUCTION','issuer':AUTHORITY,'dispatch':dispatch,
  'dispatch_sha256':objhash(dispatch),'hashes':dispatch['hashes'],'reviewed_source_registry':bundle['sources'],'allowed_scope':SCOPE,
  'review_statuses':review_statuses,'one_time_claim':{'path':str(out/'CLAIM.json'),'dispatch_sha256':objhash(dispatch),'state':'OWNED_ONE_TIME'}}

def compose(core,bundle,authority):return core.evaluate_admitted(bundle,authority)

def actual(release_path,lock):
 # Source preparation must not invoke this function on actual paper data.
 started=time.monotonic();need(release_path is not None and Path(release_path).is_file(),'exact coordinator release file required')
 reader=Verified();plan,data=locked_plan(lock,reader);release=json.loads(Path(release_path).read_text());dispatch,out,statuses=validate_release(release,lock,plan,reader)
 cached,identity=claim_or_cache(out,dispatch)
 if cached:return json.loads((out/'COMPLETION.json').read_text())
 try:
  # Check every immutable registry file before the admitted API; never execute any source.
  for src in data['bundle']['sources'].values():
   need(Path(src['uri']).is_absolute(),'source URI is not absolute')
   need(pin(src['uri'])['sha256']==src['sha256'],'changed reviewed registry file:'+src['uri'])
  ref=lock['pins']['core'];need(pin(ref['path'])['sha256']==ref['sha256'],'core changed before import')
  spec=importlib.util.spec_from_file_location('accepted_admitted_core',ref['path']);core=importlib.util.module_from_spec(spec);spec.loader.exec_module(core)
  need(callable(getattr(core,'evaluate_admitted',None)),'admitted API absent')
  auth=authorization(data['bundle'],dispatch,statuses,out)
  result=compose(core,data['bundle'],auth) # bundle kind, URIs, roles, masks and values are unchanged
  wrapped={'case_model_context_before_metrics':data['case_context_before_values'],'observation_context_before_metrics':data['observation_context_before_values'],
    'context_routes':plan['context_before_future_metrics'],'inventory_scope':plan['inventory'],'source_strata':plan['strata'],'missing_reasons':plan['missing_reasons'],
    'result':result,'release':release}
  atomic(out/'RESULTS.json',wrapped)
  done={'status':'COMPLETED','utc':now(),'exit_code':0,'elapsed_s':time.monotonic()-started,'dispatch_sha256':identity,
    'source_code_pins':release['pins'],'result_sha256':pin(out/'RESULTS.json')['sha256'],'context_routes':plan['context_before_future_metrics'],'native_field_property_calls':0}
  atomic(out/'COMPLETION.json',done);return done
 except BaseException as exc:
  atomic(out/'FAILURE.json',{'status':'FAILED_PARTIALS_PRESERVED','utc':now(),'exit_code':1,'elapsed_s':time.monotonic()-started,
    'dispatch_sha256':identity,'source_code_pins':release['pins'],'reason':str(exc),'automatic_replay':False});raise


def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--plan',action='store_true');ap.add_argument('--actual',action='store_true');ap.add_argument('--release',type=Path)
 args=ap.parse_args();need(not(args.actual and args.plan),'choose one mode')
 lock=json.loads((BASE/'SOURCE_LOCK.json').read_text())
 if args.actual:
  r=actual(args.release,lock);print(json.dumps({'status':r['status']}));return
 plan,_=locked_plan(lock,Verified());atomic(BASE/'PLAN.json',plan)
 print(json.dumps({'status':plan['status'],'admitted_API_available':plan['API_available'],'actual_evaluation_enabled':False}))

if __name__=='__main__':
 try:main()
 except (Invalid,OSError,KeyError,ValueError,TypeError) as exc:
  print('REFUSED: '+str(exc),file=__import__('sys').stderr);raise SystemExit(2)
