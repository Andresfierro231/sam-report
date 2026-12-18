# Four-point SAM study: model, boundaries and input provenance

**Working documentation only. No axis-study numerical result or convergence conclusion is reported here.** The execution owner now reports terminal closure of the sixteen requested native calls. Independent compact receiving is now complete; this case record supplies model and input context without presenting scores. This record explains the model and distinguishes the issued requests from actual executed-input evidence, which must be completed from immutable terminal case receipts.

## Engineering question and model

The study asks how the retained reduced pipe model responds to a small signed change in either its branch-transport factor or its distributed-friction multiplier near the existing incumbent. It is a finite training-only response and constraint check. The earlier incumbent is a reference point, not a new center solve or a claimed optimum. No Gaussian-process fit, test assessment, retry, derivative or global-optimum claim is part of this release.

| Model/assumption item | Definition retained for this study |
|---|---|
| Physical status | Computational CFD-conditioned TAMU natural-circulation model; neither experimental validation nor independent CFD reproduction |
| Unknowns | Native SAM pressure [Pa], signed axial velocity [m/s], fluid temperature and cylindrical layered-wall temperatures [K] |
| Geometry/topology | Closed main circulation path, 32 fluid sections and 28 cylindrical coupled walls; no artificial pump, inlet reservoir or outlet |
| Ordinary pipe dimensions | 22.098 mm bore; 1.651 mm radial steel; 35.56 mm radial insulation |
| Other stacks | Quartz: 21 mm bore and 2.2 mm radial wall. Thick fittings and heater/quartz stacks retain the original dimension/layer tables, not the ordinary-pipe stack |
| Retained terms | Gravity, convective acceleration, distributed Darcy friction, reduced sensible transport, radial conduction, native fluid–wall exchange, solid heat generation, prescribed cooler sink, exterior convection/radiation and finite cap exchange |
| Omitted/unqualified terms | No axial fluid/solid conduction, independently resolved side-branch dynamics or 3D recirculation; no native full enthalpy/internal-energy or CFD pressure-work equivalence |
| Fluid properties | Density 2293.6−0.7497T [kg/m³] with T in K; Cp=1423.47 J/(kg K); original 102-knot viscosity/conductivity tables |
| Property limit | Original 420–695 K study/core-tabulation gate unchanged. It is a chosen computational range, not an independently established freezing/material-validity certificate. Numerical table padding is not a validity extension |
| Solid properties | Original temperature-dependent polynomials and geometry-equivalent conductivity factors; no new material fit |
| Coefficients varied | Only beta (branch transport) and eta (Darcy multiplier), one at a time, at the fixed points below |
| Fixed quantities | Original geometry, wall layers, meshes, properties, heater/cooler/ambient inputs, initialization, pressure datum, target rows/scales, objective and gates |
| Discretization | 112 axial linear finite elements; eight radial insulation elements and two in other material layers; original TRAP/FIRST declarations. No mesh-independence claim |
| Time meaning | Steady nonlinear solve: no physical timestep or simulated transient horizon. A steady output event is not one physical second; execution limits below are wall-clock limits |
| Numerical controls | Finite-difference Jacobian/full SMP preconditioning, preonly LU/SuperLU_DIST; nonlinear relative/absolute tolerances 1e−8, maximum 30 iterations; linear tolerance 1e−6, maximum 200 |
| Acceptance | Original process/MPI endpoints and owned cleanup, approved same-process IO identities, mass spread ≤1e−6, reduced global and section-solid heat residual ≤0.01 W, finite positive properties/pressure, fluid 420–695 K and Re<2300; a process exit is not scientific acceptance |
| Observations | Original native node/end postprocessors and source-coordinate observation definitions; original training targets and scaling are unchanged and are not runtime heat/temperature/flow boundary conditions |

[Retained model/comparison definitions and original case routes](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/final_ten_case_heat_comparison_01/CASE_AND_INPUTS.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/final_ten_case_heat_comparison_01/CASE_AND_INPUTS.md`

[Detailed baseline equations, dimensions and reduction limits](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md`

These references describe the inherited model. Historical prepared case records and legacy inputs are not substituted for the actual inputs of the new axis requests. The exact execution linkage remains pending in the provenance table below.

## What the two coefficients mean

Let Re be Reynolds number, fD the Darcy friction factor and eta the dimensionless distributed-friction multiplier. The retained laminar law is

$$f_D=\eta\,\frac{64}{\mathrm{Re}}.$$

Let beta be the dimensionless cap/branch transport factor, h the declared cap convection coefficient [W/(m² K)], A its area [m²], Tcore the attached core temperature [K] and Ta the ambient temperature [K]. The inherited reduced cap exchange uses

$$Q_{\mathrm{cap}}=\beta\sum(hA)(T_{\mathrm{core}}-T_a).$$

This is a temperature-dependent thermal sink rather than a prescribed cap duty. It represents unresolved branch transport; beta is not an identified physical material property. The cooler duty in the next table is separately prescribed, so this study cannot establish predictive secondary-side cooling. Original radiation remains nonlinear in surface and surroundings temperatures; none of these equations is reevaluated while writing this record.

## Four nominal boundary cases

The following values are copied from the existing nominal case descriptions, not inferred from axis outputs. Powers are source magnitudes in watts; negative cooler duty removes heat from the fluid. The test-region source remains 37 W in each case. The prescribed exterior convection coefficients, areas, radiation emissivity and detailed section allocation remain in the original per-case source configuration and actual prepared-input evidence.

| Training case | Main heater [W] | Test region [W] | Prescribed cooler [W] | Ambient [K] | Initial fluid T [K] |
|---|---:|---:|---:|---:|---:|
| salt_1 | 232.30000000000001 | 37 | −135.6031778465713 | 299.10999999999996 | 440 |
| salt_2 | 265.69999999999999 | 37 | −136.35073990558769 | 299.19 | 447 |
| salt_3 | 297.5 | 37 | −150.7696386734616 | 299.78999999999996 | 459 |
| salt_4 | 337.59999999999991 | 37 | −169.22681503750104 | 299.96999999999997 | 475 |

All four inherit the 0.02 m/s numerical initial velocity and one 101000 Pa pressure datum. Circulation and temperature respond to the coupled equations; neither the reference mass flow nor the CFD transport temperatures are imposed as boundary values. Per-section heater allocation and exact h, emissivity, area and layer values must be read from each source configuration/input, rather than inferred from these totals.

[salt_1: historical model and boundary description (not new execution proof)](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/0338f423cd5b870cf0b627ec/actual/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/0338f423cd5b870cf0b627ec/actual/CASE_RECORD.md`

[salt_2: historical model and boundary description (not new execution proof)](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/83d50f223d0efbe25c9447ed/actual/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/83d50f223d0efbe25c9447ed/actual/CASE_RECORD.md`

[salt_3: historical model and boundary description (not new execution proof)](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/97ac6bcb6f233ee499bb88e1/actual/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/97ac6bcb6f233ee499bb88e1/actual/CASE_RECORD.md`

[salt_4: historical model and boundary description (not new execution proof)](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/ccb3a126b43f8e005ecfb3a5/actual/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/ccb3a126b43f8e005ecfb3a5/actual/CASE_RECORD.md`

## Fixed coefficient points

Beta is bounded by [0,1] and eta by [1,4]. The design uses a signed offset of 0.01 of each parameter’s declared range. This method resolution was selected before these runs; it is not a physical uncertainty or a statistical confidence interval. The reference incumbent is beta=0.4214328637393796 and eta=1.7748101693393585.

| Group | beta | eta | Changed coordinate |
|---|---:|---:|---|
| beta_plus | 0.4314328637393796 | 1.7748101693393585 | beta |
| beta_minus | 0.4114328637393796 | 1.7748101693393585 | beta |
| eta_plus | 0.4214328637393796 | 1.8048101693393586 | eta |
| eta_minus | 0.4214328637393796 | 1.7448101693393585 | eta |

[Exact reviewed design, including binary64 coordinates and exclusions](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/analysis/2026/12/14/training_diagnosis_01/local_search_source_review_01/AXIS_STUDY_SOURCE_DESIGN.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/analysis/2026/12/14/training_diagnosis_01/local_search_source_review_01/AXIS_STUDY_SOURCE_DESIGN.json`

## Authorized execution and evidence limits

The issued release permits four groups × four training cases, at most sixteen native case calls and one current MPI calibration. It permits no center repeat, Gaussian-process fit, six-test assessment, automatic retry/refund, historical counter reset or parent cancellation. Original source, numerical identity, observation and scientific gates remain controlling.

| Execution item | Declared or recorded context |
|---|---|
| Root-issued authority | d58a263b…; exact source in the link below |
| Actual scientific allocation record | Job 3679243, node c318-016, owned step 39; distinct from the agents’ operational step 11 |
| Parallel admission | Recorded width three; up to 144 GiB per group plus 16 GiB global headroom. Admission does not promise every group will finish |
| Native phase cap | 600 s primary per original native phase; original cleanup policy retained |
| Group/wave admission | Private group controller 3900 s; at least 3900 s remaining before a new group is admitted |
| Outer step | At most 7200 s; two-hour study planning allowance does not describe total parent-allocation cost |
| Current MPI evidence | Existing completion 5a68d8b1… documents process/endpoint calibration only; it is not numerical/field acceptance |
| Current result/derivative status | Not assessed in this document; terminal typed case receipts and canonical independent receiving are linked below |

[Issued axis root authority](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/runtime_preparation_01/ROOT_AUTHORITY_REV02.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/runtime_preparation_01/ROOT_AUTHORITY_REV02.json`

[Actual allocation admission record](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/context/ALLOCATION.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/context/ALLOCATION.json`

[Current MPI completion evidence](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/context/MPI_CALIBRATION/completion.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/context/MPI_CALIBRATION/completion.json`

## Immutable requests and actual-input provenance

The owner’s terminal input index now supplies four immutable request/result pairs and sixteen actual case/input/completion entries. Input hashes below are copied from the original typed receipts through that exact index; documentation did not rehash inputs or replay a solver. These are the new axis paths, not substituted legacy inputs. Their presence establishes traceability, not scientific acceptance on its own.

[Terminal actual-input index](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/CASE_INPUT_INDEX.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/CASE_INPUT_INDEX.json`

[Owned terminal process record](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/TERMINAL_PROCESS.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/TERMINAL_PROCESS.json`

| Group | Case | Actual case definition | Executed standalone input | Original completion |
|---|---|---|---|---|
| beta_plus | salt_1 | [CASE_RECORD.md](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/2a5167f3071df1802a184f273890be51e5d7ae3ced43eafa5210f61494f1c121/native/native_session/source_92846f65411d0bf2/evaluations/09ca0f74e3184abd0ee3c5f3/actual/CASE_RECORD.md) | [input.i](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/2a5167f3071df1802a184f273890be51e5d7ae3ced43eafa5210f61494f1c121/native/native_session/source_92846f65411d0bf2/evaluations/09ca0f74e3184abd0ee3c5f3/actual/input.i) | [completion.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/2a5167f3071df1802a184f273890be51e5d7ae3ced43eafa5210f61494f1c121/native/native_session/source_92846f65411d0bf2/evaluations/09ca0f74e3184abd0ee3c5f3/actual/completion.json) |
| beta_plus | salt_2 | [CASE_RECORD.md](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/2a5167f3071df1802a184f273890be51e5d7ae3ced43eafa5210f61494f1c121/native/native_session/source_92846f65411d0bf2/evaluations/314639703371e410b7535005/actual/CASE_RECORD.md) | [input.i](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/2a5167f3071df1802a184f273890be51e5d7ae3ced43eafa5210f61494f1c121/native/native_session/source_92846f65411d0bf2/evaluations/314639703371e410b7535005/actual/input.i) | [completion.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/2a5167f3071df1802a184f273890be51e5d7ae3ced43eafa5210f61494f1c121/native/native_session/source_92846f65411d0bf2/evaluations/314639703371e410b7535005/actual/completion.json) |
| beta_plus | salt_3 | [CASE_RECORD.md](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/2a5167f3071df1802a184f273890be51e5d7ae3ced43eafa5210f61494f1c121/native/native_session/source_92846f65411d0bf2/evaluations/5283aaccd31fb26594799e23/actual/CASE_RECORD.md) | [input.i](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/2a5167f3071df1802a184f273890be51e5d7ae3ced43eafa5210f61494f1c121/native/native_session/source_92846f65411d0bf2/evaluations/5283aaccd31fb26594799e23/actual/input.i) | [completion.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/2a5167f3071df1802a184f273890be51e5d7ae3ced43eafa5210f61494f1c121/native/native_session/source_92846f65411d0bf2/evaluations/5283aaccd31fb26594799e23/actual/completion.json) |
| beta_plus | salt_4 | [CASE_RECORD.md](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/2a5167f3071df1802a184f273890be51e5d7ae3ced43eafa5210f61494f1c121/native/native_session/source_92846f65411d0bf2/evaluations/4a8b51135ca29337e699b0ac/actual/CASE_RECORD.md) | [input.i](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/2a5167f3071df1802a184f273890be51e5d7ae3ced43eafa5210f61494f1c121/native/native_session/source_92846f65411d0bf2/evaluations/4a8b51135ca29337e699b0ac/actual/input.i) | [completion.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/2a5167f3071df1802a184f273890be51e5d7ae3ced43eafa5210f61494f1c121/native/native_session/source_92846f65411d0bf2/evaluations/4a8b51135ca29337e699b0ac/actual/completion.json) |
| beta_minus | salt_1 | [CASE_RECORD.md](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/904aa436803de8f9c95480a3873de3bb505879215cd5096cdd37f403876a8cfa/native/native_session/source_92846f65411d0bf2/evaluations/fc44e6b74f362373604b6320/actual/CASE_RECORD.md) | [input.i](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/904aa436803de8f9c95480a3873de3bb505879215cd5096cdd37f403876a8cfa/native/native_session/source_92846f65411d0bf2/evaluations/fc44e6b74f362373604b6320/actual/input.i) | [completion.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/904aa436803de8f9c95480a3873de3bb505879215cd5096cdd37f403876a8cfa/native/native_session/source_92846f65411d0bf2/evaluations/fc44e6b74f362373604b6320/actual/completion.json) |
| beta_minus | salt_2 | [CASE_RECORD.md](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/904aa436803de8f9c95480a3873de3bb505879215cd5096cdd37f403876a8cfa/native/native_session/source_92846f65411d0bf2/evaluations/bed94363577db72e825bef61/actual/CASE_RECORD.md) | [input.i](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/904aa436803de8f9c95480a3873de3bb505879215cd5096cdd37f403876a8cfa/native/native_session/source_92846f65411d0bf2/evaluations/bed94363577db72e825bef61/actual/input.i) | [completion.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/904aa436803de8f9c95480a3873de3bb505879215cd5096cdd37f403876a8cfa/native/native_session/source_92846f65411d0bf2/evaluations/bed94363577db72e825bef61/actual/completion.json) |
| beta_minus | salt_3 | [CASE_RECORD.md](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/904aa436803de8f9c95480a3873de3bb505879215cd5096cdd37f403876a8cfa/native/native_session/source_92846f65411d0bf2/evaluations/f2fbad3f31bf38f4ee4545c2/actual/CASE_RECORD.md) | [input.i](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/904aa436803de8f9c95480a3873de3bb505879215cd5096cdd37f403876a8cfa/native/native_session/source_92846f65411d0bf2/evaluations/f2fbad3f31bf38f4ee4545c2/actual/input.i) | [completion.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/904aa436803de8f9c95480a3873de3bb505879215cd5096cdd37f403876a8cfa/native/native_session/source_92846f65411d0bf2/evaluations/f2fbad3f31bf38f4ee4545c2/actual/completion.json) |
| beta_minus | salt_4 | [CASE_RECORD.md](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/904aa436803de8f9c95480a3873de3bb505879215cd5096cdd37f403876a8cfa/native/native_session/source_92846f65411d0bf2/evaluations/507a477f8aa307785f796b1b/actual/CASE_RECORD.md) | [input.i](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/904aa436803de8f9c95480a3873de3bb505879215cd5096cdd37f403876a8cfa/native/native_session/source_92846f65411d0bf2/evaluations/507a477f8aa307785f796b1b/actual/input.i) | [completion.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/904aa436803de8f9c95480a3873de3bb505879215cd5096cdd37f403876a8cfa/native/native_session/source_92846f65411d0bf2/evaluations/507a477f8aa307785f796b1b/actual/completion.json) |
| eta_plus | salt_1 | [CASE_RECORD.md](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/26e70b47c32a9f0bc20035418de7aac57e7dde992716b5fec3b4494258ddbda9/native/native_session/source_92846f65411d0bf2/evaluations/8cad4e91352a54c5d58fdb6a/actual/CASE_RECORD.md) | [input.i](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/26e70b47c32a9f0bc20035418de7aac57e7dde992716b5fec3b4494258ddbda9/native/native_session/source_92846f65411d0bf2/evaluations/8cad4e91352a54c5d58fdb6a/actual/input.i) | [completion.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/26e70b47c32a9f0bc20035418de7aac57e7dde992716b5fec3b4494258ddbda9/native/native_session/source_92846f65411d0bf2/evaluations/8cad4e91352a54c5d58fdb6a/actual/completion.json) |
| eta_plus | salt_2 | [CASE_RECORD.md](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/26e70b47c32a9f0bc20035418de7aac57e7dde992716b5fec3b4494258ddbda9/native/native_session/source_92846f65411d0bf2/evaluations/5e0116a85702a5f0ee2549ec/actual/CASE_RECORD.md) | [input.i](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/26e70b47c32a9f0bc20035418de7aac57e7dde992716b5fec3b4494258ddbda9/native/native_session/source_92846f65411d0bf2/evaluations/5e0116a85702a5f0ee2549ec/actual/input.i) | [completion.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/26e70b47c32a9f0bc20035418de7aac57e7dde992716b5fec3b4494258ddbda9/native/native_session/source_92846f65411d0bf2/evaluations/5e0116a85702a5f0ee2549ec/actual/completion.json) |
| eta_plus | salt_3 | [CASE_RECORD.md](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/26e70b47c32a9f0bc20035418de7aac57e7dde992716b5fec3b4494258ddbda9/native/native_session/source_92846f65411d0bf2/evaluations/424d206b7eb7fe0c3802ac78/actual/CASE_RECORD.md) | [input.i](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/26e70b47c32a9f0bc20035418de7aac57e7dde992716b5fec3b4494258ddbda9/native/native_session/source_92846f65411d0bf2/evaluations/424d206b7eb7fe0c3802ac78/actual/input.i) | [completion.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/26e70b47c32a9f0bc20035418de7aac57e7dde992716b5fec3b4494258ddbda9/native/native_session/source_92846f65411d0bf2/evaluations/424d206b7eb7fe0c3802ac78/actual/completion.json) |
| eta_plus | salt_4 | [CASE_RECORD.md](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/26e70b47c32a9f0bc20035418de7aac57e7dde992716b5fec3b4494258ddbda9/native/native_session/source_92846f65411d0bf2/evaluations/efc32b99be052fcf0e06960b/actual/CASE_RECORD.md) | [input.i](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/26e70b47c32a9f0bc20035418de7aac57e7dde992716b5fec3b4494258ddbda9/native/native_session/source_92846f65411d0bf2/evaluations/efc32b99be052fcf0e06960b/actual/input.i) | [completion.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/26e70b47c32a9f0bc20035418de7aac57e7dde992716b5fec3b4494258ddbda9/native/native_session/source_92846f65411d0bf2/evaluations/efc32b99be052fcf0e06960b/actual/completion.json) |
| eta_minus | salt_1 | [CASE_RECORD.md](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/6bbe01e3a4b494effee5af178519cdecb4217cbb72f8bbff97e5d36e49de0455/native/native_session/source_92846f65411d0bf2/evaluations/9eb181ca3fef81fa771354af/actual/CASE_RECORD.md) | [input.i](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/6bbe01e3a4b494effee5af178519cdecb4217cbb72f8bbff97e5d36e49de0455/native/native_session/source_92846f65411d0bf2/evaluations/9eb181ca3fef81fa771354af/actual/input.i) | [completion.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/6bbe01e3a4b494effee5af178519cdecb4217cbb72f8bbff97e5d36e49de0455/native/native_session/source_92846f65411d0bf2/evaluations/9eb181ca3fef81fa771354af/actual/completion.json) |
| eta_minus | salt_2 | [CASE_RECORD.md](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/6bbe01e3a4b494effee5af178519cdecb4217cbb72f8bbff97e5d36e49de0455/native/native_session/source_92846f65411d0bf2/evaluations/38ab240dea2cbef8a8f84e76/actual/CASE_RECORD.md) | [input.i](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/6bbe01e3a4b494effee5af178519cdecb4217cbb72f8bbff97e5d36e49de0455/native/native_session/source_92846f65411d0bf2/evaluations/38ab240dea2cbef8a8f84e76/actual/input.i) | [completion.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/6bbe01e3a4b494effee5af178519cdecb4217cbb72f8bbff97e5d36e49de0455/native/native_session/source_92846f65411d0bf2/evaluations/38ab240dea2cbef8a8f84e76/actual/completion.json) |
| eta_minus | salt_3 | [CASE_RECORD.md](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/6bbe01e3a4b494effee5af178519cdecb4217cbb72f8bbff97e5d36e49de0455/native/native_session/source_92846f65411d0bf2/evaluations/526285d7b31533eeb73cf292/actual/CASE_RECORD.md) | [input.i](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/6bbe01e3a4b494effee5af178519cdecb4217cbb72f8bbff97e5d36e49de0455/native/native_session/source_92846f65411d0bf2/evaluations/526285d7b31533eeb73cf292/actual/input.i) | [completion.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/6bbe01e3a4b494effee5af178519cdecb4217cbb72f8bbff97e5d36e49de0455/native/native_session/source_92846f65411d0bf2/evaluations/526285d7b31533eeb73cf292/actual/completion.json) |
| eta_minus | salt_4 | [CASE_RECORD.md](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/6bbe01e3a4b494effee5af178519cdecb4217cbb72f8bbff97e5d36e49de0455/native/native_session/source_92846f65411d0bf2/evaluations/4cb94ff81bba3e2657a8affb/actual/CASE_RECORD.md) | [input.i](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/6bbe01e3a4b494effee5af178519cdecb4217cbb72f8bbff97e5d36e49de0455/native/native_session/source_92846f65411d0bf2/evaluations/4cb94ff81bba3e2657a8affb/actual/input.i) | [completion.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/6bbe01e3a4b494effee5af178519cdecb4217cbb72f8bbff97e5d36e49de0455/native/native_session/source_92846f65411d0bf2/evaluations/4cb94ff81bba3e2657a8affb/actual/completion.json) |

**beta_plus immutable request:** [REQUEST.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/2a5167f3071df1802a184f273890be51e5d7ae3ced43eafa5210f61494f1c121/REQUEST.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/2a5167f3071df1802a184f273890be51e5d7ae3ced43eafa5210f61494f1c121/REQUEST.json`

**beta_plus / salt_1 paths:**

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/2a5167f3071df1802a184f273890be51e5d7ae3ced43eafa5210f61494f1c121/native/native_session/source_92846f65411d0bf2/evaluations/09ca0f74e3184abd0ee3c5f3/actual/CASE_RECORD.md`

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/2a5167f3071df1802a184f273890be51e5d7ae3ced43eafa5210f61494f1c121/native/native_session/source_92846f65411d0bf2/evaluations/09ca0f74e3184abd0ee3c5f3/actual/input.i`

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/2a5167f3071df1802a184f273890be51e5d7ae3ced43eafa5210f61494f1c121/native/native_session/source_92846f65411d0bf2/evaluations/09ca0f74e3184abd0ee3c5f3/actual/completion.json`

Input SHA256 copied from typed receipt: `e46d440ab18f4e546e90fd6a8d823fd28fc2943bba5edccfc1a9e9fa6f8e8bbf`. Completion SHA256: `14ea34957493979422e7bb51c2a1e7e4fbab6a4237a818a4f22f5812ccf01a0d`.

**beta_plus / salt_2 paths:**

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/2a5167f3071df1802a184f273890be51e5d7ae3ced43eafa5210f61494f1c121/native/native_session/source_92846f65411d0bf2/evaluations/314639703371e410b7535005/actual/CASE_RECORD.md`

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/2a5167f3071df1802a184f273890be51e5d7ae3ced43eafa5210f61494f1c121/native/native_session/source_92846f65411d0bf2/evaluations/314639703371e410b7535005/actual/input.i`

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/2a5167f3071df1802a184f273890be51e5d7ae3ced43eafa5210f61494f1c121/native/native_session/source_92846f65411d0bf2/evaluations/314639703371e410b7535005/actual/completion.json`

Input SHA256 copied from typed receipt: `48c3f8573e4bce41d961c08d8faf5033199411fcab75d21234987dd3c3500253`. Completion SHA256: `a1aa854f574cfd2625db819fbdbbbef98c269284a5d0a3c40cc92c65d5f748e6`.

**beta_plus / salt_3 paths:**

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/2a5167f3071df1802a184f273890be51e5d7ae3ced43eafa5210f61494f1c121/native/native_session/source_92846f65411d0bf2/evaluations/5283aaccd31fb26594799e23/actual/CASE_RECORD.md`

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/2a5167f3071df1802a184f273890be51e5d7ae3ced43eafa5210f61494f1c121/native/native_session/source_92846f65411d0bf2/evaluations/5283aaccd31fb26594799e23/actual/input.i`

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/2a5167f3071df1802a184f273890be51e5d7ae3ced43eafa5210f61494f1c121/native/native_session/source_92846f65411d0bf2/evaluations/5283aaccd31fb26594799e23/actual/completion.json`

Input SHA256 copied from typed receipt: `06848cf569b08251ef3b07078837588000125bab09316597e7b6c0d84cd8a80d`. Completion SHA256: `836efb2c68a361b6059b96059b9bc073deaf137f8e2afc9b5a63493c5e43925b`.

**beta_plus / salt_4 paths:**

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/2a5167f3071df1802a184f273890be51e5d7ae3ced43eafa5210f61494f1c121/native/native_session/source_92846f65411d0bf2/evaluations/4a8b51135ca29337e699b0ac/actual/CASE_RECORD.md`

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/2a5167f3071df1802a184f273890be51e5d7ae3ced43eafa5210f61494f1c121/native/native_session/source_92846f65411d0bf2/evaluations/4a8b51135ca29337e699b0ac/actual/input.i`

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/2a5167f3071df1802a184f273890be51e5d7ae3ced43eafa5210f61494f1c121/native/native_session/source_92846f65411d0bf2/evaluations/4a8b51135ca29337e699b0ac/actual/completion.json`

Input SHA256 copied from typed receipt: `f357427ee42182b0fc7ee3887d3a2fd177f82d556a600339dd21b79adcd62a92`. Completion SHA256: `13dda6b4b2d3c6cd374a4e4567be95a0c4bdd3010ba318bb1965064be5fa4f58`.


**beta_minus immutable request:** [REQUEST.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/904aa436803de8f9c95480a3873de3bb505879215cd5096cdd37f403876a8cfa/REQUEST.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/904aa436803de8f9c95480a3873de3bb505879215cd5096cdd37f403876a8cfa/REQUEST.json`

**beta_minus / salt_1 paths:**

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/904aa436803de8f9c95480a3873de3bb505879215cd5096cdd37f403876a8cfa/native/native_session/source_92846f65411d0bf2/evaluations/fc44e6b74f362373604b6320/actual/CASE_RECORD.md`

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/904aa436803de8f9c95480a3873de3bb505879215cd5096cdd37f403876a8cfa/native/native_session/source_92846f65411d0bf2/evaluations/fc44e6b74f362373604b6320/actual/input.i`

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/904aa436803de8f9c95480a3873de3bb505879215cd5096cdd37f403876a8cfa/native/native_session/source_92846f65411d0bf2/evaluations/fc44e6b74f362373604b6320/actual/completion.json`

Input SHA256 copied from typed receipt: `46022cb12a136e2af1a83997db39b9da2d52e3f30e57407bb36e721db5a2fdb3`. Completion SHA256: `306676de4bd64b1f2cdbd414ecf321f5850aaef2042f97fdb3e60a6fde15432a`.

**beta_minus / salt_2 paths:**

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/904aa436803de8f9c95480a3873de3bb505879215cd5096cdd37f403876a8cfa/native/native_session/source_92846f65411d0bf2/evaluations/bed94363577db72e825bef61/actual/CASE_RECORD.md`

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/904aa436803de8f9c95480a3873de3bb505879215cd5096cdd37f403876a8cfa/native/native_session/source_92846f65411d0bf2/evaluations/bed94363577db72e825bef61/actual/input.i`

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/904aa436803de8f9c95480a3873de3bb505879215cd5096cdd37f403876a8cfa/native/native_session/source_92846f65411d0bf2/evaluations/bed94363577db72e825bef61/actual/completion.json`

Input SHA256 copied from typed receipt: `2229066a902a90e46fa7c64a15c0076c6584d4229a4e66c5113e22d9d7e9c7f6`. Completion SHA256: `6b54de22c9dfcbd770161154423724270f60a8624e6a7f4a83edb05078f6276e`.

**beta_minus / salt_3 paths:**

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/904aa436803de8f9c95480a3873de3bb505879215cd5096cdd37f403876a8cfa/native/native_session/source_92846f65411d0bf2/evaluations/f2fbad3f31bf38f4ee4545c2/actual/CASE_RECORD.md`

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/904aa436803de8f9c95480a3873de3bb505879215cd5096cdd37f403876a8cfa/native/native_session/source_92846f65411d0bf2/evaluations/f2fbad3f31bf38f4ee4545c2/actual/input.i`

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/904aa436803de8f9c95480a3873de3bb505879215cd5096cdd37f403876a8cfa/native/native_session/source_92846f65411d0bf2/evaluations/f2fbad3f31bf38f4ee4545c2/actual/completion.json`

Input SHA256 copied from typed receipt: `a6d53fbf9d22af80860c79b78aac5cf121ab873e5ba0aae972ef4575e8b4506a`. Completion SHA256: `79ba080cd87cdea9a39a05d553bba7801107f86733ec3224ad1792f36bba21ab`.

**beta_minus / salt_4 paths:**

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/904aa436803de8f9c95480a3873de3bb505879215cd5096cdd37f403876a8cfa/native/native_session/source_92846f65411d0bf2/evaluations/507a477f8aa307785f796b1b/actual/CASE_RECORD.md`

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/904aa436803de8f9c95480a3873de3bb505879215cd5096cdd37f403876a8cfa/native/native_session/source_92846f65411d0bf2/evaluations/507a477f8aa307785f796b1b/actual/input.i`

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/904aa436803de8f9c95480a3873de3bb505879215cd5096cdd37f403876a8cfa/native/native_session/source_92846f65411d0bf2/evaluations/507a477f8aa307785f796b1b/actual/completion.json`

Input SHA256 copied from typed receipt: `86823159f6ef38017a25a2873847f4b3bea1d7cb626175aa3dd0a0f134204b2a`. Completion SHA256: `232e24f425f9a0152c74307d8a07080a8114ca7c83a2212e3028fac4556e60cb`.


**eta_plus immutable request:** [REQUEST.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/26e70b47c32a9f0bc20035418de7aac57e7dde992716b5fec3b4494258ddbda9/REQUEST.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/26e70b47c32a9f0bc20035418de7aac57e7dde992716b5fec3b4494258ddbda9/REQUEST.json`

**eta_plus / salt_1 paths:**

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/26e70b47c32a9f0bc20035418de7aac57e7dde992716b5fec3b4494258ddbda9/native/native_session/source_92846f65411d0bf2/evaluations/8cad4e91352a54c5d58fdb6a/actual/CASE_RECORD.md`

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/26e70b47c32a9f0bc20035418de7aac57e7dde992716b5fec3b4494258ddbda9/native/native_session/source_92846f65411d0bf2/evaluations/8cad4e91352a54c5d58fdb6a/actual/input.i`

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/26e70b47c32a9f0bc20035418de7aac57e7dde992716b5fec3b4494258ddbda9/native/native_session/source_92846f65411d0bf2/evaluations/8cad4e91352a54c5d58fdb6a/actual/completion.json`

Input SHA256 copied from typed receipt: `68702b1fdfa6c2c86ad0eb751b85b66990211d350fcc45f87050542d77b470c1`. Completion SHA256: `37a22b48ea2b6c21a2e3c78774ccb94d93dd86f3ff8028d50d07e802750580e0`.

**eta_plus / salt_2 paths:**

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/26e70b47c32a9f0bc20035418de7aac57e7dde992716b5fec3b4494258ddbda9/native/native_session/source_92846f65411d0bf2/evaluations/5e0116a85702a5f0ee2549ec/actual/CASE_RECORD.md`

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/26e70b47c32a9f0bc20035418de7aac57e7dde992716b5fec3b4494258ddbda9/native/native_session/source_92846f65411d0bf2/evaluations/5e0116a85702a5f0ee2549ec/actual/input.i`

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/26e70b47c32a9f0bc20035418de7aac57e7dde992716b5fec3b4494258ddbda9/native/native_session/source_92846f65411d0bf2/evaluations/5e0116a85702a5f0ee2549ec/actual/completion.json`

Input SHA256 copied from typed receipt: `79202b822b7e3d8b4b9faff26c87fb9b77d13cc2b7916a12bbd0b8f94cb8580b`. Completion SHA256: `2f645c5b5cbe21bbc664f1a7aefbd31558231e0cd970f24c9cbb3235dacca68c`.

**eta_plus / salt_3 paths:**

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/26e70b47c32a9f0bc20035418de7aac57e7dde992716b5fec3b4494258ddbda9/native/native_session/source_92846f65411d0bf2/evaluations/424d206b7eb7fe0c3802ac78/actual/CASE_RECORD.md`

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/26e70b47c32a9f0bc20035418de7aac57e7dde992716b5fec3b4494258ddbda9/native/native_session/source_92846f65411d0bf2/evaluations/424d206b7eb7fe0c3802ac78/actual/input.i`

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/26e70b47c32a9f0bc20035418de7aac57e7dde992716b5fec3b4494258ddbda9/native/native_session/source_92846f65411d0bf2/evaluations/424d206b7eb7fe0c3802ac78/actual/completion.json`

Input SHA256 copied from typed receipt: `d177d7fed66b2a4c368730fffc6d8d83e2b2b0018e153a0e937aaba041016f14`. Completion SHA256: `da26e65191d42d899b1c7777dc3c97316860fc84e52e9aa8d7253c59ab2af367`.

**eta_plus / salt_4 paths:**

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/26e70b47c32a9f0bc20035418de7aac57e7dde992716b5fec3b4494258ddbda9/native/native_session/source_92846f65411d0bf2/evaluations/efc32b99be052fcf0e06960b/actual/CASE_RECORD.md`

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/26e70b47c32a9f0bc20035418de7aac57e7dde992716b5fec3b4494258ddbda9/native/native_session/source_92846f65411d0bf2/evaluations/efc32b99be052fcf0e06960b/actual/input.i`

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/26e70b47c32a9f0bc20035418de7aac57e7dde992716b5fec3b4494258ddbda9/native/native_session/source_92846f65411d0bf2/evaluations/efc32b99be052fcf0e06960b/actual/completion.json`

Input SHA256 copied from typed receipt: `a1ef4526a000c591199ed80f71eb41fe0807f7344bff178f56887aa506b4a419`. Completion SHA256: `bc2171b79e3d75718f3555580f41782543d8f71b85c4a04846262ebe3d7865d4`.


**eta_minus immutable request:** [REQUEST.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/6bbe01e3a4b494effee5af178519cdecb4217cbb72f8bbff97e5d36e49de0455/REQUEST.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/6bbe01e3a4b494effee5af178519cdecb4217cbb72f8bbff97e5d36e49de0455/REQUEST.json`

**eta_minus / salt_1 paths:**

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/6bbe01e3a4b494effee5af178519cdecb4217cbb72f8bbff97e5d36e49de0455/native/native_session/source_92846f65411d0bf2/evaluations/9eb181ca3fef81fa771354af/actual/CASE_RECORD.md`

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/6bbe01e3a4b494effee5af178519cdecb4217cbb72f8bbff97e5d36e49de0455/native/native_session/source_92846f65411d0bf2/evaluations/9eb181ca3fef81fa771354af/actual/input.i`

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/6bbe01e3a4b494effee5af178519cdecb4217cbb72f8bbff97e5d36e49de0455/native/native_session/source_92846f65411d0bf2/evaluations/9eb181ca3fef81fa771354af/actual/completion.json`

Input SHA256 copied from typed receipt: `8be446816d00c46682f5793977c450277bfe598e87503725cbf82375621880d2`. Completion SHA256: `bff03155f000002c6ccc04f34fbc25faae63c7bae9cbc4f77de0d28d7432d427`.

**eta_minus / salt_2 paths:**

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/6bbe01e3a4b494effee5af178519cdecb4217cbb72f8bbff97e5d36e49de0455/native/native_session/source_92846f65411d0bf2/evaluations/38ab240dea2cbef8a8f84e76/actual/CASE_RECORD.md`

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/6bbe01e3a4b494effee5af178519cdecb4217cbb72f8bbff97e5d36e49de0455/native/native_session/source_92846f65411d0bf2/evaluations/38ab240dea2cbef8a8f84e76/actual/input.i`

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/6bbe01e3a4b494effee5af178519cdecb4217cbb72f8bbff97e5d36e49de0455/native/native_session/source_92846f65411d0bf2/evaluations/38ab240dea2cbef8a8f84e76/actual/completion.json`

Input SHA256 copied from typed receipt: `dfd544c4a6705c0cf7784b6caf0e77c0ff1868c96c2cb8c44dc780b547af10d6`. Completion SHA256: `992874ea308dc0d68500abad02249be5e54cce1ea502b9d28027389401e43a12`.

**eta_minus / salt_3 paths:**

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/6bbe01e3a4b494effee5af178519cdecb4217cbb72f8bbff97e5d36e49de0455/native/native_session/source_92846f65411d0bf2/evaluations/526285d7b31533eeb73cf292/actual/CASE_RECORD.md`

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/6bbe01e3a4b494effee5af178519cdecb4217cbb72f8bbff97e5d36e49de0455/native/native_session/source_92846f65411d0bf2/evaluations/526285d7b31533eeb73cf292/actual/input.i`

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/6bbe01e3a4b494effee5af178519cdecb4217cbb72f8bbff97e5d36e49de0455/native/native_session/source_92846f65411d0bf2/evaluations/526285d7b31533eeb73cf292/actual/completion.json`

Input SHA256 copied from typed receipt: `c48c7eb79e599b78680d1af8f818602fac49f923844b34e5e52c6f916aad251e`. Completion SHA256: `1828d581e790dedf427f1f6fde61b8f848c87dcd92e15f33b638be65c4868ec9`.

**eta_minus / salt_4 paths:**

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/6bbe01e3a4b494effee5af178519cdecb4217cbb72f8bbff97e5d36e49de0455/native/native_session/source_92846f65411d0bf2/evaluations/4cb94ff81bba3e2657a8affb/actual/CASE_RECORD.md`

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/6bbe01e3a4b494effee5af178519cdecb4217cbb72f8bbff97e5d36e49de0455/native/native_session/source_92846f65411d0bf2/evaluations/4cb94ff81bba3e2657a8affb/actual/input.i`

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/6bbe01e3a4b494effee5af178519cdecb4217cbb72f8bbff97e5d36e49de0455/native/native_session/source_92846f65411d0bf2/evaluations/4cb94ff81bba3e2657a8affb/actual/completion.json`

Input SHA256 copied from typed receipt: `cdc1b7f7ed60d43761573b35ec6fe41eda2682274e880a4c755d90104c0f1ee6`. Completion SHA256: `a5e5a9cb7dec070926f312b33c5e4eac182ccce49802ba5af913df2e4c0bccf2`.

These original case records contain the full model, source allocation, boundary, mesh and numerical descriptions. Their historical “prepared” wording is not treated as proof of execution; the separate terminal/typed receipt linkage supplies that provenance. Native process closure, field/conservation gates and independent numerical acceptance remain distinct. No numerical response, derivative, ranking improvement or global optimum is asserted by this case record.

The source index below records the documentation hashes. No raw field, solver log, property evaluation, process probe or scheduler query was used for this update. Prior unfinished-input wording is preserved in the companion snapshot. Failed/unstarted cases, if any are established by independent receiving, must retain their original status rather than being filled with values.

[Canonical closed-axis receiving and its explicit case-gate limits](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/review/2026/12/14/matched_axis_caller_01/actual_01/RECEIPT.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/review/2026/12/14/matched_axis_caller_01/actual_01/RECEIPT.json`

