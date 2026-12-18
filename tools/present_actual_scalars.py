#!/usr/bin/env python3
"""Transcribe accepted immutable metrics for the paper. Never imports/runs evaluator."""
from pathlib import Path
import json,csv,hashlib,os,resource
os.sched_setaffinity(0,sorted(os.sched_getaffinity(0))[:4]);resource.setrlimit(resource.RLIMIT_AS,(4*1024**3,4*1024**3))
R=Path(__file__).resolve().parents[1];A=R/'accepted/actual_scalars';x=json.loads((A/'RESULTS.json').read_text());done=json.loads((A/'COMPLETION.json').read_text());H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert H(A/'RESULTS.json')==done['result_sha256'];assert x['result']['actual_data_evaluated'] is True
strata=x['result']['strata'];lanes=['search_00','search_01','search_02'];assert len(strata)==102
fmt=lambda v:'NULL' if v is None else format(v,'.9g')
def tab(head,rows):return '\n'.join(['| '+' | '.join(head)+' |','|'+'|'.join(['---']*len(head))+'|']+['| '+' | '.join(str(v).replace('|',';').replace('\n',' ') for v in row)+' |' for row in rows])+'\n'
# Primary reader-facing case tables, with unchanged raw records/decks beside them.
case_doc='''# Primary terminal cases and executed inputs before discrepancies

These are the selected search_00/search_01/search_02 source lanes. Each keeps its own exact case record, deck, command, completion and model-parameter bytes. The three labels are not independent repetitions; shared assessment ancestry is documented in accepted/actual_scalars/MainSAM_RECEIVING.json and contracts/PRIMARY_FINAL_ASSESSMENT_RECEIPT.json. No coefficient-only equivalence is used.

The original case headers and omission statements below are historical source declarations. Actual command/completion/receiving controls execution status; dim_wall=1 is not independent proof of compiled axial solid assembly. Original CFD evolution controls/uncertainty remain missing where the frozen contract records NULL. No source field is filled with a plausible replacement. Prescribed cooler duty and heating constrain reduced ambient rejection; local responses remain conditional.

Read contracts/CASE_AND_OBSERVATIONS.md for reference operators/windows, and the original primary export case document accepted/PRIMARY_CASE_AND_INPUTS.original.md. Exact copy hashes/original paths are in data/ACTUAL_RESULTS_IMPORT.json.
'''
for lane in lanes:
 case_doc+='\n## '+lane+'\n'
 for c in json.loads((R/'data/PAPER_SCOPE.json').read_text())['training']+json.loads((R/'data/PAPER_SCOPE.json').read_text())['retrospective_tests']:
  root=Path('inputs/primary')/lane/'as_run'/c;raw=(R/root/'CASE_RECORD.md').read_text();tables='\n'.join(l.replace('|residual|','abs(residual)') for l in raw.splitlines() if l.startswith('|'))
  case_doc+='\n### '+c+'\n\n'+tables+'\n\n'+f'[Original case record]({root}/CASE_RECORD.md); [executed input]({root}/input.i); [exact native command]({root}/EXACT_NATIVE_COMMAND.json); [completion]({root}/completion.json); [parameters]({root}/model_parameters.json).\n'
(R/'PRIMARY_CASE_AND_INPUTS.md').write_text(case_doc)
text='''## Accepted primary scalar comparisons

### Actual model, inputs and observation support before results

Read the [full primary case/model/boundary/input tables](PRIMARY_CASE_AND_INPUTS.md), [original primary export case record](accepted/PRIMARY_CASE_AND_INPUTS.original.md), and [frozen observation contract](contracts/CASE_AND_OBSERVATIONS.md) before the discrepancies below. Each of search_00, search_01 and search_02 retains its own executed decks, commands, completions and accepted source ancestry. The preceding governing balances, assumed property laws and closure limits explain the model; the primary records control each actual case. Missing original CFD evolution controls and uncertainty remain explicit rather than being reconstructed.

The comparison uses specified heater powers, ambient conditions and supplied cooler removal. It solves steady circulation and fluid/wall temperatures under the retained fitted closures and original numerical gates. The new operation is saved-scalar postprocessing of already received simulations, not a new simulation, observer, interpolation or fit. Its processing duration is not the archived simulation cost. [RESULTS.json](accepted/actual_scalars/RESULTS.json) places full case and observation context before its metrics; [COMPLETION.json](accepted/actual_scalars/COMPLETION.json) records exact code/data/source bindings, and [MainSAM receiving](accepted/actual_scalars/MainSAM_RECEIVING.json) bounds the accepted reporting scope.

Ten actual case records yield thirty archive-lane case views, thirty-six unique original scalar pairs and one hundred eight labelled observation views. The accepted output contains one hundred two source-defined reporting groups. These are provenance/reporting counts, not numbers of independent experiments or native solver invocations. The shared six-case assessment is counted once through its accepted ancestry. The three primary labels and secondary legacy context remain distinct, even where accepted source reuse leads to repeated numbers.

The accepted completion and [MainSAM receiving/history records](accepted/actual_scalars/MainSAM_RECEIVING.json) control evaluation status; preparation labels in source snapshots remain historical text. Both reviewed receipt generations, including the [original reviewed completion](accepted/actual_scalars/ORIGINAL_REVIEWED_COMPLETION.json), are preserved additively with the immutable result. No original record is replaced, and no retry is needed for the closed receipt-history clarification.

### Meaning of the discrepancies and completeness

Discrepancy means SAM minus the original source-defined CFD reference: negative indicates underprediction and positive indicates overprediction. Mass-flow discrepancies use kg/s and temperature discrepancies use K. Flow bias is the signed mean, MAE the mean absolute discrepancy, RMSE the root mean square discrepancy and maximum the largest absolute discrepancy, under the frozen source-group weights. Unit flow weights are comparison-case weights, not uncertainty, duration, area or normalization weights. Maximum-case locations are copied from the result.

Temperature rows are individual admitted observation pairs. The displayed signed discrepancy is the accepted single-observation bias; no new pooled temperature statistic is formed. The earlier mixed-operator objectives/legacy pooled statistics remain separately labelled historical and are not replaced or extended by these source groups. All numbers below are transcribed from the immutable accepted result, rounded only to nine significant digits for display. Full precision, expected support IDs, missing reasons and source/operator/window identities remain in the result and exported tables. No subtraction, averaging, reweighting or other metric evaluation is performed by the paper exporter.

No arbitrary performance bands, uncertainty intervals or unsupported relative errors are introduced. Wall/heat/exterior/source-cooler/pressure quantities remain diagnostic and are not included in the new scalar metrics. Shares and full physical energy residuals remain withheld. Supplied cooler duty and the constrained net heat budget do not establish independent cooler capacity, total-loss prediction or physical validation.

### Flow source groups

Salt1’s training terminal-window mean is separate from the Salt2–4 instantaneous group. Each retrospective flow case remains its own comparison because common time-window equivalence is unresolved. These are the literal frozen source groups; none is created by pooling new operators. The required cases/supports and missing reasons accompany every reported group.
'''
flow0=[(k,v) for k,v in strata.items() if v['lane']==lanes[0] and v['family']=='flow'];assert len(flow0)==8
flow_labels={k.split(':',1)[1]:'F'+f'{i:02d}' for i,(k,v) in enumerate(flow0,1)}
text+=tab(['ID','Original source group','Expected cases'],[[flow_labels[k.split(':',1)[1]],k.split(':',1)[1],', '.join(v['expected_case_ids'])] for k,v in flow0])
flow_rows=[]
for lane in lanes:
 text+='\n#### '+lane+' flow: source-defined groups [kg/s]\n\n';rr=[]
 for k,v in strata.items():
  if v['lane']!=lane or v['family']!='flow':continue
  m=v['full_cohort'];missing=v['missing_support_ids'];loc=[] if m is None else m['max_abs_locations']
  display=[flow_labels[k.split(':',1)[1]],', '.join(v['expected_case_ids']),'none' if not missing else json.dumps(missing)]+[fmt(m.get(z)) if m else 'NULL' for z in ['bias','MAE','RMSE','max_abs']]+[', '.join(z['case_id'] for z in loc) or 'NULL']
  rr.append(display);flow_rows.append({'lane':lane,'stratum_id':k,'expected_case_ids':v['expected_case_ids'],'expected_support_ids':v['expected_support_ids'],'missing_support_ids':missing,'full_cohort':m,'relative_metrics':v['relative_metrics'],'ratio_share_residual':v['ratio_share_residual'],'source_pointer':'/result/strata/'+k})
 text+=tab(['Group','Required cases','Missing','Bias','MAE','RMSE','Max absolute','Max case'],rr)
text+='''
Repeated test rows are labelled views of the one accepted six-case execution, not three new tests. The single-case groups preserve their unresolved temporal support; the Salt2–4 group alone summarizes its admitted instantaneous training observations. Full source/group membership and maximum locations remain in [PRIMARY_FLOW_TABLE.json](data/PRIMARY_FLOW_TABLE.json).

### Individual temperature observation pairs

The original observations include transport-weighted temperatures, direct point-probe arithmetic means and reconstructed ray/core values. Their spatial support and temporal operation remain unchanged, as explained in the case/observation tables above. A native one-dimensional component temperature is not automatically an identical three-dimensional surface/profile observable. Pair IDs below are display labels in source order, not rankings; exact original observation IDs, coordinates/local position, reference operator/window and source pointers are in [PRIMARY_TEMPERATURE_TABLE.json](data/PRIMARY_TEMPERATURE_TABLE.json). Each label represents one expected support per lane, with its own missing reason, rather than a homogeneous pooled temperature sample.
'''
t0=[(k,v) for k,v in strata.items() if v['lane']==lanes[0] and v['family']=='fluid_temperature'];assert len(t0)==26
tr=[];temp_rows=[]
for i,(key,v) in enumerate(t0,1):
 original=v['expected_support_ids'][0]['support_id'];case=v['expected_support_ids'][0]['case_id'];rr=['T'+f'{i:02d}',case];views={};component=None
 for lane in lanes:
  kk=lane+':'+key.split(':',1)[1];vv=strata[kk];assert len(vv['expected_support_ids'])==1
  ob=x['observation_context_before_metrics'][lane+':'+original];component=ob['support'].get('component','NULL');m=vv['full_cohort'];views[lane]={'stratum_id':kk,'expected_support_ids':vv['expected_support_ids'],'missing_support_ids':vv['missing_support_ids'],'full_cohort':m,'observation_context':ob,'operator_id':vv['operator_id'],'window_operator_id':vv['window_operator_id'],'relative_metrics':vv['relative_metrics'],'ratio_share_residual':vv['ratio_share_residual'],'source_pointer':'/result/strata/'+kk}
  rr.append(fmt(m['bias']) if m else 'NULL')
 rr.insert(2,component);rr.insert(3,'none' if all(not vv['missing_support_ids'] for vv in views.values()) else json.dumps({la:vv['missing_support_ids'] for la,vv in views.items()}));tr.append(rr);temp_rows.append({'pair_id':'T'+f'{i:02d}','case_id':case,'original_observation_id':original,'labelled_views':views})
text+=tab(['Pair ID','Case','Native component','Missing supports','search_00 deltaT [K]','search_01 deltaT [K]','search_02 deltaT [K]'],tr)
text+='''
The table reports local, source-defined discrepancies rather than an overall thermal accuracy grade. Positive and negative values retain their sign, and no new cross-observation mean, RMSE, percentage or uncertainty band is inferred. Any repeated values are justified only by the accepted receiver/source ancestry preserved with each view. Local support, averaging and property/closure limitations remain part of interpretation.

### What the accepted scalar comparison establishes

These accepted saved-data calculations make the source-defined flow groups and individual temperature discrepancies available for all ten cases under the three primary labels. They do not assess independent cooler performance, wall/heat/pressure fidelity or experimental physical validity. Full path/pressure/wall-profile assessment remains open under its own evidence gates. Historical mixed objectives remain at their issued sources: the new result explicitly leaves their replacement unavailable. The secondary legacy results below remain historical context, not new primary pooled temperature scores.
'''
(R/'PRIMARY_SCALAR_RESULTS.md').write_text(text)
(R/'data/PRIMARY_FLOW_TABLE.json').write_text(json.dumps({'source':'accepted/actual_scalars/RESULTS.json','source_sha256':H(A/'RESULTS.json'),'scope':'Copy only; no computation; shared assessment not independent repetitions','rows':flow_rows},indent=2)+'\n')
(R/'data/PRIMARY_TEMPERATURE_TABLE.json').write_text(json.dumps({'source':'accepted/actual_scalars/RESULTS.json','source_sha256':H(A/'RESULTS.json'),'scope':'Individual pairs only; no pooled temperature statistic; copied full precision','rows':temp_rows},indent=2)+'\n')
(R/'data/ACTUAL_PRESENTATION_RECEIPT.json').write_text(json.dumps({'source_sha256':H(A/'RESULTS.json'),'completion_sha256':H(A/'COMPLETION.json'),'flow_group_views':len(flow_rows),'individual_temperature_pairs':len(temp_rows),'labelled_temperature_views':78,'source_groups':102,'display_significant_digits':9,'arithmetic_recomputed':False,'evaluator_imported_or_executed':False,'observations_replayed':False,'new_plots':False,'producer_sha256':H(Path(__file__))},indent=2)+'\n')
print('Accepted metrics transcribed only:24 flow group views +26 individual T pairs/78 views; no evaluator/observer run')
