# Four fixed SAM parameter directions: response, acceptance and next decision

## Engineering question and actual cases

This study asks whether four small, fixed changes around the retained coefficient pair improve the original four-case training comparison without violating the unchanged study gates. It evaluates the existing supplied-cooler-duty pipe model. It does not fit a new surrogate, assess the six tests, demonstrate physical validation or search the full parameter space.

[Complete axis model, boundary and actual-input record](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/case_record_01/CASE_AND_INPUTS.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/case_record_01/CASE_AND_INPUTS.md`

[Sixteen actual case/input/completion entries with copied input hashes](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/CASE_INPUT_INDEX.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/CASE_INPUT_INDEX.json`

[Reviewed point-selection design](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/analysis/2026/12/14/training_diagnosis_01/local_search_source_review_01/AXIS_STUDY_SOURCE_DESIGN.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/analysis/2026/12/14/training_diagnosis_01/local_search_source_review_01/AXIS_STUDY_SOURCE_DESIGN.json`

| Model and assumption | Retained definition |
|---|---|
| Engineering status | CFD-conditioned reduced natural-circulation calculation, not an experimental prediction |
| Model/unknowns | Native SAM steady 1D mass, momentum and sensible transport with pressure, axial velocity, fluid and layered cylindrical-wall temperatures |
| Geometry | 32 fluid sections and 28 walls; ordinary bore 22.098 mm, radial steel 1.651 mm and radial insulation 35.56 mm; original quartz/fitting/heater stacks remain distinct |
| Physics/closures | Gravity, acceleration, Darcy friction, native film exchange, radial conduction, wall heating, convection/radiation, prescribed cooling and four reduced cap sinks; no axial conduction or resolved dead-leg fluid dynamics |
| Fluid laws | rho=2293.6−0.7497T kg/m³, Cp=1423.47 J/(kg K), original viscosity/conductivity tables. Temperature in K |
| Applicability gate | Original fluid range 420–695 K. This is the chosen study/core-tabulation bound, not an independently established freezing or material-validity limit |
| Fixed quantities | Original boundaries, geometry, materials, mesh, source powers, target rows/scales, objective, observation operators and numerical/physical gates |
| Parameters | Only dimensionless cap transport beta and Darcy multiplier eta change, one coordinate per group |
| Discretization | Original 112 axial linear elements, eight radial insulation elements/two in other layers, original integration/basis |
| Numerical controls | Finite-difference Jacobian/full SMP/preonly LU SuperLU_DIST; nonlinear absolute/relative 1e−8, maximum 30; linear tolerance 1e−6, maximum 200 |
| Acceptance | Native process/endpoints/cleanup and original six scientific gates: mass, global reduced heat, solid heat, laminar range, fluid-temperature range and positive pressure |
| Time | Steady solution, no physical timestep or transient horizon. Native primary cap 600 s, group admission/private controller 3900 s, outer owned step 7200 s |
| Interpretation limit | Supplied cooler duty is an input, not predicted secondary-side cooling. Reduced heat balance does not establish full native h/e, CFD irreversible-loss or physical equivalence |

### Boundary conditions held fixed

Positive heater powers are supplied source magnitudes. Negative cooler powers remove fluid heat; they are not tuned to the new response or imposed as an outlet temperature. Source allocation, ambient convection/radiation and each special wall stack remain in the linked actual cases. The pressure datum is 101000 Pa, and the numerical initial velocity is 0.02 m/s for all four cases. Closed-loop circulation is solved rather than prescribed.

Boundary values below are rounded for readability; full executed precision remains in the archived inputs.

| Case | Main heater [W] | Test region [W] | Supplied cooler [W] | Ambient [K] | Initial T [K] |
|---|---:|---:|---:|---:|---:|
| salt_1 | 232.3 | 37 | −135.6031778465713 | 299.11 | 440 |
| salt_2 | 265.7 | 37 | −136.35073990558769 | 299.19 | 447 |
| salt_3 | 297.5 | 37 | −150.7696386734616 | 299.79 | 459 |
| salt_4 | 337.6 | 37 | −169.22681503750104 | 299.97 | 475 |

### Coefficient laws and selected points

Let Re be Reynolds number and fD the Darcy friction factor. Eta multiplies the retained laminar wall law,

$$f_D=\eta\,\frac{64}{\mathrm{Re}}.$$

For core section s, let Us be the declared sum of attached cap-patch hA [W/K], T̄s its solved mean fluid temperature [K], Ta the supplied ambient [K], and positive Qs heat leaving the fluid. Beta enters only the four reduced cap sinks:

$$U_s=\sum_{p\in s}h_pA_p,\qquad Q_s=\beta U_s(\overline T_s-T_a).$$

Beta does not scale steel or insulation conductivity. Seven physical stub boundaries are reduced to four core-temperature sinks; separate branch/cap temperatures are not solved. These coefficients are conditional reduction parameters, not independently identified material or universal friction properties. The source equations and seven-to-four mapping are documented separately.

[Implemented cap law, boundary mapping and unresolved local-temperature support](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/final_ten_case_heat_comparison_01/DIRECT_CAP_INTERPRETATION.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/final_ten_case_heat_comparison_01/DIRECT_CAP_INTERPRETATION.md`

The reference pair is beta=0.4214328637393796 and eta=1.7748101693393585. Bounds are [0,1] and [1,4]; a signed 0.01 normalized offset means beta changes by 0.01 or eta by 0.03. This is a declared method resolution, not an uncertainty interval. No new center point was run.

| Group | beta | eta | Cases |
|---|---:|---:|---|
| beta_plus | 0.4314328637393796 | 1.7748101693393585 | salt_1–salt_4 |
| beta_minus | 0.4114328637393796 | 1.7748101693393585 | salt_1–salt_4 |
| eta_plus | 0.4214328637393796 | 1.8048101693393586 | salt_1–salt_4 |
| eta_minus | 0.4214328637393796 | 1.7448101693393585 | salt_1–salt_4 |

The linked case record and immutable input index identify all sixteen executed decks, their commands and completion evidence. Direct input links with visible absolute paths are collected in the appendix so the response and decision remain readable.

## Accepted compact outcomes

The independent receiving record accepts custody and closure of four groups, sixteen new native calls and one current MPI calibration in owned step 3679243.39. All sixteen native process and final-endpoint checks passed. Fourteen cases passed the original six scientific gates. The other two are Salt1 property-domain rejections after accepted native process/cleanup; they are not solver-divergence outcomes.

[Canonical closed-axis receiving record](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/review/2026/12/14/matched_axis_caller_01/actual_01/RECEIPT.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/review/2026/12/14/matched_axis_caller_01/actual_01/RECEIPT.json`

The table copies the original training objective J without calling the scorer. Lower J is better under the retained target rows and scales; it is not a physical validation metric. A rejected group has no objective: NULL is not a penalty, zero or a missing solver result to be retried automatically.

| Group | Salt1 | Salt2 | Salt3 | Salt4 | Original four-case objective J |
|---|---|---|---|---|---:|
| beta_plus | Property-domain rejected | Accepted | Accepted | Accepted | NULL |
| beta_minus | Accepted | Accepted | Accepted | Accepted | 0.17915539233807293 |
| eta_plus | Property-domain rejected | Accepted | Accepted | Accepted | NULL |
| eta_minus | Accepted | Accepted | Accepted | Accepted | 0.1580546295479058 |

The unchanged incumbent’s saved objective is 0.15709433893417954. Both admissible minus directions have larger objectives, so these two sampled moves do not improve the incumbent. The two plus directions are inadmissible under the retained all-four-case rule. They do not supply a comparable objective or evidence about the objective beyond that gate.

[Original retained incumbent record; not a new center evaluation](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/fit_all_nominal/candidate_012.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/fit_all_nominal/candidate_012.json`

The first failing section witness for beta_plus/Salt1 is pipe_19, with a recorded finite minimum of 419.87491894249695 K. For eta_plus/Salt1 it is pipe_21, with a recorded finite minimum of 419.94776493924945 K. Each witness describes only the first failing section, not a global temperature minimum or a complete field. The failures enforce the original 420 K lower study bound. They do not establish freezing, an invalid material state or a need to change the gate.

These four observations show directional outcomes at one selected resolution. They do not establish a local or global optimum. The positive and negative directions are not both admissible, no center repeat establishes response resolution, and no new repeatability evidence is supplied. No central or one-sided derivative, parameter uncertainty, identifiability claim or automatic parameter promotion follows.

## Wall time and convergence evidence

The saved invocation elapsed time is 708.232 seconds (11.804 minutes), with 704.393 seconds in the study controller. Native phases lasted 315.247–331.965 seconds per case; each phase includes startup, initialization, native work and exit. Parallel overlap matters: 5198.144 cumulative native process-seconds is not the elapsed study duration. The records do not isolate assembly, Jacobian, factorization or solve time and do not explain a separate historical 88-minute run.

Each case’s saved literal monitor summary reports five nonlinear iterations with CONVERGED_FNORM_ABS and five one-iteration linear reports with CONVERGED_ITS. This is copied diagnostic evidence, not raw-log replay or an independent residual certificate. PREONLY/LU CONVERGED_ITS does not certify the linear residual tolerance; structured history remains unavailable and the typed final nonlinear reason remains NULL. No saved divergence sequence is reported.

[Exact saved convergence and cost summary, all case references and limitations](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/convergence_summary_01/README.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/convergence_summary_01/README.md`

## SAM continue/fallback decision

**Retain the existing supplied-duty SAM model and original coefficient pair for the present conditional comparison. Hold further parameter trials and changes to the temperature gate.** The two accepted moves are worse under the unchanged training objective; the other two hit a retained admissibility constraint. This finite study supports neither a new coefficient nor abandonment of SAM. It also supplies no independent cooler prediction or physical-validation claim.

The useful next source question concerns the thermal reduction rather than another numerical adjustment. Before replacing the core-temperature approximation with a branch/cap state, qualify the executed CFD external stub boundary operator, its temperatures, conductivity/diffusivity, units and sign, and whether native heat.q evaluates the same relation on the same faces. Define each physical connection and an independently checkable local-temperature observable. Patch names, areas and integrated watts cannot substitute for those missing definitions.

[Existing thermal-model next-step requirement and stop rule](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/coordination/2026/12/14/thermal_model_next_step_01/README.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/coordination/2026/12/14/thermal_model_next_step_01/README.md`

That is a proposed source gate, not an implemented thermal correction or authorization for field extraction, model alteration or new solves. Stop if the exact operator or required local temperature/connection evidence is absent. Do not invent cap temperatures, infer a new resistance from the desired match, rescale area, tune against the six tests or replace prescribed cooling. The root owns any separate source-availability selection.

## Separate pressure reporting milestone

The completed pressure tables cover all 220 master-model slots, retaining 215 source-exact reconstruction/reuse summaries and five NULL cases. They aggregate already received terms by exact source cell and parent section; global K, contraction and expansion stay unallocated. That reporting acceptance is separate from this axis study and is not a common native/CFD irreversible-loss comparison. Neither the pressure equations nor their properties are reevaluated here.

[Full received pressure tables and case/input index](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/master_form_equation_comparison_01/2026-12-14/full_pressure_coverage_01/revision_02/README.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/master_form_equation_comparison_01/2026-12-14/full_pressure_coverage_01/revision_02/README.md`

[Independent reporting-only pressure publication acceptance](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/review/2026/12/14/master_pressure_full_form_adapter_01/full_coverage_aggregation_source_01/actual_revision_02/RECEIPT.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/review/2026/12/14/master_pressure_full_form_adapter_01/full_coverage_aggregation_source_01/actual_revision_02/RECEIPT.json`

The first publication attempt and its partial files remain preserved and unaccepted. The versioned publication above has its own accepted completion receipt. This interpretation reads accepted compact metadata and existing documentation only: no raw field, pressure sidecar, solver log, parser, property law, backend or scorer was replayed. It changes no campaign counter, budget, model, numerical tolerance or acceptance gate.

## Appendix: all sixteen executed inputs

These are the archived inputs actually run, rather than later templates. Their exact hashes and completion links are retained in the input index given before the results.

[beta_plus / salt_1: actual executed input](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/2a5167f3071df1802a184f273890be51e5d7ae3ced43eafa5210f61494f1c121/native/native_session/source_92846f65411d0bf2/evaluations/09ca0f74e3184abd0ee3c5f3/actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/2a5167f3071df1802a184f273890be51e5d7ae3ced43eafa5210f61494f1c121/native/native_session/source_92846f65411d0bf2/evaluations/09ca0f74e3184abd0ee3c5f3/actual/input.i`

[beta_plus / salt_2: actual executed input](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/2a5167f3071df1802a184f273890be51e5d7ae3ced43eafa5210f61494f1c121/native/native_session/source_92846f65411d0bf2/evaluations/314639703371e410b7535005/actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/2a5167f3071df1802a184f273890be51e5d7ae3ced43eafa5210f61494f1c121/native/native_session/source_92846f65411d0bf2/evaluations/314639703371e410b7535005/actual/input.i`

[beta_plus / salt_3: actual executed input](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/2a5167f3071df1802a184f273890be51e5d7ae3ced43eafa5210f61494f1c121/native/native_session/source_92846f65411d0bf2/evaluations/5283aaccd31fb26594799e23/actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/2a5167f3071df1802a184f273890be51e5d7ae3ced43eafa5210f61494f1c121/native/native_session/source_92846f65411d0bf2/evaluations/5283aaccd31fb26594799e23/actual/input.i`

[beta_plus / salt_4: actual executed input](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/2a5167f3071df1802a184f273890be51e5d7ae3ced43eafa5210f61494f1c121/native/native_session/source_92846f65411d0bf2/evaluations/4a8b51135ca29337e699b0ac/actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/2a5167f3071df1802a184f273890be51e5d7ae3ced43eafa5210f61494f1c121/native/native_session/source_92846f65411d0bf2/evaluations/4a8b51135ca29337e699b0ac/actual/input.i`

[beta_minus / salt_1: actual executed input](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/904aa436803de8f9c95480a3873de3bb505879215cd5096cdd37f403876a8cfa/native/native_session/source_92846f65411d0bf2/evaluations/fc44e6b74f362373604b6320/actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/904aa436803de8f9c95480a3873de3bb505879215cd5096cdd37f403876a8cfa/native/native_session/source_92846f65411d0bf2/evaluations/fc44e6b74f362373604b6320/actual/input.i`

[beta_minus / salt_2: actual executed input](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/904aa436803de8f9c95480a3873de3bb505879215cd5096cdd37f403876a8cfa/native/native_session/source_92846f65411d0bf2/evaluations/bed94363577db72e825bef61/actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/904aa436803de8f9c95480a3873de3bb505879215cd5096cdd37f403876a8cfa/native/native_session/source_92846f65411d0bf2/evaluations/bed94363577db72e825bef61/actual/input.i`

[beta_minus / salt_3: actual executed input](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/904aa436803de8f9c95480a3873de3bb505879215cd5096cdd37f403876a8cfa/native/native_session/source_92846f65411d0bf2/evaluations/f2fbad3f31bf38f4ee4545c2/actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/904aa436803de8f9c95480a3873de3bb505879215cd5096cdd37f403876a8cfa/native/native_session/source_92846f65411d0bf2/evaluations/f2fbad3f31bf38f4ee4545c2/actual/input.i`

[beta_minus / salt_4: actual executed input](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/904aa436803de8f9c95480a3873de3bb505879215cd5096cdd37f403876a8cfa/native/native_session/source_92846f65411d0bf2/evaluations/507a477f8aa307785f796b1b/actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/904aa436803de8f9c95480a3873de3bb505879215cd5096cdd37f403876a8cfa/native/native_session/source_92846f65411d0bf2/evaluations/507a477f8aa307785f796b1b/actual/input.i`

[eta_plus / salt_1: actual executed input](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/26e70b47c32a9f0bc20035418de7aac57e7dde992716b5fec3b4494258ddbda9/native/native_session/source_92846f65411d0bf2/evaluations/8cad4e91352a54c5d58fdb6a/actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/26e70b47c32a9f0bc20035418de7aac57e7dde992716b5fec3b4494258ddbda9/native/native_session/source_92846f65411d0bf2/evaluations/8cad4e91352a54c5d58fdb6a/actual/input.i`

[eta_plus / salt_2: actual executed input](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/26e70b47c32a9f0bc20035418de7aac57e7dde992716b5fec3b4494258ddbda9/native/native_session/source_92846f65411d0bf2/evaluations/5e0116a85702a5f0ee2549ec/actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/26e70b47c32a9f0bc20035418de7aac57e7dde992716b5fec3b4494258ddbda9/native/native_session/source_92846f65411d0bf2/evaluations/5e0116a85702a5f0ee2549ec/actual/input.i`

[eta_plus / salt_3: actual executed input](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/26e70b47c32a9f0bc20035418de7aac57e7dde992716b5fec3b4494258ddbda9/native/native_session/source_92846f65411d0bf2/evaluations/424d206b7eb7fe0c3802ac78/actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/26e70b47c32a9f0bc20035418de7aac57e7dde992716b5fec3b4494258ddbda9/native/native_session/source_92846f65411d0bf2/evaluations/424d206b7eb7fe0c3802ac78/actual/input.i`

[eta_plus / salt_4: actual executed input](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/26e70b47c32a9f0bc20035418de7aac57e7dde992716b5fec3b4494258ddbda9/native/native_session/source_92846f65411d0bf2/evaluations/efc32b99be052fcf0e06960b/actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/26e70b47c32a9f0bc20035418de7aac57e7dde992716b5fec3b4494258ddbda9/native/native_session/source_92846f65411d0bf2/evaluations/efc32b99be052fcf0e06960b/actual/input.i`

[eta_minus / salt_1: actual executed input](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/6bbe01e3a4b494effee5af178519cdecb4217cbb72f8bbff97e5d36e49de0455/native/native_session/source_92846f65411d0bf2/evaluations/9eb181ca3fef81fa771354af/actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/6bbe01e3a4b494effee5af178519cdecb4217cbb72f8bbff97e5d36e49de0455/native/native_session/source_92846f65411d0bf2/evaluations/9eb181ca3fef81fa771354af/actual/input.i`

[eta_minus / salt_2: actual executed input](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/6bbe01e3a4b494effee5af178519cdecb4217cbb72f8bbff97e5d36e49de0455/native/native_session/source_92846f65411d0bf2/evaluations/38ab240dea2cbef8a8f84e76/actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/6bbe01e3a4b494effee5af178519cdecb4217cbb72f8bbff97e5d36e49de0455/native/native_session/source_92846f65411d0bf2/evaluations/38ab240dea2cbef8a8f84e76/actual/input.i`

[eta_minus / salt_3: actual executed input](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/6bbe01e3a4b494effee5af178519cdecb4217cbb72f8bbff97e5d36e49de0455/native/native_session/source_92846f65411d0bf2/evaluations/526285d7b31533eeb73cf292/actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/6bbe01e3a4b494effee5af178519cdecb4217cbb72f8bbff97e5d36e49de0455/native/native_session/source_92846f65411d0bf2/evaluations/526285d7b31533eeb73cf292/actual/input.i`

[eta_minus / salt_4: actual executed input](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/6bbe01e3a4b494effee5af178519cdecb4217cbb72f8bbff97e5d36e49de0455/native/native_session/source_92846f65411d0bf2/evaluations/4cb94ff81bba3e2657a8affb/actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/execution_axis_local_01/actual_01/requests/6bbe01e3a4b494effee5af178519cdecb4217cbb72f8bbff97e5d36e49de0455/native/native_session/source_92846f65411d0bf2/evaluations/4cb94ff81bba3e2657a8affb/actual/input.i`

