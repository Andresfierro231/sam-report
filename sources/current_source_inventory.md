# What must be separated before adding explicit branch states

This is an inventory of the retained Salt3 source model, not a new branch architecture or model implementation. Seven bare external stub patches feed four algebraic core-fluid sinks. The nearby layered side walls are already folded into four primary cylindrical wall components through equivalent conductivity tables, aggregated convection and radiation. Adding those walls again as explicit branches without changing the existing reductions would count the same physical paths twice.

The complete current model, assumptions, boundaries and actual inputs are in the [case record](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/final_ten_case_heat_comparison_01/CASE_AND_INPUTS.md).
`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/final_ten_case_heat_comparison_01/CASE_AND_INPUTS.md`

## Current seven-to-four mapping

| Declared external stub | Current core sink | Attached source core cell |
| --- | --- | ---: |
| junction_upper_left_upper_stub | pipe_05 | 16 |
| junction_upper_right_right_stub | pipe_15 | 41 |
| junction_upper_right_upper_stub | pipe_15 | 41 |
| junction_lower_right_lower_stub | pipe_19 | 55 |
| junction_lower_right_right_stub | pipe_19 | 55 |
| junction_lower_left_left_stub | pipe_29 | 80 |
| junction_lower_left_lower_stub | pipe_29 | 80 |

The four `*_endcap_qvol` fields are `ParsedAux` expressions of existing `temperature`, not independently solved branch-fluid, solid-cap or storage states. The expanded input uses the retained audited beta, 0.4214328637393796. The translation still contains old preparation-only branch-factor/series-resistance text; that text is not the current executed coefficient proof.

## Side-wall paths already present in the reduction

| Core component | Primary patch | Layered paths included in its declared parallel-wall reduction |
| --- | --- | --- |
| pipe_05 | junction_upper_left_upper_extension | junction_upper_left; junction_upper_left_upper_extension |
| pipe_15 | junction_upper_right_upper_extension | junction_upper_right; junction_upper_right_right_extension; junction_upper_right_upper_extension |
| pipe_19 | junction_lower_right_lower_extension | junction_lower_right; junction_lower_right_lower_extension; junction_lower_right_right_extension |
| pipe_29 | junction_lower_left | junction_lower_left; junction_lower_left_left_extension; junction_lower_left_lower_extension |

These are eleven distinct layered paths, separate from the seven bare stub caps. The metadata explicitly states that the primary wall replaces the original parallel patch stacks. The actual component overrides its two material conductivity functions with section-specific `PiecewiseLinear` equivalent-k tables. Their role is the declared common-temperature parallel radial-resistance reduction at source table nodes; they are not intrinsic identified material conductivity, off-path axial transport or a new branch heat capacity. This audit did not evaluate the tables or recompute a resistance.

The same components already carry aggregate exterior convection UA and radiation emissivity/area. Explicitly relocating any side-wall path would require rebuilding the remaining parent reduction and reallocating the associated convection, radiation and any source watts. If a separate end-boundary transfer replaces a direct cap sink, the old algebraic sink must not also remove that same heat. No subtraction formula, new coefficient or replacement table is selected here.

## What dimensions and coordinates are actually declared

The following lengths are the attached **core section** lengths used in SAM. They are not physical off-path branch lengths.

| Core component | Declared core length (m) | Declared core diameter (m) | Independent branch length/ID/OD |
| --- | ---: | ---: | --- |
| pipe_05 | 0.0256291638452 | 0.022098 | Not declared |
| pipe_15 | 0.0256299390414 | 0.022098 | Not declared |
| pipe_19 | 0.025641960665 | 0.022098 | Not declared |
| pipe_29 | 0.0256419606987 | 0.022098 | Not declared |

All four select `wall_stack_00`: declared inner radius 0.011049 m, hydraulic diameter 0.022098 m, radial thicknesses 0.006096001 m and 0.03556 m, material aliases `cfd_material_00`/`cfd_material_01`, and radial element counts 2/8. Each layered side-wall record separately retains its declared inner radius, thicknesses and exact conductivity-coefficient match to those source material aliases. No alloy or material applicability is identified from the coefficient values alone. No independently named branch outer diameter is provided. The bare-cap metadata radius 0 accompanies an empty solid-layer list; it must not be interpreted as a zero physical cap or fluid radius.

The geometry JSON records source-core endpoints in its declared CFD coordinate frame. The translation states the rigid permutation CFD `(x,y,z)` → SAM `(z,x,y)`, with transformed gravity. The JSON inventory retains both source endpoints and SAM positions/orientations. These are declared reduced-model coordinates, not a new mesh registration or a decoded three-dimensional branch. There are no independent branch centerline endpoints, branch-axis lengths, cap normals, or qualified one-to-one stub-to-sidewall connections in these six files. Names and patch areas are not used to infer them.

## States and transport switches

The expanded source contains 28 `PBPipe`, 4 `PBOneDFluidComponent` and 32 `PBSingleJunction` components. Parsing their declared single input/output links gives one closed 32-component fluid cycle, with no separately named off-path stub branch. Referenced fields include `pressure`, `velocity`, `temperature` and `T_solid`; this is not a complete native degree-of-freedom audit. The four cap heat fields are algebraic auxiliaries.

Every fluid component explicitly sets `fluid_conduction=false`. Selected wall parameters specify `hs_type=cylinder`, `dim_wall=1`, radial thicknesses and wall element counts. No separate explicit axial-wall-conduction switch was found. The native meaning of that wall selector is not requalified by this input-only audit; adding a separate branch requires an explicit supported axial/radial transport contract rather than assuming a default. The existing `Steady` executioner also does not define a transient branch-storage model.

## Required resolution before a new model is chosen

1. Identify the physical core/branch/stub/sidewall connections and orientations, including actual branch lengths and fluid/solid dimensions. Do not obtain them from cap area or labels.
2. Define a conservative core-to-branch energy exchange and end condition, with the represented mass flow, recirculation, advection, conduction or mixing stated explicitly. A new temperature unknown or extra mesh elements do not themselves create that transport path.
3. Qualify the supported native fluid/wall axial and radial transport settings. The current disabled fluid-conduction switch cannot silently serve as a new no-throughflow branch transport law.
4. Establish physical branch volumes, layer properties/applicability and any proposed storage basis. Equivalent conductivity does not supply omitted branch capacity or geometry.
5. Reassign each moved path once: parent equivalent-k, exterior convection/radiation/source allocations and direct cap sinks must be accounted for together.
6. Define observations that distinguish core mean, branch fluid, patch trace and solid-cap temperatures. The saved initial-coefficient compatibility check does not identify a fitted internal resistance or a new architecture.

Existing CFD boundary or owner values below 420 K do not authorize extending the retained SAM gate or its fluid table. A new branch fluid/property and phase-validity contract would be needed; old predictions and gates remain unchanged. No new h, Ta, beta, eta, resistance, physical cap temperature or source-model architecture is selected.

## Sources and bounds

[Full source-resolution inventory](MODEL_RESOLUTION_INVENTORY.json)
`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/coordination/2026/12/14/thermal_model_next_step_01/model_resolution_01/MODEL_RESOLUTION_INVENTORY.json`

[Retained expanded Salt3 input](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/model_exports/2026/12/11/legacy_frozen_ten_case_inputs_01/as_run/salt_3/input.i)
`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/model_exports/2026/12/11/legacy_frozen_ten_case_inputs_01/as_run/salt_3/input.i`

[Retained shared base](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/model_exports/2026/12/11/legacy_frozen_ten_case_inputs_01/sam_base.i)
`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/model_exports/2026/12/11/legacy_frozen_ten_case_inputs_01/sam_base.i`

Exactly six named frozen source/input files, each below 2 MiB, passed expected-hash and first/late identity checks. No property evaluation, table interpolation, native help/input check, C++ import, field/mesh read, new runtime or model change occurred. Preparation-status text and historical inputs remain preserved.
