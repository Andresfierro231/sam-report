"""Frozen006 implementation v2: reject mixed-role predictive masks on constructed typed fixtures. No actual-data adapter."""
from __future__ import annotations
import hashlib
import json
import math
from pathlib import Path
from typing import Any

KIND='CONSTRUCTED_ALGEBRAIC_FIXTURE_NOT_SIMULATION'
TRAIN=('salt_1','salt_2','salt_3','salt_4')
TEST=('salt2_lo5q','salt2_hi5q','salt2_lo10q','salt2_hi10q','salt4_lo10q','salt4_hi10q')
CASES=TRAIN+TEST
SOURCES=('sam_source_id','cfd_source_id','input_source_id','code_source_id','gate_source_id','observer_source_id')
IDENTITY=('case_id','support_id','execution_id','original_gate_id','gate_status','role','operator_id',
          'window_operator_id','support_definition_id','orientation_id','units')+SOURCES
EXPECTED=set(IDENTITY)|{'weight','source_hashes'}
ROW=EXPECTED|{'row_id','stratum_id','lane','sam','cfd','availability','null_reason'}

class Invalid(ValueError):pass

def need(ok:bool,message:str)->None:
    if not ok:raise Invalid(message)

def finite(value:Any,name:str)->float:
    need(isinstance(value,(int,float)) and not isinstance(value,bool),f'{name}: numeric scalar required')
    try:value=float(value)
    except (ValueError,OverflowError):raise Invalid(f'{name}: numeric conversion overflow')
    need(math.isfinite(value),f'{name}: nonfinite')
    return value

def checked_sum(values:list[float],name:str)->float:
    try:return finite(math.fsum(values),name)
    except OverflowError:raise Invalid(f'{name}: sum overflow')

def sha(value:Any)->str:
    return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()

def hash_ok(value:Any)->bool:
    return isinstance(value,str) and len(value)==64 and all(c in '0123456789abcdef' for c in value)

def null_metrics(reason:str)->dict:
    return {k:None for k in ('bias','MAE','RMSE','max_abs','max_signed','min_signed')}|{'null_reason':reason}

def location(r:dict)->dict:
    return {k:r[k] for k in ('row_id','case_id','support_id','lane','execution_id','stratum_id')}

def moments(rows:list[dict])->dict:
    """Rows already passed the exact positive-weight eligibility mask."""
    need(bool(rows),'empty moment group')
    ws=[];first=[];absolute=[];squared=[];errors=[]
    for r in rows:
        w=finite(r['weight'],'weight');need(w>0,'nonpositive eligible weight')
        e=finite(finite(r['sam'],'SAM')-finite(r['cfd'],'CFD'),'error subtraction')
        e2=finite(e*e,'squared error')
        ws.append(w);first.append(finite(w*e,'weighted error'))
        absolute.append(finite(w*abs(e),'weighted absolute error'))
        squared.append(finite(w*e2,'weighted squared error'));errors.append((r,e))
    total=checked_sum(ws,'weight sum');need(total>0,'nonpositive weight sum')
    bias=finite(checked_sum(first,'first moment sum')/total,'bias')
    mae=finite(checked_sum(absolute,'absolute moment sum')/total,'MAE')
    mse=finite(checked_sum(squared,'square moment sum')/total,'MSE');need(mse>=0,'negative MSE')
    return {'bias':bias,'MAE':mae,'MSE':mse,'errors':errors}

def summarize(case_rows:dict[str,list[dict]])->dict:
    """Normalize supports within case, then give each available case equal weight."""
    ms=[moments(rs) for rs in case_rows.values() if rs]
    need(bool(ms),'no eligible observations')
    n=len(ms)
    bias=finite(checked_sum([m['bias'] for m in ms],'macro first sum')/n,'macro bias')
    mae=finite(checked_sum([m['MAE'] for m in ms],'macro MAE sum')/n,'macro MAE')
    mse=finite(checked_sum([m['MSE'] for m in ms],'macro MSE sum')/n,'macro MSE')
    rmse=finite(math.sqrt(mse),'macro RMSE')
    errors=[item for m in ms for item in m['errors']]
    maxabs=max(abs(e) for _,e in errors);maximum=max(e for _,e in errors);minimum=min(e for _,e in errors)
    return {'bias':bias,'MAE':mae,'RMSE':rmse,'max_abs':maxabs,'max_signed':maximum,'min_signed':minimum,
            'max_abs_locations':[location(r) for r,e in errors if abs(e)==maxabs],
            'max_signed_locations':[location(r) for r,e in errors if e==maximum],
            'min_signed_locations':[location(r) for r,e in errors if e==minimum],'null_reason':None}


def _evaluate_bundle(bundle:dict, admitted:bool=False, production:bool=False)->dict:
    need(set(bundle)=={'dataset_kind','roster','sources','strata','rows','shared_executions'},'bundle schema')
    need(bundle['roster']=={'training':list(TRAIN),'retrospective_exposed_tests':list(TEST)},'exact all10 roster required')
    registry=bundle['sources'];need(isinstance(registry,dict) and bool(registry),'source registry absent')
    for source_id,src in registry.items():
        uri_ok=(isinstance(src.get('uri'),str) and Path(src['uri']).is_absolute() and '..' not in Path(src['uri']).parts) if admitted else (isinstance(src.get('uri'),str) and src['uri'].startswith('fixture://'))
        need(set(src)=={'uri','sha256'} and uri_ok and hash_ok(src['sha256']),f'invalid source URI/hash:{source_id}')
    strata={};expected={};case_coverage=set()
    for st in bundle['strata']:
        need(set(st)=={'stratum_id','lane','family','units','operator_id','window_operator_id','expected_cases','expected'},'stratum schema')
        sid=st['stratum_id'];need(sid not in strata,'duplicate stratum');need(bool(st['lane']),'missing lane')
        need(st['units'] in ('kg/s','K','W','Pa'),'unknown unit')
        unit_by_family={'flow':'kg/s','fluid_temperature':'K','wall_temperature':'K','heat':'W','pressure':'Pa','imposed_source':'W'}
        need(st['family'] in unit_by_family,'unknown family')
        need(st['units']==unit_by_family[st['family']],'family/unit mismatch')
        cs=st['expected_cases'];need(len(cs)==len(set(cs)) and bool(cs) and set(cs)<=set(CASES),'foreign/duplicate expected case')
        need(set(cs)<=set(TRAIN) or set(cs)<=set(TEST),'training/test pooling forbidden')
        case_coverage.update(cs);strata[sid]=st;expected[sid]={}
        support_case_set=set()
        for spec in st['expected']:
            need(set(spec)==EXPECTED,'expected support schema')
            need(all(isinstance(spec[k],str) and bool(spec[k]) for k in IDENTITY),'missing typed identity')
            need(spec['case_id'] in cs,'foreign expected support case')
            key=(spec['case_id'],spec['support_id']);need(key not in expected[sid],'duplicate expected support')
            support_case_set.add(spec['case_id'])
            need(bool(spec['support_id']) and bool(spec['execution_id']),'missing support/execution ID')
            need(spec['units']==st['units'] and spec['operator_id']==st['operator_id'] and
                 spec['window_operator_id']==st['window_operator_id'],'unmatched expected unit/operator/window')
            need(spec['role'] in ('predicted','diagnostic','imposed'),'unmatched role')
            need(bool(spec['original_gate_id']) and spec['gate_status'] in ('PASS','FAILED','UNAVAILABLE'),'original gate identity/status absent')
            w=finite(spec['weight'],'expected weight');need(w>0,'expected mask must contain positive weights only')
            need(set(spec['source_hashes'])==set(SOURCES),'source hash schema')
            for field in SOURCES:
                need(spec[field] in registry,'unknown source ID')
                need(spec['source_hashes'][field]==registry[spec[field]]['sha256'],'source identity/hash mismatch')
            expected[sid][key]=spec
        need(support_case_set==set(cs),'case has no expected support IDs')
        predictive_mask=[spec['role']=='predicted' and st['family'] in ('flow','fluid_temperature') for spec in st['expected']]
        # EV1-001: never shrink the frozen expected cohort via role exclusions.
        # A separate source-defined predictive mask is required before mixed roles can be used.
        need(not any(predictive_mask) or all(predictive_mask),
             'mixed predictive/diagnostic expected support mask; source-defined separate predictive mask required')
    need(case_coverage==set(CASES),'strata do not retain all10 cases')
    shared=bundle['shared_executions'];need(isinstance(shared,dict),'shared execution registry absent')
    for eid,proof in shared.items():
        need(set(proof)=={'lanes','case_ids','accepted_ancestry_sha256'},'shared execution schema')
        need(len(set(proof['lanes']))==len(proof['lanes']) and len(proof['lanes'])>1,'shared lane declaration invalid')
        need(set(proof['case_ids'])<=set(CASES) and bool(proof['case_ids']) and hash_ok(proof['accepted_ancestry_sha256']),'shared execution ancestry missing')
    by={sid:{} for sid in strata};seen_ids=set();physical={};excluded=[];execution_lanes={}
    for row in bundle['rows']:
        need(set(row)==ROW,'row schema')
        need(bool(row['row_id']) and row['row_id'] not in seen_ids,'duplicate row ID');seen_ids.add(row['row_id'])
        sid=row['stratum_id'];need(sid in strata,'foreign stratum')
        st=strata[sid];key=(row['case_id'],row['support_id'])
        need(key in expected[sid],'foreign or unmatched case/support ID');need(key not in by[sid],'duplicate support row')
        spec=expected[sid][key]
        need(finite(row['weight'],'row weight')>0,'row weight must be positive')
        need(row['lane']==st['lane'],'lane mismatch')
        for field in EXPECTED:need(row[field]==spec[field],f'unmatched frozen {field}')
        need(row['availability'] in ('AVAILABLE','UNAVAILABLE'),'availability enum')
        if row['availability']=='UNAVAILABLE':
            need(row['sam'] is None and row['cfd'] is None and bool(row['null_reason']),'missing-vs-zero/NULL reason mismatch')
        else:
            finite(row['sam'],'SAM input');finite(row['cfd'],'CFD input')
            need(row['null_reason'] is None,'available row has NULL reason')
            need(row['gate_status']=='PASS','available values cannot bypass failed original gate')
        # Prove shared ancestry rather than deduplicate solely from coefficient/input equality.
        eid=row['execution_id'];execution_lanes.setdefault(eid,set()).add(row['lane'])
        pkey=(eid,row['case_id'],row['support_id'],row['operator_id'],row['window_operator_id'])
        signature={k:row[k] for k in IDENTITY if k not in ('code_source_id',)}
        signature.update({k:row[k] for k in ('sam','cfd','availability','null_reason','weight','source_hashes')})
        if pkey in physical:
            old=physical[pkey]
            need(old['lane']!=row['lane'],'duplicate execution/support within one lane across strata')
            need(eid in shared,'shared execution lacks accepted ancestry')
            proof=shared[eid]
            need(row['lane'] in proof['lanes'] and old['lane'] in proof['lanes'] and row['case_id'] in proof['case_ids'],'shared execution lane/case mismatch')
            need(old['signature']==signature,'shared execution conflicting values/source/operator')
        else:physical[pkey]={'signature':signature,'lane':row['lane']}
        by[sid][key]=row
    for eid,lanes in execution_lanes.items():
        if len(lanes)>1:need(eid in shared and lanes<=set(shared[eid]['lanes']),'cross-lane execution unproved')
    output={}
    for sid,st in strata.items():
        missing=[];available={c:[] for c in st['expected_cases']};required_predictive=[]
        for key,spec in expected[sid].items():
            r=by[sid].get(key)
            predictive=spec['role']=='predicted' and st['family'] in ('flow','fluid_temperature')
            if not predictive:
                excluded.append({'stratum_id':sid,'case_id':key[0],'support_id':key[1],'reason':'diagnostic/imposed family or role excluded from predictive score'})
                continue
            required_predictive.append(key)
            if r is None or r['availability']=='UNAVAILABLE':
                missing.append({'case_id':key[0],'support_id':key[1],'reason':r['null_reason'] if r else 'expected support row absent'})
            else:available[key[0]].append(r)
        n_available=sum(len(rs) for rs in available.values());subset=None
        if n_available:
            subset={'label':'AVAILABLE_ONLY_DESCRIPTIVE_SUBSET_NOT_FULL_COHORT',
                    'metrics':summarize(available),'available_case_ids':[c for c,rs in available.items() if rs],
                    'available_support_count':n_available,'expected_support_count':len(required_predictive),'missing_support_ids':missing}
        if not required_predictive:full=null_metrics('diagnostic/imposed outputs excluded; no predictive supports')
        elif missing:full=null_metrics('required support/cohort incomplete')
        else:full=summarize(available)
        output[sid]={'lane':st['lane'],'family':st['family'],'units':st['units'],'operator_id':st['operator_id'],
                     'window_operator_id':st['window_operator_id'],'expected_case_ids':st['expected_cases'],
                     'expected_support_ids':[{'case_id':k[0],'support_id':k[1]} for k in expected[sid]],
                     'missing_support_ids':missing,'full_cohort':full,'available_only':subset,
                     'relative_metrics':{'value':None,'null_reason':'No source-qualified near-zero resolution/normalization admitted by this fixture API.'},
                     'ratio_share_residual':{'value':None,'null_reason':'Unsupported denominator/storage/work/enthalpy ledger; no physical residual or share implemented.'}}
    # No metric across lanes/operators is produced; count shared observations once.
    return {'dataset_kind':bundle['dataset_kind'],'strata':output,'excluded':excluded,
            'counts':{'labelled_rows':len(bundle['rows']),'unique_execution_supports':len(physical),
                      'unique_execution_ids':len(execution_lanes),'not_independent_lane_replicates':True},
            'historical_objectives':None,'historical_null_reason':'Historical mixed-operator arithmetic/objectives preserved at source; never replaced by new strata.',
            'actual_data_evaluated':production}


ADMITTED_KIND='ACTUAL_SAVED_SOURCE_ADAPTER_NOT_EVALUATED'
ADMITTED_SCOPE={'families':['flow','fluid_temperature'],'diagnostic_scoring':False,'temperature_pooling':False,
                'relative_metrics':False,'heat_shares':False,'physical_residuals':False}
BINDINGS={'bundle','source_registry','expected_mask','dataset_file','expected_masks_file','source_manifest_file',
          'metrics_freeze_file','metrics_contract_file','core_code','adapter_code','runner_code','core_review_file','adapter_review_file'}

def expected_mask_view(bundle:dict)->dict:
    return {k:bundle[k] for k in ('roster','strata','shared_executions')}

def evaluate_fixture(bundle:dict)->dict:
    need(bundle.get('dataset_kind')==KIND,'ACTUAL_DATA_EVALUATION_DISABLED')
    return _evaluate_bundle(bundle)

def evaluate_admitted(bundle:dict, authorization:dict)->dict:
    """Trusted runner supplies file/review/claim proofs; this API verifies all content bindings.

    No source file values are read here. The sole file read identifies this exact code.
    Constructed method tests use synthetic rows/local files and an explicit test authority.
    """
    need(bundle.get('dataset_kind')==ADMITTED_KIND,'wrong admitted dataset kind; no fixture relabelling')
    required={'schema','mode','issuer','dispatch','dispatch_sha256','hashes','reviewed_source_registry',
              'allowed_scope','review_statuses','one_time_claim'}
    need(set(authorization)==required,'admitted authorization schema')
    need(authorization['schema']=='paper007.admitted_authorization.v1','authorization version')
    mode=authorization['mode'];need(mode in ('PRODUCTION','CONSTRUCTED_METHOD_TEST'),'authorization mode')
    issuer='/root/paper_ops' if mode=='PRODUCTION' else 'CONSTRUCTED_METHOD_TEST'
    need(authorization['issuer']==issuer,'foreign authorization issuer')
    need(authorization['allowed_scope']==ADMITTED_SCOPE,'unsupported admitted scope')
    hashes=authorization['hashes'];need(set(hashes)==BINDINGS and all(hash_ok(v) for v in hashes.values()),'authorization hash bindings')
    need(hashes['bundle']==sha(bundle),'authorized bundle hash mismatch')
    need(hashes['source_registry']==sha(bundle['sources']),'authorized source registry hash mismatch')
    need(hashes['expected_mask']==sha(expected_mask_view(bundle)),'authorized expected support mask mismatch')
    need(authorization['reviewed_source_registry']==bundle['sources'],'foreign/unreviewed source registry')
    need(hashes['core_code']==hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'authorized core code hash mismatch')
    dispatch=authorization['dispatch']
    need(set(dispatch)=={'schema','issuer','status','dispatch_id','hashes','scope','output_dir'},'admitted dispatch schema')
    need(dispatch['schema']=='paper007.admitted_dispatch.v1' and dispatch['issuer']==issuer and bool(dispatch['dispatch_id']),'foreign/unidentified dispatch')
    need(dispatch['status']==('ACTUAL_EVALUATION_RELEASED' if mode=='PRODUCTION' else 'CONSTRUCTED_METHOD_TEST_ONLY'),'missing/unreleased dispatch')
    need(dispatch['hashes']==hashes and dispatch['scope']==ADMITTED_SCOPE,'stale dispatch hash/scope')
    need(sha(dispatch)==authorization['dispatch_sha256'],'dispatch digest mismatch')
    need(isinstance(dispatch['output_dir'],str) and Path(dispatch['output_dir']).is_absolute(),'output directory must be absolute')
    statuses=authorization['review_statuses']
    need(set(statuses)=={'core','adapter'} and all(s in ('ACCEPTED','ACCEPTED_WITH_QUALIFICATIONS') for s in statuses.values()),'unaccepted independent reviews')
    claim=authorization['one_time_claim']
    need(set(claim)=={'path','dispatch_sha256','state'},'claim proof schema')
    need(isinstance(claim['path'],str) and Path(claim['path']).is_absolute() and
         Path(claim['path']).parent==Path(dispatch['output_dir']) and Path(claim['path']).name=='CLAIM.json','foreign claim path')
    need(claim['dispatch_sha256']==authorization['dispatch_sha256'] and
         claim['state']==('OWNED_ONE_TIME' if mode=='PRODUCTION' else 'CONSTRUCTED_METHOD_TEST_CLAIM'),'missing/foreign one-time claim proof')
    need(all(st['family'] in ('flow','fluid_temperature') for st in bundle['strata']),'unsupported diagnostic family')
    need(all(st['family']!='fluid_temperature' or (len(st['expected_cases'])==1 and len(st['expected'])==1) for st in bundle['strata']),'pooled temperature is not admitted')
    need(all(spec['role']=='predicted' for st in bundle['strata'] for spec in st['expected']),'diagnostic/imposed expected rows not admitted')
    result=_evaluate_bundle(bundle,admitted=True,production=(mode=='PRODUCTION'))
    result['authorization_context']={'mode':mode,'dispatch_id':dispatch['dispatch_id'],
                                    'dispatch_sha256':authorization['dispatch_sha256'],'hashes':hashes}
    return result
