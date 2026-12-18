<!-- SOURCE_DEFINITIONS_FROZEN_20261217 -->
Operational freeze: all-ten roster, exact provenance and existing observation definitions received by Sol coordinator. Declared source gaps remain unresolved; this does not select a new model lane, admit new wall/heat/pressure observations, authorize scoring or establish physical validation. Original candidate bytes remain under operations/contract_sources/.
<!-- END SOURCE_DEFINITIONS_FROZEN_20261217 -->

# Candidate ten-case model and observation contract

**Status: candidate for coordinator receiving; no scientific model promotion or new reporting metric freeze.** This packet describes the existing legacy ten-case comparison and separately identifies later terminal-winner inputs. All four nominal training cases and all six previously exposed retrospective cases remain in the main-paper roster.

The engineering question is how well the steady SAM model reproduces TAMU CFD circulation, fluid temperatures and support-qualified thermal/hydraulic diagnostics when heater powers, ambient conditions and cooler duty are supplied. Agreement answers a computational comparison question. Independent air-side cooler prediction and experimental physical validation require separate evidence.

[Machine-readable case matrix, exact commands, hashes and missing values](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-17_OPS-TRANS-003_durable_agent_team/author_requests/2026-12-17_sam_cfd_validation_paper/operations/contract_sources/CASE_MATRIX.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-17_OPS-TRANS-003_durable_agent_team/author_requests/2026-12-17_sam_cfd_validation_paper/operations/contract_sources/CASE_MATRIX.json`

## Model and input context before any result

This packet contains source definitions and provenance checks, not calculated prediction errors. The table describes the legacy model whose inputs appear in the existing comprehensive report. Each later search winner has its own coefficient include and archived as-run inputs; those lanes must remain distinct.

| Item | Source-defined model and limits |
|---|---|
| Model and unknowns | Native SAM pressure [Pa], axial velocity [m/s], fluid and cylindrical layered-wall temperature [K] |
| Equations/closures | Native 1D mass/momentum/sensible transport; temperature-dependent properties; fD=eta*64/Re; radial wall conduction, native bulk-film exchange, exterior convection and nonlinear T^4 radiation |
| Geometry/topology | Exact common geometry and source wall layer/area checks against preserved solve_12; 32 sections, 28 cylindrical walls, closed main path, no artificial reservoir/outlet/pump |
| Ordinary dimensions | Bore22.098mm; radial steel1.651mm; radial insulation35.56mm. Quartz bore21mm/radial2.2mm; fitting and heater stacks in DIMENSIONS_AND_RESISTANCE.json |
| Mesh/basis | 112 axial linear FE elements,8 radial insulation elements/2 in other layers; TRAP FIRST. No full mesh independence claim |
| Nonlinear/linear controls | FD Jacobian/fullSMP/preonly LU SuperLU_DIST; nlrel/nlabs1e-8, max30; ltol1e-6,max200. No tolerance relaxation |
| Numerical gates | Relative mass spread<=1e-6; whole reduced heat and section solid \|residual\|<=.01W; finite positive properties/pressure; fluid420–695K/Re<2300. Native process and scientific gates separate |
| Terms retained and omitted | Mass, momentum, sensible transport, gravity, acceleration, Darcy friction, radial multilayer conduction, bulk fluid-wall film, exterior convection and nonlinear radiation. Axial solid/fluid conduction is a declared historical modeling omission; the available input/source trace does not certify historical wall-kernel assembly. Separate side-branch transport and full CFD enthalpy/pressure-work equivalence remain unresolved. |
| Fluid laws and applicability | Density rho = 2293.6 − 0.7497 T [kg/m³], T [K]; Cp = 1423.47 J/(kg K); viscosity and conductivity use the archived 102-knot table. The 420–695 K gate is an unpadded-table admission interval, not a verified liquid-phase boundary or independent correlation-validity range. Two endpoint padding knots do not extend physical validity. |
| Solid laws and applicability | Archived solid polynomials and geometry-equivalent conductivity factors; exact layers, dimensions and radial resistance are in each DIMENSIONS_AND_RESISTANCE.json and executed deck. Equivalent radial properties do not establish axial properties. |
| Fixed quantities | Geometry, material-law tables, layer factors, sources, ambient, convection hA and radiation area/emissivity remain the archived prescribed inputs. Fixed does not mean independently measured or trusted. |
| Estimated quantities | beta=0.4214328637393796 in[0,1], eta=1.7748101693393585 in[1,4], global across cases. No statistical confidence interval or physical property identification implied |
| Boundary and initial conditions | Closed main path with pressure datum 101000 Pa; initialized velocity 0.02 m/s and case-dependent temperature below. Main heater power acts in the original heater annuli; the 37 W test source acts in quartz. Negative signed cooler power is imposed in the original cooler sections. No target mass flow or target outlet temperature is prescribed. |
| Allocation and exact geometry | MODEL_TRANSLATION.json binds all source sections/allocations. SOURCE_GEOMETRY.json and DIMENSIONS_AND_RESISTANCE.json retain geometry and layer evidence. No new patch-to-section inference is made. |
| Requested/accepted physical time | SAM execution is steady: physical timestep and transient horizon are NULL/not applicable. Event 1 is not one second. CFD observations use saved simulated checkpoints; observer wall duration is computational cost, not simulated evolution time. |
| Failure and convergence | Actual completion and analysis receipts control process finality, original numerical gates and qualification. The historical prepared-case prose is retained even where execution receipts exist; it cannot replace them. |
| Output/reference | Native pressure [Pa], velocity [m/s], mass [kg/s], fluid/wall temperature [K] and signed heat [W] retain their original support and operator. Frozen calibration targets cover mass circulation and fluid temperature only. |
| Numerical/physical limits | No mesh-independence, complete same-observable CFD uncertainty, stationarity, independently predicted cooling, experimental validity or full-conservative correspondence is established by matching source hashes or reduced balances. |

[Original model, property-domain caveat and frozen weighting definitions](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/REPORT.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/REPORT.md`

## Ten prescribed cases

Values below are specified source inputs, not measured outputs or predictions. Signed cooler power is negative for removal. Both main heating and prescribed cooler removal vary in the retrospective cases; the test heater remains 37 W. Full precision, all patch boundary coefficients, source identities and evidence limits remain in the machine-readable case matrix.

| Case | Role/exposure | Main heater [W] | Test heater [W] | Signed cooler [W] | Ambient [K] | Initial fluid T [K] | CFD diagnostic checkpoint [s] |
|---|---|---:|---:|---:|---:|---:|---:|
| salt_1 | training/development | 232.3 | 37 | -135.603177847 | 299.11 | 440 | 7884 |
| salt_2 | training/development | 265.7 | 37 | -136.350739906 | 299.19 | 447 | 7915 |
| salt_3 | training/development | 297.5 | 37 | -150.769638673 | 299.79 | 459 | 7618 |
| salt_4 | training/development | 337.6 | 37 | -169.226815038 | 299.97 | 475 | 10000 |
| salt2_lo5q | exposed retrospective | 252.415 | 37 | -129.53320291 | 299.19 | 447 | 10275 |
| salt2_hi5q | exposed retrospective | 278.985 | 37 | -143.168276901 | 299.19 | 447 | 9780 |
| salt2_lo10q | exposed retrospective | 239.13 | 37 | -122.715665915 | 299.19 | 447 | 14805 |
| salt2_hi10q | exposed retrospective | 292.27 | 37 | -149.985813896 | 299.19 | 447 | 13765 |
| salt4_lo10q | exposed retrospective | 303.84 | 37 | -152.304133534 | 299.97 | 475 | 15390 |
| salt4_hi10q | exposed retrospective | 371.36 | 37 | -186.149496542 | 299.97 | 475 | 15650 |

The diagnostic checkpoints above identify instantaneous stored CFD states for the native operator collection. They are not the time windows of every flow or temperature reference, requested evolution endpoints, or proof of a common steady state. Original CFD evolution argv, accepted timesteps and full requested/accepted horizons remain NULL in this packet; the exact observer argv and completion are available per case.

## Observation definitions and exposure

The original native contract admits four training flow observations and fourteen training temperatures. The later common master–native comparison uses four training flows and five training temperatures. Both retain six retrospective flow observations and twelve temperatures. These are different row sets; their objectives must not be compared as identical assessments.

[Separate common master–native observation contract](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/master_form_equation_comparison_01/ALL_TEN_SHARED_OBSERVABLE_COMPARISON.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/master_form_equation_comparison_01/ALL_TEN_SHARED_OBSERVABLE_COMPARISON.md`

Each admitted row retains its original CFD support, source coordinate, operator, source hash, window/checkpoint and native component/local axial position in CASE_MATRIX.json. Native uniform cross-section states are compared under the declared one-dimensional approximation, using original coordinate bracketing/interpolation. A nearest-node, nearest-zone or matching-name rule is not introduced. The rigid source-frame permutation is CFD (x,y,z) to SAM (z,x,y).

| Cases | Flow reference | Fluid-temperature reference and time support |
|---|---|---|
| salt_1 | Original terminal-window mass reference; 7284–7884 s | TP4/TP5 exported physical point probes; arithmetic mean of 601 one-second samples over 7284–7884 s |
| salt_2, salt_3, salt_4 | Magnitude of signed mass sum at the declared right-middle CFD facezone; individual checkpoints 7915, 7618, 10000 s | Four original source-centroid transport-temperature references per case; signed mass-flux sensible-equivalent temperature with source reference h = Cp(T−298.15 K). Not an area mean or centerline value. The later common comparison uses only the supported left-test-section temperature per case. |
| salt2_lo5q, salt2_hi5q | Historical released terminal scalar circulation; exact window NULL in admitted row | TP4/TP5 processed adjacent-span boundary-layer ray/core reconstructions; unweighted mean of two reconstructed t_core_k values per TP. Explicit window NULL. The retained probe-header location does not turn these values into direct point-probe measurements. |
| salt2_lo10q | Released terminal circulation; exact flow window NULL in admitted row | TP4/TP5 point-probe mean over 301 samples, 14507–14807 s |
| salt2_hi10q | Released terminal circulation; exact flow window NULL in admitted row | TP4/TP5 point-probe mean over 301 samples, 13469–13769 s |
| salt4_lo10q | Released terminal circulation; exact flow window NULL in admitted row | TP4/TP5 point-probe mean over 301 samples, 15092–15392 s |
| salt4_hi10q | Released terminal circulation; exact flow window NULL in admitted row | TP4/TP5 point-probe mean over 301 samples, 15354–15654 s |

The six retrospective cases were exposed in earlier work. This packet permits no retuning, blind-test claim or inference that the mixed instantaneous, reconstructed and time-averaged references are homogeneous repeated measurements.

## Weights and unavailable observations

Existing flow normalization is max(|reference mass flow|, 10⁻⁶ kg/s). Temperature normalization is the fixed historical nominal-parent six-TP range: Salt1 10.082915730769287 K, Salt2 8.97046438461524 K, Salt3 8.132970423076927 K, Salt4 6.627807038461583 K. Test rows retain the nominal-parent scale. The raw temperature target scale of 1 is a historical placeholder; these engineering ranges are neither measurement standard deviations nor error tolerances.

The original complete-cohort objective gives equal weight to flow and temperature, equal weight to required cases within each family, and averages normalized squared residuals within each case/family. Original accumulation order and source scores remain authoritative. Raw-unit row-pooled errors use a different weighting. No objective, error, grade, threshold or uncertainty interval is calculated or adopted here. Missing required support remains NULL with its reason; it is not a zero residual or a smaller denominator.

[Historical engineering scales and their source operators](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/training/TEMPERATURE_NORMALIZATION.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/training/TEMPERATURE_NORMALIZATION.json`

| Diagnostic family | Existing support and mandatory limit |
|---|---|
| Fluid-to-wall heat [W] | Existing signed sixteen-group inner-wall comparison uses CFD outward native heat.q integrals and minus native wall-to-fluid watts. It does not resolve all 28 native walls into independent CFD sections. Native heat.q, literal stored wall flux and serialized RC qFluid remain different where their mismatch is unresolved. |
| Exterior convection/radiation [W] | Native predicted terms retain source areas and boundary definitions. Matched CFD exterior loss stays NULL until independently qualified at the same boundary; fluid-wall transfer is internal and is not exterior removal. |
| Bare caps/sidewalls [W] | Seven CFD caps may be grouped only under the four existing sink definitions; four outputs are not seven predictions. Eleven sidewall paths are already folded into wall/convection/radiation reductions and must be counted once. |
| Wall temperatures [K] | Sixteen source groups, fourteen common outer-radius definitions; definitions alone are not actual per-case receiving acceptance. Mixed radii, fluid boundary, adjacent fluid-cell temperature and RC nodes are not interchangeable. Unsupported rows stay NULL. |
| Pressure [Pa] | Retain cut/frame/sign/reference and gravity/acceleration. Static p, p_rgh, total pressure, traction force, mechanical work and irreversible pressure loss are distinct. Native section pressure diagnostics are not additional qualified CFD pressure targets. |
| Conservation/cost | Original mass/heat gates and process/cost receipts retain their scope. Correlated reconstructed ledgers are not independent finite-element residual proofs; elapsed wall time differs from summed overlapping process time. |

[MainSAM family-specific eligibility and path bookkeeping guidance](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-17_OPS-TRANS-003_durable_agent_team/author_requests/2026-12-17_sam_cfd_validation_paper/SAM_OBSERVATION_ELIGIBILITY_GUIDANCE.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-17_OPS-TRANS-003_durable_agent_team/author_requests/2026-12-17_sam_cfd_validation_paper/SAM_OBSERVATION_ELIGIBILITY_GUIDANCE.md`

## Exact executed inputs and provenance per case

The links below identify original execution inputs and receipts. The machine matrix also records each report archive copy, SHA256, source config, geometry/layer/allocation files, receiving command and all three later terminal-winner export lanes. Portable masks reconstruct inputs; they are not separate executions. All listed provenance hashes were checked as text/bytes, with no raw-field reads or native calls.

### salt_1

[input.i](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/0338f423cd5b870cf0b627ec/actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/0338f423cd5b870cf0b627ec/actual/input.i`

SHA256 `3710aa540f3d0d5104aace0ef60203cad6f7231dacd9d858c96a9a0e0b8eff63`

[CASE_RECORD.md](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/0338f423cd5b870cf0b627ec/actual/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/0338f423cd5b870cf0b627ec/actual/CASE_RECORD.md`

SHA256 `b64324a1550f472bfac3272d9e6d0800d8de89704efeb6c7aa8de1f8ae73f4db`

[EXACT_NATIVE_COMMAND.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/0338f423cd5b870cf0b627ec/actual/EXACT_NATIVE_COMMAND.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/0338f423cd5b870cf0b627ec/actual/EXACT_NATIVE_COMMAND.json`

SHA256 `dc2ac0dc386c51f336ee9e7ff54c52ac2b6ccb8a94ab8c777ea2e0f59c2b00f1`

[CONFIG_RESOLVED.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/0338f423cd5b870cf0b627ec/actual/CONFIG_RESOLVED.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/0338f423cd5b870cf0b627ec/actual/CONFIG_RESOLVED.json`

SHA256 `739221db40b2978137e0cd492cd7aaead9a09288c1cc2b23577053b5bd9454ea`

[completion.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/0338f423cd5b870cf0b627ec/actual/completion.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/0338f423cd5b870cf0b627ec/actual/completion.json`

SHA256 `51c768dc501938d06dc0ecf814dbef83cabe6055a164b7c1eb72e398ec740f02`

[analysis_completion.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/0338f423cd5b870cf0b627ec/actual/analysis_completion.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/0338f423cd5b870cf0b627ec/actual/analysis_completion.json`

SHA256 `29df2ddbf20b8c1b64e939892d22fd5c422a07dc84ccc34688b4e72b872a99b2`

The exact original source boundary configuration is [SOURCE_CONFIG.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt_1/SOURCE_CONFIG.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt_1/SOURCE_CONFIG.json`

CFD observer setup and original source/field/mesh hash commitments: [CONFIG.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt_1__7884/CONFIG.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt_1__7884/CONFIG.json`

[TIME_COMPLETION.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt_1__7884/TIME_COMPLETION.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt_1__7884/TIME_COMPLETION.json`

### salt_2

[input.i](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/83d50f223d0efbe25c9447ed/actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/83d50f223d0efbe25c9447ed/actual/input.i`

SHA256 `9adfa8600cbe6b840153910c92f99492b2a4674e837a53225ff69e83678e45f9`

[CASE_RECORD.md](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/83d50f223d0efbe25c9447ed/actual/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/83d50f223d0efbe25c9447ed/actual/CASE_RECORD.md`

SHA256 `3e61435fabb9b29a25c7951a962ccc4b524f0e75b67b7c9a7a74de2328b37565`

[EXACT_NATIVE_COMMAND.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/83d50f223d0efbe25c9447ed/actual/EXACT_NATIVE_COMMAND.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/83d50f223d0efbe25c9447ed/actual/EXACT_NATIVE_COMMAND.json`

SHA256 `8ae7db0b822bb3be0b664b27ee7f68bc65f7100e8b4147aa859a61522d20911d`

[CONFIG_RESOLVED.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/83d50f223d0efbe25c9447ed/actual/CONFIG_RESOLVED.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/83d50f223d0efbe25c9447ed/actual/CONFIG_RESOLVED.json`

SHA256 `bc87cb6cc7b5da87adb3a9e9f8f866c50b4e801ecd9e31ad8cdb6926b4c92e3f`

[completion.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/83d50f223d0efbe25c9447ed/actual/completion.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/83d50f223d0efbe25c9447ed/actual/completion.json`

SHA256 `28541e9147489ad5d46e1e129cadbff6d43a00bc78e8750d89a62e2ac7e8ddc5`

[analysis_completion.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/83d50f223d0efbe25c9447ed/actual/analysis_completion.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/83d50f223d0efbe25c9447ed/actual/analysis_completion.json`

SHA256 `cc547719f392bee539588057a16090b395c8aab7df14a8f2f630985f531ddef9`

The exact original source boundary configuration is [SOURCE_CONFIG.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt_2/SOURCE_CONFIG.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt_2/SOURCE_CONFIG.json`

CFD observer setup and original source/field/mesh hash commitments: [CONFIG.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_salt2_exception_01/CONFIG.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_salt2_exception_01/CONFIG.json`

[TIME_COMPLETION.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_salt2_exception_01/TIME_COMPLETION.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_salt2_exception_01/TIME_COMPLETION.json`

### salt_3

[input.i](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/97ac6bcb6f233ee499bb88e1/actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/97ac6bcb6f233ee499bb88e1/actual/input.i`

SHA256 `7db9d3421f289da812a571d523c0906a59ecde5244235596546df0fa45acafee`

[CASE_RECORD.md](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/97ac6bcb6f233ee499bb88e1/actual/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/97ac6bcb6f233ee499bb88e1/actual/CASE_RECORD.md`

SHA256 `436817819fb24d8869261af89cf70ed42f88b7ea8d2d34a1abeb7090965f3b9b`

[EXACT_NATIVE_COMMAND.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/97ac6bcb6f233ee499bb88e1/actual/EXACT_NATIVE_COMMAND.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/97ac6bcb6f233ee499bb88e1/actual/EXACT_NATIVE_COMMAND.json`

SHA256 `f4c8a0f5fc2f6b521409e90a370d209cdf81b9cf08f193bb6c4f30dd3db7dffd`

[CONFIG_RESOLVED.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/97ac6bcb6f233ee499bb88e1/actual/CONFIG_RESOLVED.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/97ac6bcb6f233ee499bb88e1/actual/CONFIG_RESOLVED.json`

SHA256 `128155cd24957e3061aef56e7d79bbe2bea20b9110a4caacc74ee08d4523301f`

[completion.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/97ac6bcb6f233ee499bb88e1/actual/completion.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/97ac6bcb6f233ee499bb88e1/actual/completion.json`

SHA256 `ab6aa7fc17b0fbe22213786d0a2fd6a171f34db78b75a8bfbef2f41aba8be205`

[analysis_completion.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/97ac6bcb6f233ee499bb88e1/actual/analysis_completion.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/97ac6bcb6f233ee499bb88e1/actual/analysis_completion.json`

SHA256 `0d63f0ae356fcd141576891077335bac13f9567a09781166c90d450ef6fb753b`

The exact original source boundary configuration is [SOURCE_CONFIG.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt_3/SOURCE_CONFIG.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt_3/SOURCE_CONFIG.json`

CFD observer setup and original source/field/mesh hash commitments: [CONFIG.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt_3__7618/CONFIG.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt_3__7618/CONFIG.json`

[TIME_COMPLETION.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt_3__7618/TIME_COMPLETION.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt_3__7618/TIME_COMPLETION.json`

### salt_4

[input.i](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/ccb3a126b43f8e005ecfb3a5/actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/ccb3a126b43f8e005ecfb3a5/actual/input.i`

SHA256 `23bae6f1f6b9af60720f860fc00817401cc5ca12014d501bb70f1de6473b7ca6`

[CASE_RECORD.md](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/ccb3a126b43f8e005ecfb3a5/actual/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/ccb3a126b43f8e005ecfb3a5/actual/CASE_RECORD.md`

SHA256 `6e0b172588f3aaed263c0920d9c89e125112d41580a679433907269933bb9828`

[EXACT_NATIVE_COMMAND.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/ccb3a126b43f8e005ecfb3a5/actual/EXACT_NATIVE_COMMAND.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/ccb3a126b43f8e005ecfb3a5/actual/EXACT_NATIVE_COMMAND.json`

SHA256 `b1b67c19d866bc4d36836a329a31fb87ccd6c12cfb06a4b641c7a7012c74c16d`

[CONFIG_RESOLVED.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/ccb3a126b43f8e005ecfb3a5/actual/CONFIG_RESOLVED.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/ccb3a126b43f8e005ecfb3a5/actual/CONFIG_RESOLVED.json`

SHA256 `404b6fbfb5c9c882185cd5e40811f875cc7ec71c790463242ba4673a1ccc4f3e`

[completion.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/ccb3a126b43f8e005ecfb3a5/actual/completion.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/ccb3a126b43f8e005ecfb3a5/actual/completion.json`

SHA256 `2fe600941b2988c639c1d14b3034333daf801889cd12e267c170abf3e51c898a`

[analysis_completion.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/ccb3a126b43f8e005ecfb3a5/actual/analysis_completion.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/ccb3a126b43f8e005ecfb3a5/actual/analysis_completion.json`

SHA256 `58f08ac50cd49ea475dc4a95aad48ef423a21d89f966c3db1f5a947ac1586ba8`

The exact original source boundary configuration is [SOURCE_CONFIG.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt_4/SOURCE_CONFIG.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt_4/SOURCE_CONFIG.json`

CFD observer setup and original source/field/mesh hash commitments: [CONFIG.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt_4__10000/CONFIG.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt_4__10000/CONFIG.json`

[TIME_COMPLETION.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt_4__10000/TIME_COMPLETION.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt_4__10000/TIME_COMPLETION.json`

### salt2_lo5q

[input.i](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/f92e28a75606c7891d336c9a/actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/f92e28a75606c7891d336c9a/actual/input.i`

SHA256 `156232daedffe04856c05713b6d0bb6497b6bc32729c7c58e834cd832a63c614`

[CASE_RECORD.md](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/f92e28a75606c7891d336c9a/actual/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/f92e28a75606c7891d336c9a/actual/CASE_RECORD.md`

SHA256 `fd0ba95ea76af032754202d126887290161c84a72ff6930c4670bbb48782c5ca`

[EXACT_NATIVE_COMMAND.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/f92e28a75606c7891d336c9a/actual/EXACT_NATIVE_COMMAND.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/f92e28a75606c7891d336c9a/actual/EXACT_NATIVE_COMMAND.json`

SHA256 `77a240abdd9a03ed043653a1a26d8d2f43237ae06140e6f4b2609bc7a06099da`

[CONFIG_RESOLVED.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/f92e28a75606c7891d336c9a/actual/CONFIG_RESOLVED.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/f92e28a75606c7891d336c9a/actual/CONFIG_RESOLVED.json`

SHA256 `7a57e1be3f84fc35d7c924b46e5c70d280b8fcd547c5bd8c8087987c617396d5`

[completion.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/f92e28a75606c7891d336c9a/actual/completion.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/f92e28a75606c7891d336c9a/actual/completion.json`

SHA256 `81585cb72630e553b16c92f7fa60eb695029de0537eeea3a785f87aa4070a274`

[analysis_completion.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/f92e28a75606c7891d336c9a/actual/analysis_completion.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/f92e28a75606c7891d336c9a/actual/analysis_completion.json`

SHA256 `9c040b877bb5c2c7a034bb9aa7e66f99393646c58e684f52b7644937da247062`

The exact original source boundary configuration is [SOURCE_CONFIG.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt2_lo5q/SOURCE_CONFIG.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt2_lo5q/SOURCE_CONFIG.json`

CFD observer setup and original source/field/mesh hash commitments: [CONFIG.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt2_lo5q__10275/CONFIG.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt2_lo5q__10275/CONFIG.json`

[TIME_COMPLETION.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt2_lo5q__10275/TIME_COMPLETION.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt2_lo5q__10275/TIME_COMPLETION.json`

### salt2_hi5q

[input.i](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/36e55e0de3001ffae0e4abf0/actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/36e55e0de3001ffae0e4abf0/actual/input.i`

SHA256 `6a61f04989038c113d89b62e2c869e0aae0be9e13490dffed6dbe3cffeed49e7`

[CASE_RECORD.md](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/36e55e0de3001ffae0e4abf0/actual/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/36e55e0de3001ffae0e4abf0/actual/CASE_RECORD.md`

SHA256 `d00a2dbf9b928c8107c7b0b03c9d84f00804ca4ad86b8c0ce90af36754b6d13b`

[EXACT_NATIVE_COMMAND.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/36e55e0de3001ffae0e4abf0/actual/EXACT_NATIVE_COMMAND.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/36e55e0de3001ffae0e4abf0/actual/EXACT_NATIVE_COMMAND.json`

SHA256 `1b4a97c192f62b3f51b88878d9750ec1950896e2364c191a4ecd65515d9d2389`

[CONFIG_RESOLVED.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/36e55e0de3001ffae0e4abf0/actual/CONFIG_RESOLVED.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/36e55e0de3001ffae0e4abf0/actual/CONFIG_RESOLVED.json`

SHA256 `5d98609e942e774e48e81e7ee8b4b06e1d7828c21b187dc5cd248c5c8934fa9f`

[completion.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/36e55e0de3001ffae0e4abf0/actual/completion.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/36e55e0de3001ffae0e4abf0/actual/completion.json`

SHA256 `3492d4650e58cf4981899038dc5e3f0ad03119ef05752608d13f655a5c1d1e21`

[analysis_completion.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/36e55e0de3001ffae0e4abf0/actual/analysis_completion.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/36e55e0de3001ffae0e4abf0/actual/analysis_completion.json`

SHA256 `42e2ae2b223ae329363595f1fbcea8dbd6bdaa6064acd0aceea9fd98a0e631f2`

The exact original source boundary configuration is [SOURCE_CONFIG.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt2_hi5q/SOURCE_CONFIG.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt2_hi5q/SOURCE_CONFIG.json`

CFD observer setup and original source/field/mesh hash commitments: [CONFIG.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt2_hi5q__9780/CONFIG.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt2_hi5q__9780/CONFIG.json`

[TIME_COMPLETION.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt2_hi5q__9780/TIME_COMPLETION.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt2_hi5q__9780/TIME_COMPLETION.json`

### salt2_lo10q

[input.i](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/fef4f43e7748d133746b2ab0/actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/fef4f43e7748d133746b2ab0/actual/input.i`

SHA256 `e099aec8c9496f412f8192d79e6bf1cf8a87ed345c1d95288db4c17e73e1e752`

[CASE_RECORD.md](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/fef4f43e7748d133746b2ab0/actual/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/fef4f43e7748d133746b2ab0/actual/CASE_RECORD.md`

SHA256 `cf14b074fd002f2f5d0eea56b44c9f358c6ca03e178c142a9cd0d81f1e6b4bfd`

[EXACT_NATIVE_COMMAND.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/fef4f43e7748d133746b2ab0/actual/EXACT_NATIVE_COMMAND.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/fef4f43e7748d133746b2ab0/actual/EXACT_NATIVE_COMMAND.json`

SHA256 `d1a8198fee3da3032ac98a1071e56ebe8d09e61c5237a574e05f90de7dbf8313`

[CONFIG_RESOLVED.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/fef4f43e7748d133746b2ab0/actual/CONFIG_RESOLVED.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/fef4f43e7748d133746b2ab0/actual/CONFIG_RESOLVED.json`

SHA256 `98d5286d104b524a69f36f26a5b45b8619ec289fa7056938bf32aac00e9e6872`

[completion.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/fef4f43e7748d133746b2ab0/actual/completion.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/fef4f43e7748d133746b2ab0/actual/completion.json`

SHA256 `5efea98e17f78adc04bbe2a8e908b74a0aab3f9765a92e67ac12fd0f52579473`

[analysis_completion.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/fef4f43e7748d133746b2ab0/actual/analysis_completion.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/fef4f43e7748d133746b2ab0/actual/analysis_completion.json`

SHA256 `45854ce759b647fa67e398cabdd687944301c2a08b216120872d25ee026e87cb`

The exact original source boundary configuration is [SOURCE_CONFIG.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt2_lo10q/SOURCE_CONFIG.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt2_lo10q/SOURCE_CONFIG.json`

CFD observer setup and original source/field/mesh hash commitments: [CONFIG.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt2_lo10q__14805/CONFIG.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt2_lo10q__14805/CONFIG.json`

[TIME_COMPLETION.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt2_lo10q__14805/TIME_COMPLETION.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt2_lo10q__14805/TIME_COMPLETION.json`

### salt2_hi10q

[input.i](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/19a226d6845f3a7796209f44/actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/19a226d6845f3a7796209f44/actual/input.i`

SHA256 `3d9794eccc1704aaa23e28f86a742332bdbe618473ff6adcc4588a7b3223a87b`

[CASE_RECORD.md](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/19a226d6845f3a7796209f44/actual/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/19a226d6845f3a7796209f44/actual/CASE_RECORD.md`

SHA256 `29dc16b5845c92c80da16ee4e5dbeb40d5a2c7cf1706ccbd2c3ea3f355b794f7`

[EXACT_NATIVE_COMMAND.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/19a226d6845f3a7796209f44/actual/EXACT_NATIVE_COMMAND.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/19a226d6845f3a7796209f44/actual/EXACT_NATIVE_COMMAND.json`

SHA256 `db191e3ad5722a7204c9659932098e72357d492bba0854af80b235430d573764`

[CONFIG_RESOLVED.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/19a226d6845f3a7796209f44/actual/CONFIG_RESOLVED.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/19a226d6845f3a7796209f44/actual/CONFIG_RESOLVED.json`

SHA256 `9a2df090918b41017e1ec2c20c6589e73fccdbbc49a0397c13436106c6654913`

[completion.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/19a226d6845f3a7796209f44/actual/completion.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/19a226d6845f3a7796209f44/actual/completion.json`

SHA256 `73e863f69c392d43528a11c3f54a3b17ac65154dec3fdf6e3ce8b87399a8c64a`

[analysis_completion.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/19a226d6845f3a7796209f44/actual/analysis_completion.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/19a226d6845f3a7796209f44/actual/analysis_completion.json`

SHA256 `a8c13ee8962b57dc810ad479a20a32e1a008d7e79f2b1d92469d7718f0451267`

The exact original source boundary configuration is [SOURCE_CONFIG.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt2_hi10q/SOURCE_CONFIG.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt2_hi10q/SOURCE_CONFIG.json`

CFD observer setup and original source/field/mesh hash commitments: [CONFIG.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt2_hi10q__13765/CONFIG.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt2_hi10q__13765/CONFIG.json`

[TIME_COMPLETION.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt2_hi10q__13765/TIME_COMPLETION.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt2_hi10q__13765/TIME_COMPLETION.json`

### salt4_lo10q

[input.i](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/3305951d327f1513ef6581f2/actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/3305951d327f1513ef6581f2/actual/input.i`

SHA256 `c86b8ab224e57a37edcdf208e509db6750bd9e9aacc566a9f09cb8ae1a761041`

[CASE_RECORD.md](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/3305951d327f1513ef6581f2/actual/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/3305951d327f1513ef6581f2/actual/CASE_RECORD.md`

SHA256 `c00fcb11f7ebc823bbcb0e969ddd77ba973774e84746d903f8dfa877d309440b`

[EXACT_NATIVE_COMMAND.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/3305951d327f1513ef6581f2/actual/EXACT_NATIVE_COMMAND.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/3305951d327f1513ef6581f2/actual/EXACT_NATIVE_COMMAND.json`

SHA256 `cb8a76cae9e1a4f279732771eebfcdc39a9138cd63e38bb3bcbfba1cedaba495`

[CONFIG_RESOLVED.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/3305951d327f1513ef6581f2/actual/CONFIG_RESOLVED.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/3305951d327f1513ef6581f2/actual/CONFIG_RESOLVED.json`

SHA256 `439f576bde91fec36fbc757a9cb57e2b30d56505a1c9cfd89a8ca7bd2d79b725`

[completion.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/3305951d327f1513ef6581f2/actual/completion.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/3305951d327f1513ef6581f2/actual/completion.json`

SHA256 `df6fe3d299176c964b3ed3f36bb148c399d33d81cfdd9a905dc41fbf6c46c1bf`

[analysis_completion.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/3305951d327f1513ef6581f2/actual/analysis_completion.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/3305951d327f1513ef6581f2/actual/analysis_completion.json`

SHA256 `871642a1a726915dc533d0887c3617cb3e2224a83fd2885aad9dca71da86db17`

The exact original source boundary configuration is [SOURCE_CONFIG.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt4_lo10q/SOURCE_CONFIG.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt4_lo10q/SOURCE_CONFIG.json`

CFD observer setup and original source/field/mesh hash commitments: [CONFIG.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt4_lo10q__15390/CONFIG.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt4_lo10q__15390/CONFIG.json`

[TIME_COMPLETION.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt4_lo10q__15390/TIME_COMPLETION.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt4_lo10q__15390/TIME_COMPLETION.json`

### salt4_hi10q

[input.i](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/daac06df96c69b274537401a/actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/daac06df96c69b274537401a/actual/input.i`

SHA256 `be115a46c72ecfa2283c660d0399903224bcd09dbbb2d6def428390572fd6132`

[CASE_RECORD.md](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/daac06df96c69b274537401a/actual/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/daac06df96c69b274537401a/actual/CASE_RECORD.md`

SHA256 `f2cb7af92e1df0a11d85ad85b041f8ebcd22c41d05e0cbfee506ffcb3d10acad`

[EXACT_NATIVE_COMMAND.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/daac06df96c69b274537401a/actual/EXACT_NATIVE_COMMAND.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/daac06df96c69b274537401a/actual/EXACT_NATIVE_COMMAND.json`

SHA256 `1fa18a141a8f4de2a0e602d578c940747d0aae3ddb29a55aebcba39bbcc9ac14`

[CONFIG_RESOLVED.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/daac06df96c69b274537401a/actual/CONFIG_RESOLVED.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/daac06df96c69b274537401a/actual/CONFIG_RESOLVED.json`

SHA256 `0b346f0557a4b840352d70dbf6b057b7e5eeb9e7de52b05b91d298ceba3a41aa`

[completion.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/daac06df96c69b274537401a/actual/completion.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/daac06df96c69b274537401a/actual/completion.json`

SHA256 `46028a8f1b4b3f0d7499ae7609cf74f0864600f430161d84dda70d7979abb7d1`

[analysis_completion.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/daac06df96c69b274537401a/actual/analysis_completion.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/daac06df96c69b274537401a/actual/analysis_completion.json`

SHA256 `9735c38e39c258d76dda35cd55c1168060ea4126b13fd48cd979d3365ed84aff`

The exact original source boundary configuration is [SOURCE_CONFIG.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt4_hi10q/SOURCE_CONFIG.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt4_hi10q/SOURCE_CONFIG.json`

CFD observer setup and original source/field/mesh hash commitments: [CONFIG.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt4_hi10q__15650/CONFIG.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt4_hi10q__15650/CONFIG.json`

[TIME_COMPLETION.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt4_hi10q__15650/TIME_COMPLETION.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt4_hi10q__15650/TIME_COMPLETION.json`

## Gaps for coordinator receiving

Original CFD evolution command, requested/accepted timestep and full horizon are not established by readonly checkpoint observers. Recover exact evolution receipts and control dictionaries only if that fuller claim is required. Do not replace these NULLs with observer caps or checkpoint labels.

Exact terminal flow windows for the six retrospective rows and physical time support for the processed ±5% temperature reconstructions are absent from admitted rows. Preserve their historical operators; a heat checkpoint or nearby temperature window cannot fill that gap.

Complete same-observable CFD numerical uncertainty, physical phase/material applicability, local common-support pressure/loss qualification, complete wall/exterior observations and independent physical validation remain open. The existing sixteen-group heat comparison and original flow/temperature assessment can be reported with their stated limits while those dependencies remain unavailable.

Coordinator/MainSAM must specify which scientific model lane and which already qualified observations a later report metric uses. This candidate records provenance and gaps; it does not promote the legacy model or any search winner. Writer retains manuscript ownership.
