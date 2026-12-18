# What the direct-cap heat paths represent

The next calibration decision should distinguish a reduced branch-loss approximation from an error in the material wall law. The source audit shows that the trained factor β controls four lumped cap sinks only. It does not also scale the layered-wall conductivity or solve separate side-branch temperatures. The systematic cap-rate difference in the ten-case table therefore does not, by itself, identify a corrected resistance or justify another parameter fit.

The complete model, boundary conditions and executed inputs precede this interpretation:

[All ten model/case/input records](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/final_ten_case_heat_comparison_01/CASE_AND_INPUTS.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/final_ten_case_heat_comparison_01/CASE_AND_INPUTS.md`

[Accepted ten-case numerical comparison and limits](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/final_ten_case_heat_comparison_01/REPORT.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/final_ten_case_heat_comparison_01/REPORT.md`

## Implemented SAM cap equation

For core section $s$, let $A_s$ be its fluid cross-sectional area [m²], $L_s$ its length [m], $T_s(x)$ the solved bulk-fluid temperature [K], and $T_a$ the prescribed ambient temperature [K]. Its attached bare CFD stub patches are indexed by $p$. Their declared convection coefficients $h_p$ [W m⁻² K⁻¹] and source areas $A_p$ [m²] define an external conductance $U_s$ [W K⁻¹]. The fitted dimensionless factor is $0\leq\beta\leq1$.

$$
U_s=\sum_{p\in s}h_p A_p,\qquad
\overline{T}_s=\frac{1}{L_s}\int_0^{L_s}T_s(x)\,dx.
$$

The executed input distributes a temperature-dependent volumetric sink $q_{v,s}$ [W m⁻³] over the attached core section. The independently received cap observation uses the same linear temperature law and the original native nodal integration rule:

$$
q_{v,s}(x)=-\frac{\beta U_s}{A_sL_s}\,[T_s(x)-T_a],\qquad
Q_{S,s}=\frac{\beta U_s}{L_s}\int_0^{L_s}[T_s(x)-T_a]\,dx
=\beta U_s(\overline T_s-T_a).
$$

Positive $Q_{S,s}$ leaves the fluid. The coefficient of the volumetric expression has units W m⁻³ K⁻¹; multiplying by section volume recovers β$U_s$. The source audit checked this identity against the four literal expressions in the archived executed Salt3 deck. This is an input-law check, not a new SAM evaluation. The sink can reverse sign when the fluid is colder than ambient; it is not a prescribed constant heat-loss rate.

For $0<\beta\leq1$, the same law can be written as an external resistance plus a nonnegative effective branch resistance, in K W⁻¹:

$$
R_{\mathrm{ext},s}=\frac1{U_s},\qquad
R_{\mathrm{branch},s}=\frac{1/\beta-1}{U_s},\qquad
Q_{S,s}=\frac{\overline T_s-T_a}{R_{\mathrm{ext},s}+R_{\mathrm{branch},s}}.
$$

At β=1 the additional branch resistance vanishes; β→0 gives an insulated limit for this reduced path. This resistance is an interpretation of the implemented attenuation. It is not identified steel or insulation resistance, nor proof of the actual three-dimensional dead-leg transport law.

## Seven CFD stub surfaces become four reduced sinks

The declared source gives seven bare external-temperature stub boundaries: no layer stack, no explicit radiation and no positive source power on those patches. Four core sections collect them as follows. The example numerical inputs below are Salt3; the globally shared generator uses the same grouping in the other cases while retaining their own ambient and hA inputs.

| Core section | Source cell | Attached CFD stub patches |
|---|---:|---|
| pipe_05 | 16 | junction_upper_left_upper_stub |
| pipe_15 | 41 | junction_upper_right_right_stub, junction_upper_right_upper_stub |
| pipe_19 | 55 | junction_lower_right_lower_stub, junction_lower_right_right_stub |
| pipe_29 | 80 | junction_lower_left_left_stub, junction_lower_left_lower_stub |

| Core section | Declared patch area (m²) | Received mesh area (m²) | Declared U (W/K) | Actual βU (W/K) | Implied additional Rbranch (K/W) |
|---|---:|---:|---:|---:|---:|
| pipe_05 | 0.000386841 | 0.000386840965604 | 0.026812610 | 0.011299715 | 51.201924 |
| pipe_15 | 0.000892103 | 0.000892102634226 | 0.078176218 | 0.032946027 | 17.561059 |
| pipe_19 | 0.000892103 | 0.000892102634226 | 0.065821498 | 0.027739342 | 20.857277 |
| pipe_29 | 0.000892103 | 0.000892102634524 | 0.074336556 | 0.031327868 | 18.468130 |

These are declared inputs, received geometry scalars and algebraic values from the frozen β, not new estimates from CFD heat rates. Source areas are rounded relative to the received mesh areas. No area normalization or geometry correction was applied. The correspondence is between named groups, not an assertion that a core-cylinder sink resolves each physical cap surface.

The CFD observer defines the compared rate as a sum of native outward heat flux over non-coupled wall faces. For face $f$, $q_f^{\mathrm{native}}$ has units W m⁻² and $|S_f|$ is its area [m²]:

$$
Q_{C,s}=\sum_{p\in s}\sum_{f\in p}q_f^{\mathrm{native}}|S_f|.
$$

The actual observer calls `heat.q()`, forms `Qflux=q*magSf`, then sums `Qflux` by named wall patch and owner zone. It does not project the scalar rate onto a guessed main-loop tangent. The consumed geometry and traction summaries retain patch ownership, face counts and scalar areas; they do not contain cap-plane normal summaries or cap-face temperatures. Patch names or stress components cannot fill that gap. The native re-evaluation also remains distinct from a proof that the original external-temperature condition satisfies a particular Robin flux relation at those same faces.

## β has one active use, despite inherited metadata labels

In the exported shared base, `branch_transport_factor` occurs in its default declaration and exactly four cap-source expressions. The coefficient include supplies the actual frozen β=0.4214328637393796. The generator updates `endcap_convection_UA_W_K`, `endcap_branch_transport_factor` and each corresponding volumetric coefficient. It does not change the frozen equivalent conductivity tables for the layered wall/extension paths when β changes. Those tables describe the separate geometry/parallel-wall reduction.

Some per-section translation fields retain the earlier baseline label `branch_transport_factor≈0.65` and an associated `extra_branch_series_resistance_K_W`. They are inherited explanatory metadata, not the current executed cap coefficients. The actual `effective_transport_parameters`, updated endcap fields and executed expressions agree with the frozen coefficient. The old labels must not be read as a second active β or as current resistance values. This audit preserves those frozen files and records the distinction rather than rewriting history.

The other fitted coefficient η multiplies the distributed Darcy law $f_D=\eta\,64/Re$. β changes thermal loss and therefore can affect temperature, density and circulation; η changes hydraulic resistance and therefore can affect residence time and temperatures. Their effects on solved responses can trade off even though β is not applied twice. Parameter identifiability requires response sensitivities and observation qualification; a low objective or one common optimum does not demonstrate it.

## Supported next decision

The known model-form difference is the collapse of seven three-dimensional bare stub boundaries and unresolved branch-fluid transport into four core-bulk-temperature sinks. What is not known is how much of the observed cap discrepancy comes from that collapse, the use of core rather than local branch/cap temperature, boundary-implementation differences, the CFD instantaneous state or coupled changes in the SAM solution. No cause can be assigned solely from the signed heat differences.

Before admitting cap heat as a calibration target, the precise source/method question is: **for each external stub, which temperature, conductivity/diffusivity and sign does the executed boundary implementation use, and does the re-evaluated native heat flux represent that same boundary relation on the same faces?** A verified relation and an explicit core-to-branch observation/transport assumption are needed before β can be interpreted or altered using these rates. This task does not lift the existing false wall-fidelity, reference, physical-validation or calibration-admission flags.

A separate conditional next calibration proposal would use already admitted PRIMARY-case responses to check local sensitivity of circulation and temperature to β and η, including collinearity and gate margins, before spending more native calls. It would use no test responses, no cap target and no gate relaxation. That proposal is not implemented or selected by this addendum. Introducing a separate dead-leg thermal state or changing cap conductance would be a new model-form decision with its own conservation and assessment requirements.

## Exact evidence and reproducibility

[Structured equation/source audit with first/late references](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/final_ten_case_heat_comparison_01/DIRECT_CAP_SOURCE_AUDIT.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/final_ten_case_heat_comparison_01/DIRECT_CAP_SOURCE_AUDIT.json`

[Reusable standard-library source audit](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/final_ten_case_heat_comparison_01/audit_direct_cap_source.py)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/final_ten_case_heat_comparison_01/audit_direct_cap_source.py`

[Shared base showing four active β expressions](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/model_exports/2026/12/11/legacy_frozen_ten_case_inputs_01/sam_base.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/model_exports/2026/12/11/legacy_frozen_ten_case_inputs_01/sam_base.i`

[Frozen coefficient include](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/model_exports/2026/12/11/legacy_frozen_ten_case_inputs_01/model_coefficients.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/model_exports/2026/12/11/legacy_frozen_ten_case_inputs_01/model_coefficients.i`

[Actual executed Salt3 deck](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/model_exports/2026/12/11/legacy_frozen_ten_case_inputs_01/as_run/salt_3/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/model_exports/2026/12/11/legacy_frozen_ten_case_inputs_01/as_run/salt_3/input.i`

[Actual Salt3 model translation](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/model_exports/2026/12/11/legacy_frozen_ten_case_inputs_01/as_run/salt_3/MODEL_TRANSLATION.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/model_exports/2026/12/11/legacy_frozen_ten_case_inputs_01/as_run/salt_3/MODEL_TRANSLATION.json`

[Actual dimensions, layer and boundary inputs](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/model_exports/2026/12/11/legacy_frozen_ten_case_inputs_01/as_run/salt_3/DIMENSIONS_AND_RESISTANCE.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/model_exports/2026/12/11/legacy_frozen_ten_case_inputs_01/as_run/salt_3/DIMENSIONS_AND_RESISTANCE.json`

[Declared case geometry/patch inputs](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/model_exports/2026/12/11/legacy_frozen_ten_case_inputs_01/as_run/salt_3/SOURCE_GEOMETRY.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/model_exports/2026/12/11/legacy_frozen_ten_case_inputs_01/as_run/salt_3/SOURCE_GEOMETRY.json`

[Exact generator for cap coefficients](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/models/prepare_include_inputs.py)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/models/prepare_include_inputs.py`

[Original received-balance checker](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/receiver/check_native_balances.py)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/receiver/check_native_balances.py`

[Source-defined sixteen-group/four-cap mapping](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/models/cfd_postprocess_source/nominal_wall_path_mapping_01/ten_case_heat_mapping_02/MAPPING.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/models/cfd_postprocess_source/nominal_wall_path_mapping_01/ten_case_heat_mapping_02/MAPPING.json`

[Received Salt3 wall ownership/area summary](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt_3__7618/WALL_GEOMETRY_RECEIVED.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt_3__7618/WALL_GEOMETRY_RECEIVED.json`

[Received patch heat/area summary](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt_3__7618/WALL_ZONE_TRACTION.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt_3__7618/WALL_ZONE_TRACTION.json`

[Source of native q and Qflux](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/releases/cfd_primary_extensions_01/X1Dict_sensible)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/releases/cfd_primary_extensions_01/X1Dict_sensible`

[Exact patch/owner-zone summation](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/releases/cfd_current_node_primary_03_typed_combined/model_helpers/wall_zone_traction_snippet.C)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/releases/cfd_current_node_primary_03_typed_combined/model_helpers/wall_zone_traction_snippet.C`

The audit used source text and already received compact metadata only. It did not read raw 0/T, current fields, logs or scientific arrays, evaluate a property/model, fit parameters or launch a solver. A first source-reader attempt rejected the suffixless named dictionary; that attempt and its narrow named-source allowance are preserved in AUDIT_PREPARATION_FAILURE.json. No scientific value or source law changed.
