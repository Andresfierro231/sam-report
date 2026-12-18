# Ten-case SAM–CFD signed heat comparison

The engineering question is whether the retained, fitted SAM pipe model reproduces the distribution of CFD fluid-to-wall heat transfer across the four nominal cases and six previously exposed heater-power tests. This calculation compares existing accepted numerical summaries. It performs no new solve and cannot establish physical validation.

| Model and comparison item | Definition and scope |
|---|---|
| Physical status | Computational TAMU natural-circulation loop comparison; the six test cases are retrospective transfer assessments, not blind predictions. |
| SAM model and unknowns | Native steady PBPipe fluid sections coupled to cylindrical multilayer walls. The actual mass, momentum and reduced energy equations, closures, meshes, property laws and all numerical controls are recorded in each executed case record below. |
| Geometry and material laws | The executed 32-section/28-wall model and each original case record control dimensions and steel, insulation and special material stacks. No coordinate fitting, area rescaling, mesh change or material-law change occurs here. |
| Boundary and initial conditions | Heating, ambient conditions, prescribed cooler duty, initial state and pressure reference are the original per-case inputs below. Prescribed cooling duty is not predicted cooling. |
| Fixed and fitted quantities | One retained frozen branch-transport factor and Darcy friction multiplier apply to all ten cases; actual values and identity are taken from the linked final freeze. This calculation performs no fitting or test-based parameter update. |
| SAM acceptance | Existing native launch and MPI endpoint proofs, cleanup, same-process IO identities and original mass, global reduced heat, solid heat, laminar, fluid-temperature-domain and positive-pressure gates are rechecked from accepted compact records. Historical nominal source-flag absence remains explicit. |
| CFD source | Exact case/time/source/mesh and native 64-rank commitments come from the canonical primary metadata and original per-case TIME receipts. Native heat.q is re-evaluated heat flux, not literal stored wallHeatFlux, as-run custom RC flux or exterior heat loss. |
| Time and runtime | SAM is the existing steady reduced solution; CFD comprises individual stored instantaneous checkpoints. No temporal mean, stationarity, wall storage or common physical steady state is inferred. This compact-only receiving operation is bounded to 120 seconds of wall and CPU time, 4 GiB address space, one CPU and no native solver calls. |
| Observation and sign | Sixteen shared inner-wall groups sum minus SAM wall-to-fluid watts and CFD outward heat.q-integrated watts. Four direct ambient-cap paths remain separate. No 28-section CFD disaggregation is inferred. |
| Arithmetic and checks | The existing signed comparison function and original absolute 1e-10 plus relative 1e-9 partition checks are reused without change. Differences are descriptive; no new score, threshold or calibration target is introduced. |
| Execution/provenance | Metadata index is completed and first/late checked before numerical payload access. Exact freeze, accepted six-test context, case inputs, included base/coefficient/mask reconstruction and native custody are joined to the completed ten-case input export. Whole-source and metadata read identities are recorded; no raw fields, Exodus, CSV, logs, new observer, parser or solver are opened. |
| Limits | Original CFD wall-fidelity, physical/reference and full-conservative flags remain false. Outer skin temperature, native full enthalpy/internal energy, complete physical support equivalence, irreversible pressure loss and full five-family agreement remain unqualified. |

The complete original case records below provide the equations, material applicability, source allocation, initial and boundary values, mesh, solver controls, acceptance and simulated-time limits before any comparison values. The paired standalone decks are the actual executed inputs; portable masks are archived separately and have not been rerun by this comparison.

| Case | Actual model, assumptions and boundary record | Executed input |
|---|---|---|
| salt_1 | [case record](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/0338f423cd5b870cf0b627ec/actual/CASE_RECORD.md) | [executed input](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/0338f423cd5b870cf0b627ec/actual/input.i) |
| salt_3 | [case record](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/97ac6bcb6f233ee499bb88e1/actual/CASE_RECORD.md) | [executed input](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/97ac6bcb6f233ee499bb88e1/actual/input.i) |
| salt_2 | [case record](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/83d50f223d0efbe25c9447ed/actual/CASE_RECORD.md) | [executed input](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/83d50f223d0efbe25c9447ed/actual/input.i) |
| salt_4 | [case record](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/ccb3a126b43f8e005ecfb3a5/actual/CASE_RECORD.md) | [executed input](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/ccb3a126b43f8e005ecfb3a5/actual/input.i) |
| salt2_lo5q | [case record](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/f92e28a75606c7891d336c9a/actual/CASE_RECORD.md) | [executed input](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/f92e28a75606c7891d336c9a/actual/input.i) |
| salt2_hi5q | [case record](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/36e55e0de3001ffae0e4abf0/actual/CASE_RECORD.md) | [executed input](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/36e55e0de3001ffae0e4abf0/actual/input.i) |
| salt2_lo10q | [case record](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/fef4f43e7748d133746b2ab0/actual/CASE_RECORD.md) | [executed input](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/fef4f43e7748d133746b2ab0/actual/input.i) |
| salt2_hi10q | [case record](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/19a226d6845f3a7796209f44/actual/CASE_RECORD.md) | [executed input](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/19a226d6845f3a7796209f44/actual/input.i) |
| salt4_lo10q | [case record](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/3305951d327f1513ef6581f2/actual/CASE_RECORD.md) | [executed input](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/3305951d327f1513ef6581f2/actual/input.i) |
| salt4_hi10q | [case record](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/daac06df96c69b274537401a/actual/CASE_RECORD.md) | [executed input](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/daac06df96c69b274537401a/actual/input.i) |

**salt_1 actual paths:** `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/0338f423cd5b870cf0b627ec/actual/CASE_RECORD.md`; `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/0338f423cd5b870cf0b627ec/actual/input.i`

**salt_3 actual paths:** `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/97ac6bcb6f233ee499bb88e1/actual/CASE_RECORD.md`; `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/97ac6bcb6f233ee499bb88e1/actual/input.i`

**salt_2 actual paths:** `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/83d50f223d0efbe25c9447ed/actual/CASE_RECORD.md`; `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/83d50f223d0efbe25c9447ed/actual/input.i`

**salt_4 actual paths:** `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/ccb3a126b43f8e005ecfb3a5/actual/CASE_RECORD.md`; `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/ccb3a126b43f8e005ecfb3a5/actual/input.i`

**salt2_lo5q actual paths:** `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/f92e28a75606c7891d336c9a/actual/CASE_RECORD.md`; `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/f92e28a75606c7891d336c9a/actual/input.i`

**salt2_hi5q actual paths:** `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/36e55e0de3001ffae0e4abf0/actual/CASE_RECORD.md`; `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/36e55e0de3001ffae0e4abf0/actual/input.i`

**salt2_lo10q actual paths:** `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/fef4f43e7748d133746b2ab0/actual/CASE_RECORD.md`; `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/fef4f43e7748d133746b2ab0/actual/input.i`

**salt2_hi10q actual paths:** `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/19a226d6845f3a7796209f44/actual/CASE_RECORD.md`; `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/19a226d6845f3a7796209f44/actual/input.i`

**salt4_lo10q actual paths:** `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/3305951d327f1513ef6581f2/actual/CASE_RECORD.md`; `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/3305951d327f1513ef6581f2/actual/input.i`

**salt4_hi10q actual paths:** `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/daac06df96c69b274537401a/actual/CASE_RECORD.md`; `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/daac06df96c69b274537401a/actual/input.i`

[Final model freeze](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/MODEL_FREEZE.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/MODEL_FREEZE.json`

[Four-case training fit](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/fit_all_nominal/FIT_RESULT.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/fit_all_nominal/FIT_RESULT.json`

[Original six-test prediction journal](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/fixed_assessments/FROZEN_SIX_TEST_PREDICTIONS.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/fixed_assessments/FROZEN_SIX_TEST_PREDICTIONS.json`

[Original test assessment](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/TEST_ASSESSMENT.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/TEST_ASSESSMENT.json`

[Actual ten-case input package](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/model_exports/2026/12/11/legacy_frozen_ten_case_inputs_01/README.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/model_exports/2026/12/11/legacy_frozen_ten_case_inputs_01/README.md`

[CFD case/time/source records](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/releases/cfd_combined_all_ten_rollout_03/CASE_TABLE.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/releases/cfd_combined_all_ten_rollout_03/CASE_TABLE.md`


## Paired CFD cases and executed input package

Each CFD case record below identifies its original geometry, properties, heating/cooling/ambient configuration, selected time and native observation limits. SAM records above remain the actual executed models. The shared input package below reconstructs each corresponding executed deck; the comparison performs no new native solve.

[salt_1 CFD case record](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt_1__7884/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt_1__7884/CASE_RECORD.md`

[salt_2 CFD case record](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_salt2_exception_01/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_salt2_exception_01/CASE_RECORD.md`

[salt_3 CFD case record](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt_3__7618/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt_3__7618/CASE_RECORD.md`

[salt_4 CFD case record](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt_4__10000/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt_4__10000/CASE_RECORD.md`

[salt2_lo5q CFD case record](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt2_lo5q__10275/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt2_lo5q__10275/CASE_RECORD.md`

[salt2_hi5q CFD case record](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt2_hi5q__9780/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt2_hi5q__9780/CASE_RECORD.md`

[salt2_lo10q CFD case record](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt2_lo10q__14805/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt2_lo10q__14805/CASE_RECORD.md`

[salt2_hi10q CFD case record](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt2_hi10q__13765/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt2_hi10q__13765/CASE_RECORD.md`

[salt4_lo10q CFD case record](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt4_lo10q__15390/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt4_lo10q__15390/CASE_RECORD.md`

[salt4_hi10q CFD case record](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt4_hi10q__15650/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt4_hi10q__15650/CASE_RECORD.md`

The common base and frozen coefficient include apply to all ten masks. Each mask retains its original heating, cooling and ambient inputs.

[Shared SAM base input](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/model_exports/2026/12/11/legacy_frozen_ten_case_inputs_01/sam_base.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/model_exports/2026/12/11/legacy_frozen_ten_case_inputs_01/sam_base.i`

[Frozen model coefficient include](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/model_exports/2026/12/11/legacy_frozen_ten_case_inputs_01/model_coefficients.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/model_exports/2026/12/11/legacy_frozen_ten_case_inputs_01/model_coefficients.i`

[salt_1 portable include mask](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/model_exports/2026/12/11/legacy_frozen_ten_case_inputs_01/training/salt_1.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/model_exports/2026/12/11/legacy_frozen_ten_case_inputs_01/training/salt_1.i`

[salt_2 portable include mask](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/model_exports/2026/12/11/legacy_frozen_ten_case_inputs_01/training/salt_2.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/model_exports/2026/12/11/legacy_frozen_ten_case_inputs_01/training/salt_2.i`

[salt_3 portable include mask](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/model_exports/2026/12/11/legacy_frozen_ten_case_inputs_01/training/salt_3.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/model_exports/2026/12/11/legacy_frozen_ten_case_inputs_01/training/salt_3.i`

[salt_4 portable include mask](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/model_exports/2026/12/11/legacy_frozen_ten_case_inputs_01/training/salt_4.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/model_exports/2026/12/11/legacy_frozen_ten_case_inputs_01/training/salt_4.i`

[salt2_lo5q portable include mask](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/model_exports/2026/12/11/legacy_frozen_ten_case_inputs_01/testing/salt2_lo5q.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/model_exports/2026/12/11/legacy_frozen_ten_case_inputs_01/testing/salt2_lo5q.i`

[salt2_hi5q portable include mask](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/model_exports/2026/12/11/legacy_frozen_ten_case_inputs_01/testing/salt2_hi5q.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/model_exports/2026/12/11/legacy_frozen_ten_case_inputs_01/testing/salt2_hi5q.i`

[salt2_lo10q portable include mask](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/model_exports/2026/12/11/legacy_frozen_ten_case_inputs_01/testing/salt2_lo10q.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/model_exports/2026/12/11/legacy_frozen_ten_case_inputs_01/testing/salt2_lo10q.i`

[salt2_hi10q portable include mask](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/model_exports/2026/12/11/legacy_frozen_ten_case_inputs_01/testing/salt2_hi10q.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/model_exports/2026/12/11/legacy_frozen_ten_case_inputs_01/testing/salt2_hi10q.i`

[salt4_lo10q portable include mask](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/model_exports/2026/12/11/legacy_frozen_ten_case_inputs_01/testing/salt4_lo10q.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/model_exports/2026/12/11/legacy_frozen_ten_case_inputs_01/testing/salt4_lo10q.i`

[salt4_hi10q portable include mask](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/model_exports/2026/12/11/legacy_frozen_ten_case_inputs_01/testing/salt4_hi10q.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/model_exports/2026/12/11/legacy_frozen_ten_case_inputs_01/testing/salt4_hi10q.i`

[Complete archived as-run inputs, commands, geometry, materials, closures and evidence](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/model_exports/2026/12/11/legacy_frozen_ten_case_inputs_01/README.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/model_exports/2026/12/11/legacy_frozen_ten_case_inputs_01/README.md`

