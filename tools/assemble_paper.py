#!/usr/bin/env python3
"""Integrate issued compact evidence into a working manuscript; no solver/scorer calls."""
from pathlib import Path
import json,re,hashlib,csv
R=Path(__file__).resolve().parents[1]
s=(R/'TECHNICAL_REPORT.md').read_text()
old=s.split('\n## Case and input contract before results')[0]
intro='''# Thermal and hydraulic assessment of a retained SAM model against ten TAMU CFD cases

## Abstract

A reduced pipe-network model must reproduce circulation and temperature while representing the paths that carry heat into and out of a natural-circulation loop. This working paper identifies three separately labelled terminal-search comparisons as primary and retains the legacy comparison as secondary context, across four nominal CFD training cases and all six previously exposed heater-power tests. It explains the actual input, thermal and hydraulic closures, regional observations and numerical acceptance separately from physical validation. Existing quantitative comparisons are retained, and missing matched pressure, wall-temperature and path-budget evidence is assigned to explicit analysis tasks. Cooler duty remains a supplied boundary condition. No new native solve, observer or parameter fit is performed by this manuscript integration.

## Introduction: SAM and the question addressed here

The System Analysis Module (SAM), developed at Argonne National Laboratory, is a system-analysis code for advanced non-light-water reactors. Its scope includes rapid whole-plant transient analysis, pipe networks and coupled fluid/solid components. SAM uses MOOSE with libMesh and PETSc for its computational framework, finite-element infrastructure and algebraic solvers. These capabilities make a pipe-and-wall representation available for engineering studies, but they do not establish the accuracy of a particular loop reduction. [SAM program description](https://www.anl.gov/nse/system-analysis-module).

The SAM User’s Guide describes component inputs, heat structures and example problems. It documents the fluid axial-conduction switch and distinguishes one-dimensional heat structures from two-dimensional wall meshes. Those descriptions help interpret a model deck; they do not certify the operator assembled by an older installed executable. This study therefore separates selected inputs, documented interface intent and available historical build evidence. [SAM User’s Guide, April 2025, Sections 4.4.1–4.4.3](https://publications.anl.gov/anlpubs/2025/05/196122.pdf).

Natural circulation couples the temperature field to buoyancy and hydraulic resistance. Heating changes fluid density, the resulting buoyancy drives flow, and the flow redistributes thermal energy. Wall conduction, exterior convection, radiation and exposed ends determine how much of the specified heating reaches the fluid or escapes to ambient. Agreement in net power or mass circulation can therefore coexist with errors in local temperatures and heat-transfer paths. The comparison must inspect these mechanisms separately.

The engineering question is whether one fixed pair of fitted thermal and hydraulic coefficients gives useful agreement across changes in heating under the supplied cooler duties. The retained model solves pressure, velocity, bulk fluid temperature and radial wall temperatures. Geometry, source properties and boundary inputs are fixed; the cap-transport attenuation and distributed-friction multiplier were calibrated and then frozen. Their numerical values are identified in the case record below, before any result.

The main comparison contains Salt1–Salt4 for training and all six retrospective tests: Salt2 at −5%, +5%, −10% and +10% heater power, and Salt4 at −10% and +10%. Prior exposure prevents a blind-validation interpretation. Computational agreement with these CFD observations is also distinct from validation against experiments or transfer to ACU/VCU facilities. The paper reports existing discrepancies in their native units and uses evidence status where a defensible performance tolerance is unavailable.

The resulting argument proceeds from actual cases and inputs to governing balances and heat paths, then to flow/temperature discrepancies, regional heat-transfer differences and native pressure diagnostics. The final analysis ledger identifies the work still required for matched physical-section budgets, pressure assessment and thermal-profile grades. This ledger keeps the paper actionable while preserving the retained baseline and scientific owner’s release authority.
'''
s=intro+'\n## Case and input contract before results'+s.split('\n## Case and input contract before results',1)[1]
# Integrate coordinator source definitions without selecting a new scientific lane.
contract=(R/'contracts/CASE_AND_OBSERVATIONS.md').read_text()
start=contract.index('| Cases | Flow reference |');end=contract.index('\n\nThe six retrospective',start)
observation='### Received observation definitions and scientific lanes\n\nThe coordinator’s [source-definition freeze](contracts/CONTRACT_FREEZE_RECEIPT.json), [case matrix](contracts/CASE_MATRIX.json) and [observation contract](contracts/CASE_AND_OBSERVATIONS.md) freeze all ten case identities, exact provenance and existing observation definitions. The status is SOURCE_DEFINITIONS_FROZEN_REVIEW_PENDING. This does not select a new model lane, admit observations or authorize scoring. Original candidate headers in the copied packet remain preserved under the coordinator’s freeze notice.\n\nThe quantitative tables in this paper retain the legacy frozen comparison. Three later terminal-winner input lanes remain separately identified in the matrix; they are not merged with the legacy decks merely because a coefficient point is shared. The original training contract contains four flow and fourteen fluid-temperature rows, while the separate later common comparison uses four flows and five temperatures. All six retrospective cases retain six flows and twelve temperatures. Those row sets and their objectives are not interchangeable.\n\nThe following received operator/window definitions explain the support before any reported errors. Typed missing windows remain NULL rather than assumed steady averages.\n\n'+contract[start:end]+'\n'
s=s.replace('## What is fixed, fitted, enforced, predicted or unknown',observation+'\n## What is fixed, fitted, enforced, predicted or unknown')
# MainSAM selected existing source lanes; do not transfer results by coefficient equality.
lane_note='''## Selected primary and legacy source lanes

[MainSAM’s source-lane guidance](contracts/SAM_SUPPORT_LOCK_GUIDANCE.json) selects search_00, search_01 and search_02 as PRIMARY terminal-campaign comparisons. Each keeps its own exact input, command, completion, freeze and received-result ancestry. The legacy frozen ten-case report is a separately labelled secondary reproduction and diagnostic context. A shared coefficient point, byte-identical deck or alias does not by itself establish execution or observation equivalence.

The three primary labels identify optimizer policies (A/B/C) applied to the same declared SAM model and coefficient definitions, as specified in the [controlling method protocol](accepted/method/PROTOCOL.md). They are not three alternative heat-transfer or friction-factor model forms. The [separate master model-form comparison](accepted/method/ALL_TEN_SHARED_OBSERVABLE_COMPARISON.md) retains its own sources and limits; this optimizer comparison does not complete the requested P6/localized comparison or certify compiled native equation bodies.

| Source lane | Paper role | Required identity and counting |
|---|---|---|
| search_00 | PRIMARY terminal comparison | Exact search_00 freeze and all-ten input/command/completion bindings; retain label. |
| search_01 | PRIMARY terminal comparison | Exact search_01 freeze and all-ten input/command/completion bindings; retain label. |
| search_02 | PRIMARY terminal comparison | Exact search_02 freeze and all-ten input/command/completion bindings; retain label. |
| Shared retrospective assessment | One six-case execution associated with the three exact freezes | Count once through the accepted deduplication receipt, not as three independent six-case tests. |
| legacy_frozen_ten_case_report | SECONDARY reproduction and existing diagnostic context | Retain its own source/receiver/run identity; not a terminal-lane substitute. |

The [accepted terminal assessment receipt](contracts/PRIMARY_FINAL_ASSESSMENT_RECEIPT.json) binds all three exact training freezes to the shared six-case execution. This ancestry is the basis for the single execution count; coefficient equality is not the basis. No test-error winner is selected, and all six cases remain retrospective.

The original observation contract is eighteen training rows (four flow and fourteen fluid temperatures) and eighteen retrospective rows (six flow and twelve temperatures). Wall temperatures, heat paths and pressure remain diagnostic. Physical32 mapping remains NULL. The quantitative legacy tables and issued legacy heat figure below retain that lane label; they are not relabelled terminal results. Lane-specific primary numerical tables require their actual typed received outputs and original receiver/source bindings before integration, without a new observer or scorer.

The [thermal-profile completion](contracts/THERMAL_READINESS_COMPLETION.json) receives source readiness only, with the [typed thermal-support catalog](contracts/THERMAL_SUPPORT.json). It does not receive endpoint/profile values, admit observations, grade predictions or qualify physical equivalence. Typed NULL endpoint receiving and mixed-radius limits remain explicit; no new score or runtime is selected.
'''
s=s.replace('## Case and input contract before results',lane_note+'\n## Legacy case and input contract before results')
s=s.replace('This does not select a new model lane, admit observations or authorize scoring.','That source-definition freeze alone did not select a scientific lane, admit observations or authorize scoring. MainSAM subsequently selected the existing source lanes described above; no new observation, score or runtime was selected.')
s=s.replace('## Solver acceptance and execution records','## Legacy solver acceptance and execution records')
s=s.replace('## Fitting method, observed errors and uncertainty','## Legacy fitting method, observed errors and uncertainty')
s=s.replace('### Per-case supported flow and temperature errors','### Legacy per-case supported flow and temperature errors')
s=s.replace('## Regional heat comparison for all four training and six retrospective tests','## Legacy regional heat comparison for all four training and six retrospective tests')
s=s.replace('### Legacy heat-transfer differences across all ten cases','### Legacy heat-transfer differences across all ten cases')
s=s.replace('The figure displays the issued legacy-lane signed difference, SAM minus CFD,','The figure displays the issued legacy-lane signed difference, SAM minus CFD,')
s=s.replace('![Legacy-lane signed regional heat-transfer differences in watts','![Legacy-lane signed regional heat-transfer differences in watts')
s=s.replace('## Pressure differences, friction and buoyancy','## Legacy pressure differences, friction and buoyancy')
s=s.replace('### Native Salt2 pressure budget','### Legacy native Salt2 pressure budget')
s=s.replace('MainSAM selected three primary terminal lanes and a secondary legacy lane; original18training/18test flow-fluidT rows, no new admission/scoring.','All-ten source definitions received; MainSAM selected three separately labelled primary terminal lanes and a secondary legacy lane. No new observation admission/scoring.')
s=s.replace('Source readiness catalog received; actual endpoint/profile receiving stays NULL. Wall/interface, complete path partition and temporal support remain incomplete.','Thermal readiness source catalog received; actual endpoint/profile receiving remains NULL. Wall/interface, complete path partition and temporal support remain incomplete.')
# MainSAM bounded heat-total engineering implication; no new calculation.
s=s.replace('Cap heat is counted once.','Because heater power $P$ and signed supplied cooler duty $Q_c$ are prescribed, the accepted steady reduced balance constrains total modeled ambient rejection $Q_w+Q_{cap}$ to their net input $P+Q_c$, within the existing 0.01 W global balance gate. Local temperatures, circulation and the division of that rejection among wall and cap paths remain conditional predictions under the fitted closures. Matching total rejection to this prescribed net budget is therefore not an independent prediction or validation of total heat loss or cooler capacity. Local path comparisons remain necessary and retain their support limitations. The [original reduced-balance checker](sources/heat/check_native_balances.py#L225-L250) records the unchanged residual and gate; it was not executed for this clarification.\n\nCap heat is counted once.')
# Annotated excerpt comprises literal selected lines, not a replacement runnable deck.
deck=(R/'inputs/as_run/salt_3/input.i').read_text().splitlines()
selected=deck[2:10]+['','# Selected ordinary wall parameter lines; remaining source deck is linked.']
start=next(i for i,l in enumerate(deck) if l.strip()=='[wall_stack_01]')
end=next(i for i in range(start+1,len(deck)) if deck[i].strip()=='[]')
selected+=deck[start:end+1]+['','# Selected pipe_00 lines; placement and remaining components omitted here.']
start=next(i for i,l in enumerate(deck) if l.strip()=='[pipe_00]');end=next(i for i in range(start+1,len(deck)) if deck[i].strip()=='[]')
selected+=[l for l in deck[start:end+1] if not l.strip().startswith(('position =','orientation ='))]
# Keep the original long material-wall assignment in full deck; identify omission explicitly.
selected=[l if len(l)<96 else '    # Long exact material assignment is retained in the standalone deck.' for l in selected]
excerpt='\n'.join(selected)+'\n';(R/'inputs/WORKED_SALT3_EXCERPT.txt').write_text(excerpt)
worked='''### Worked actual input: Salt3

The preceding Salt3 case table defines the physical question, inputs, boundary/initial conditions, mesh and gates for this example. The following selected lines are copied from its actual executed standalone deck; omitted placement, functions and other components remain in the complete input. This annotated excerpt is explanatory and is not a separate executable case.

```text
'''+excerpt+'''```

Global SC_WF carries the retained Darcy multiplier. The ordinary wall parameter object supplies hydraulic area/diameter, cylindrical radius, layer thicknesses, materials and radial elements; pipe_00 references that object and adds its actual axial length and fluid mesh. User_defined_WF_parameters selects the 64/Re friction form, while fluid_conduction=false is an explicit fluid switch. These friction settings do not identify the native thermal film correlation. The wall dimension declaration does not independently prove axial solid connectivity.

The [complete Salt3 executed input](inputs/as_run/salt_3/input.i), [native command](inputs/as_run/salt_3/EXACT_NATIVE_COMMAND.json), [completion](inputs/as_run/salt_3/completion.json) and [source translation](inputs/as_run/salt_3/MODEL_TRANSLATION.json) preserve the complete case. [MODEL_AND_INPUTS.md](MODEL_AND_INPUTS.md) provides all ten full case records and the source/input index. The shared base/coefficient/mask composition above is a later portable reconstruction; it is not substituted for the standalone deck that actually ran.
'''
s=s.replace('Each case’s exact command preserves application path,',worked+'\nEach case’s exact command preserves application path,')
# Comparison groups and source memberships are transcribed, not inferred as new geometric matches.
with (R/'sources/heat/SIGNED_HEAT_COMPARISON.csv').open() as f:rows=list(csv.DictReader(f))
base=[q for q in rows if q['case_id']=='salt_1']; groupmap=[]
for family,prefix in [('inner','I'),('direct_cap','C')]:
 subset=[q for q in base if q['path_kind']==family]
 if not subset and family=='direct_cap':subset=[q for q in base if q['path_kind']!='inner']
 for i,q in enumerate(subset,1):groupmap.append({'display_id':prefix+f'{i:02d}','path_kind':q['path_kind'],'group_id':q['group_id'],'SAM_sections':q['SAM_sections'],'CFD_patches':q['CFD_patches']})
assert len(groupmap)==20
(R/'data/COMPARISON_GROUPS.json').write_text(json.dumps({'source':'sources/heat/SIGNED_HEAT_COMPARISON.csv','limits':'Issued comparison groups; not a newly qualified physical-section crosswalk. Per-case source rows control membership.','groups':groupmap},indent=2)+'\n')
paths='''## Section heat-transfer and heat-loss pathways

The actual cases, stacks and boundary laws above define where heat can move. Solid heating is applied in specified heater annuli; the quartz test section has its own source. Coupled walls exchange heat with the fluid through the native film treatment, conduct radially through the selected layers, and reject heat through exterior convection and radiation. The cap sinks instead connect solved core-fluid temperature directly to ambient through their grouped transport law. Prescribed cooler removal enters the fluid ledger and is not an independently predicted heat-exchanger capacity.

The accepted local comparison groups are the available shared reporting units. They are not a newly proven one-to-one match between every physical CFD section and every native wall. The table gives exact issued group membership from the saved heat comparison, with compact display IDs used in the figure. Per-case rows remain authoritative; a physical32 mapping and conservative full path ledger remain NULL/unqualified in the received PAPER-003 source-only schemas. No source area, nearest coordinate or name similarity is used to create a new match.

| Display ID | Path family / group | Native section membership |
|---|---|---|
'''
for q in groupmap:paths+=f"| {q['display_id']} | {q['path_kind']} / {q['group_id']} | {q['SAM_sections'].replace('|',', ')} |\n"
paths+='''
The [machine-readable group map](data/COMPARISON_GROUPS.json) and [all signed case/group rates](sources/heat/SIGNED_HEAT_COMPARISON.csv) retain CFD patch membership, signs and watts. The following common model-path table identifies what each quantity means before the numerical heat comparison.

| Region or path | Model treatment and output | Interpretation limit |
|---|---|---|
| Main and quartz heaters | Specified solid volumetric generation; solved split toward fluid and exterior | Input generation is not an independently predicted heat rate. |
| Ordinary, fitting, quartz and heater walls | Layered radial conduction, native bulk film, exterior convection and T4 radiation | Equivalent radial conductivity is not intrinsic material conductivity; assembled axial connectivity remains unqualified. |
| Eleven folded side-wall paths | Already included in equivalent wall terms and exterior aggregates | Adding them as new parallel losses would double count them. |
| Seven cap surfaces / four sinks | Four beta-scaled core-fluid-to-ambient paths | Four predictions do not resolve seven independent cap temperatures or heats. |
| Cooler sections | Supplied signed fluid sink; core sections10/11 lack native wall/film states | Integral duty agreement does not qualify local wall flux, cooler skin temperature or independent capacity. |
| Other axial/branch/storage paths | Explicit fluid_conduction=false and wall dim_wall=1; Steady execution | Selected inputs and documented intent do not prove the exact assembled historical wall operator; no transient storage inference. |
'''
s=s.replace('## Legacy regional heat comparison for all four training and six retrospective tests',paths+'\n## Legacy regional heat comparison for all four training and six retrospective tests')
grades='''## Hydraulic and thermal performance evidence

The error tables above quantify supported observations; they do not supply universal pass/fail tolerances for a physical loop. The following evidence statuses grade what can presently be assessed. They are descriptive reporting categories, not new numerical gates, arbitrary letter grades or probability statements. PAPER-006 must establish any additional justified performance criteria before new scoring.

| Quantity | Current evidence grade | Supported use / next requirement |
|---|---|---|
| Mass circulation | Quantified computational discrepancy | All four training and six retrospective cases have admitted flow errors; operator/window caveats remain. A local-pressure fidelity claim needs matched ports and mechanical accounting. |
| Fluid temperature | Quantified computational discrepancy | All ten cases have supported rows with differing counts/operators. Training reconstruction and stored test rows retain distinct provenance; no common-window generalization estimate. |
| Wall temperature | Incomplete matched assessment | Related outputs exist, but no admitted wall-temperature score; exact material/interface/radius/support matching is required. Missing cooler wall states stay unavailable. |
| Regional fluid-to-wall heat | Descriptive grouped diagnostic | Sixteen inner groups per case have signed comparison rates; no new physical error threshold or independently resolved 28-wall comparison. |
| Cap heat | Descriptive grouped diagnostic | Four sink groups per case are compared separately; local branch temperature and source-boundary equivalence remain unqualified. |
| Static pressure and distributed wall term | Native diagnostic available; CFD local-loss assessment incomplete | Separate gravity, acceleration and irreversible resistance; matched surfaces/reference/frame and a supported work-to-pressure relation are still needed. |
| Cooler capacity | Imposed boundary | Duty is supplied, so this is not a prediction grade. |
| Reduced conservation and convergence | Original numerical gates assessed | Original case acceptance remains separate from implementation proof, CFD agreement and physical validation. |

A useful assessment can therefore report flow/temperature errors and inspect grouped heat/pressure diagnostics now. It must leave unavailable wall, local-loss and complete-path conclusions open. No result has been promoted from an imposed input or a numerical receipt into independent physical validation.
'''
s=s.replace('## Section heat-transfer and heat-loss pathways',grades+'\n## Section heat-transfer and heat-loss pathways')
figure='''### Legacy heat-transfer differences across all ten cases

The actual case/model/BC tables above control every row. The figure displays the issued legacy-lane signed difference, SAM minus CFD, in watts for each shared group; it performs no new field extraction or scoring. Rows preserve the four training cases followed by all six retrospective tests. Left columns I01–I16 are the shared inner-wall groups; right columns C01–C04 are the separate cap paths defined in the group map. Positive values mean larger SAM fluid-to-wall or fluid-to-ambient transfer under that family’s sign convention. A common color scale compares magnitudes but does not make the two families additive or statistically independent.

![Legacy-lane signed regional heat-transfer differences in watts for all four training and six retrospective cases. Source: issued SIGNED_HEAT_COMPARISON.csv; display groups: COMPARISON_GROUPS.json. Color shows descriptive computational differences, not physical error bounds.](figures/heat_difference.svg)

The cap and inner groups retain different physical meanings. Interpret their patterns using the pathway table and unresolved branch-temperature/operator qualifications, rather than treating a uniform color as a fitted local resistance. The [plot receipt](data/FIGURE_RECEIPT.json) identifies its source hash and programmatic layout checks; the figure has not been visually inspected.
'''
s=s.replace('## Legacy pressure differences, friction and buoyancy',figure+'\n## Legacy pressure differences, friction and buoyancy')
# Replace superseded active publication blocker with a live analysis ledger.
s=s.split('## Sources and publication state')[0]
s+='''## Incomplete analysis and coordinated next actions

The all-ten scope is fixed. Existing supported results are published here without claiming that the physical-section analysis is complete. The operational Sol coordinator receives the following missing deliverables; MainSAM alone authorizes scientific runtime and budgets, and the writer alone integrates reviewed material into this checkout.

| Task | Required next deliverable | Current limit in this paper |
|---|---|---|
| PAPER-001 | Source definitions frozen; independent review pending | MainSAM selected three primary terminal lanes and a secondary legacy lane; original18training/18test flow-fluidT rows, no new admission/scoring. |
| PAPER-003 | Source-supported physical-section/path crosswalk and conservative per-case ledger, including explicit NULL/unallocated terms | Issued16-inner/four-cap groups and source-only ledger schemas are received; physical32 mapping and unmatched evaluated quantities remain NULL. Full film/conduction/exterior/storage/branch ledger is incomplete. |
| PAPER-004 | Matched hydraulic metrics and mechanical/pressure decomposition across all ten | Flow errors and native diagnostics exist; matched CFD irreversible local loss is unqualified. |
| PAPER-005 | Matched fluid/wall profile and heat-loss-share assessment | Source readiness catalog received; actual endpoint/profile receiving stays NULL. Wall/interface, complete path partition and temporal support remain incomplete. |
| PAPER-006 | Freeze metrics/justified criteria before additional scoring; independent numerical review | Original raw-unit errors are reused; no new grade thresholds or uncertainty bounds introduced. |
| PAPER-007 | One versioned compact dataset/pipeline with exact producer receipts | Existing data drive current tables/figure; no duplicate native or field campaign. |

The writer’s exact coordination request, task ACK and publication receipt are retained with the author request bundle. Each incoming analysis must identify its actual case, input/config/CLI/completion, physical support, signs/units, exposure and evidence limits. Unavailable quantities remain explicit rather than receiving plausible values. This working-paper status allows useful source publication while the named assessment work proceeds.

## Sources, reproducibility and publication

The active author-selected source is GitHub Andresfierro231/sam-report. The original main.tex is preserved in Git history and history/initial_main.tex. The earlier blocked Overleaf route and issued local technical report are historical evidence, not current publication dependencies. SOURCE_INDEX.md/JSON preserve exact original paths, compact copies and hashes; TECHNICAL_REPORT.md is the prior issued existing-evidence report, including its historical status statements. MODEL_AND_INPUTS.md and inputs/ preserve the runnable historical standalone decks separately from portable include reconstructions.

Run python3 tools/present_actual_scalars.py to transcribe accepted scalar outputs without evaluating them, and python3 tools/plot_heat_difference.py to reproduce the figure from the issued CSV, python3 tools/render_latex.py to render this Markdown into native LaTeX, and bash build.sh to compile. These operations do not launch SAM/CFD or recompute the original scores. The checked PDF is paper.pdf; build receipts record actual compiler identity. Visual PDF/image inspection requires separate named approval.

## References

[R1] Argonne National Laboratory. [System Analysis Module program description](https://www.anl.gov/nse/system-analysis-module). Accessed December17,2026. Used for SAM’s purpose, framework and component capabilities, not validation of this loop.

[R2] Rui Hu and colleagues. [SAM User’s Guide](https://publications.anl.gov/anlpubs/2025/05/196122.pdf), ANL/NSE-19/18 Rev.2, April2025, Sections4.4.1–4.4.3. Used as documented interface intent, not source-to-binary proof for the January2025 lite package.
'''
# Accepted immutable scalar output is transcribed, never evaluated by the paper workflow.
primary=(R/'PRIMARY_SCALAR_RESULTS.md').read_text()
s=s.replace('## Legacy solver acceptance and execution records',primary+'\n## Legacy solver acceptance and execution records')
s=s.replace('Lane-specific primary numerical tables require their actual typed received outputs and original receiver/source bindings before integration, without a new observer or scorer.','Lane-specific primary scalar tables below now transcribe accepted immutable outputs with their exact receiver/source bindings; no new observer or scoring is performed by the paper workflow.')
s=s.replace('No new observation, score or runtime was selected.','That source-only stage selected no new observation, score or runtime; the later accepted scalar postprocessing is documented below.')
s=s.replace('no new observation, score or runtime was selected.','the source-only guidance selected no new observation or native runtime; accepted scalar postprocessing is documented below.')
s=s.replace('no new score or runtime is selected.','that source-readiness packet alone selects no score or native runtime. The accepted original scalar comparison below is distinct from pending endpoint/profile receiving.')
s=s.replace('PAPER-006 must establish any additional justified performance criteria before new scoring.','PAPER-006 froze qualified reporting definitions; no arbitrary performance criteria or physical-error tolerance was introduced. The accepted primary section uses literal flow groups and individual temperature pairs.')
s=s.replace('| PAPER-006 | Freeze metrics/justified criteria before additional scoring; independent numerical review | Original raw-unit errors are reused; no new grade thresholds or uncertainty bounds introduced. |','| PAPER-006 | Qualified definitions and actual scalar receiving accepted | Source-group flow metrics and individual temperature pairs are copied from the immutable result; no relative/diagnostic/physical-validation promotion. |')
s=s.replace('| PAPER-007 | One versioned compact dataset/pipeline with exact producer receipts | Existing data drive current tables/figure; no duplicate native or field campaign. |','| PAPER-007 | Immutable saved-scalar evaluation completed and received | RESULTS/COMPLETION and MainSAM receiving are preserved; writer only transcribes outputs. Remaining non-scalar analysis is separate; no rerun. |')
s=s.replace('## Hydraulic and thermal performance evidence','## Secondary legacy performance evidence')
s=s.replace('## Legacy solver acceptance and execution records',(R/'NATIVE_MODEL_ACCOUNTING.md').read_text()+'\n## Legacy solver acceptance and execution records')
# Finite failed receiving/source evidence; no evaluator, field read or retry.
s=s.replace('## Legacy solver acceptance and execution records',(R/'WALL_RECEIVING_STATUS.md').read_text()+'\n## Legacy solver acceptance and execution records')
s=s.replace('| Wall temperature | Incomplete matched assessment | Related outputs exist, but no admitted wall-temperature score; exact material/interface/radius/support matching is required. Missing cooler wall states stay unavailable. |','| Wall temperature | Strict receiving rejected; matched assessment incomplete | One saved-wall receiving attempt failed interval support before CFD endpoint comparison; endpoint equivalence and cause remain unestablished. No accepted wall values/score. Missing cooler wall states stay unavailable. |')
s=s.replace('| Static pressure and distributed wall term | Native diagnostic available; CFD local-loss assessment incomplete | Separate gravity, acceleration and irreversible resistance; matched surfaces/reference/frame and a supported work-to-pressure relation are still needed. |','| Static pressure and distributed wall term | Native diagnostic available; matched CFD assessment incomplete | The named primary inventory lacks the reviewed pressure-port producer/operator bridge; this is not global pressure-data absence. Gravity, acceleration and irreversible resistance remain distinct. |')
s=s.replace('| PAPER-005 | Matched fluid/wall profile and heat-loss-share assessment | Source readiness catalog received; actual endpoint/profile receiving stays NULL. Wall/interface, complete path partition and temporal support remain incomplete. |','| PAPER-005 | Matched fluid/wall profile and heat-loss-share assessment | One strict saved-wall receiving attempt rejected before CFD endpoint comparison; no accepted wall values. Endpoint equivalence, cause and revised policy remain unestablished; no retry selected. |')
# Exact accepted copied static-pressure artifact, distinct archived CFD context.
s=s.replace('## Legacy solver acceptance and execution records',(R/'PRESSURE_E2_DIAGNOSTIC.md').read_text()+'\n## Legacy solver acceptance and execution records')
s=s.replace('| Static pressure and distributed wall term | Native diagnostic available; matched CFD assessment incomplete | The named primary inventory lacks the reviewed pressure-port producer/operator bridge; this is not global pressure-data absence. Gravity, acceleration and irreversible resistance remain distinct. |','| Static pressure and distributed wall term | Native accounting and conditional archived-snapshot static-Pa diagnostic | Exact ten-row copied pressure artifact accepted with limits; current-primary port equivalence and irreversible-loss assessment remain unqualified. No score, fit or physical-validation claim. |')
s=s.replace('| PAPER-004 | Matched hydraulic metrics and mechanical/pressure decomposition across all ten | Flow errors and native diagnostics exist; matched CFD irreversible local loss is unqualified. |','| PAPER-004 | Matched hydraulic metrics and mechanical/pressure decomposition across all ten | Conditional ten-case static-Pa comparison to distinct archived snapshots accepted as a copied diagnostic only. Current-primary CFD equivalence and irreversible loss remain unqualified; task stays open. |')
(R/'REPORT.md').write_text(s)
model='''# Actual SAM model and inputs

This companion preserves the SECONDARY legacy case/model/BC/input definitions before interpreting its results. Primary search_00/01/02 source identities are separate in contracts/SAM_SUPPORT_LOCK_GUIDANCE.json; these legacy copies are not substituted by coefficient equality. Read the main paper’s common table and every relevant case table first. The retained model is known-duty conditional; selected switches, documentation and assembled-term evidence remain distinct.

'''+(R/'TECHNICAL_REPORT.md').read_text().split('## Case and input contract before results',1)[1].split('## What is fixed, fitted, enforced, predicted or unknown',1)[0]
model+='\n## Governing equations, dimensions, material laws and worked input\n\nThese are explained in REPORT.md before its result sections. Exact standalone inputs, native command/config/completion and all geometry/material/source files are in inputs/as_run/<case>/. Portable masks are in inputs/training/ and inputs/testing/ and include inputs/sam_base.i followed by inputs/model_coefficients.i. SOURCE_INDEX.json pins every original source and compact copy. No future template replaces an actual executed deck.\n'
(R/'MODEL_AND_INPUTS.md').write_text(model)
(R/'data/PAPER_SCOPE.json').write_text(json.dumps({'training':['salt_1','salt_2','salt_3','salt_4'],'retrospective_tests':['salt2_lo5q','salt2_hi5q','salt2_lo10q','salt2_hi10q','salt4_lo10q','salt4_hi10q'],'author_confirmed_all_six':True,'new_solver_calls':0,'source':'Author REQUEST.md/TASKS.json; original case records in SOURCE_INDEX.json','status':'Working paper; all-ten supported results present, missing matched/path analysis explicitly assigned'},indent=2)+'\n')
print('Working paper assembled; all ten retained in main body; words',len(s.split()))
