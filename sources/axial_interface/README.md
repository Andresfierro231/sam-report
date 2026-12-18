# Axial heat paths: selected inputs, documented controls and remaining build evidence

The engineering question is whether adding axial samples to the retained pipe-wall model also adds a heat-transfer path. Read the [actual model, boundaries and input record](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/final_ten_case_heat_comparison_01/CASE_AND_INPUTS.md) before interpreting its states or comparisons.

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/final_ten_case_heat_comparison_01/CASE_AND_INPUTS.md`

This check reads source inputs and package metadata. It executes no model, changes no parameter and evaluates no fluid property. The earlier completed reduction inventory remains the source for the seven caps, four sinks and eleven allocated side-wall paths. This note addresses its narrower unresolved native-interface question.

## Selected configuration

The retained input explicitly disables fluid conduction on all 32 fluid components. The four affected wall stacks select cylindrical geometry and `dim_wall=1`, with two and eight radial elements in their layers. Their axial sample count does not by itself establish an axial solid-conduction connection. Fluid advection and wall exchange remain distinct paths; no claim is made that the model has no axial energy transport.

## What the original documentation establishes

The April 2025 [SAM User’s Guide, Sections 4.4.1–4.4.3](https://publications.anl.gov/anlpubs/2025/05/196122.pdf) identifies `fluid_conduction` as the fluid axial-conduction control. It distinguishes one-dimensional and two-dimensional heat structures. For the former, the axial count specifies intervals between structures; for the latter it specifies axial elements. It defines `dim_wall` consistently with the heat-structure dimension. The guide is newer than the installed package, so these descriptions establish documented interface intent rather than the exact compiled assembly.

## What the installed package contributes

The recorded executed SAM path resolves into the January 29, 2025 lite package. Its package metadata records an in-prefix executable hash that exactly equals the historical execution identity. Three inspected packaged examples also match their metadata hashes. This joins the package to the recorded executable identity without rerunning or rehashing the current binary. It does not identify every historical library or recover its source revision.

| Evidence | What it establishes | Remaining limit |
|---|---|---|
| Retained input and complete reduction inventory | Selected switches and component topology | Not an assembled kernel listing |
| Installed cylindrical conduction example | A packaged two-dimensional cylindrical structure input with an axial ambient variation | Example was not run in this task |
| Installed one-dimensional structure example | A packaged one-dimensional structure interface | Its plate geometry is not this pipe model |
| Installed zero-inflow example | A zero-inflow transient input | It does not declare fluid conduction and cannot demonstrate axial conduction |
| Package file manifest | Only two MOOSE headers; no SAM component C++ implementation in this package | This is not proof no source exists elsewhere |

The exact matching `PBPipe`/`HeatStructure` component-to-kernel source remains unavailable in the inspected package. Defaults, cross-component wall connections and assembled axial terms cannot be certified from example names or a successful old solve. The retained source remains unchanged.

## Supported next decision

First use this distinction in the model report. If compiled behavior must be qualified without private C++ source, prepare one separate, finite synthetic cylindrical-structure diagnostic with known dimensions, constant solid properties, a prescribed axial ambient variation and explicit heat accounting. Compare dimension settings only after defining an independent expected result and reviewing the exact caller. That would qualify a component behavior; it would not supply missing branch dimensions, identify branch mixing, validate CFD or authorize a full-model rerun. No diagnostic execution is selected here.

[Exact source hashes, identity checks and package join](SOURCE_CHECK.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/coordination/2026/12/14/thermal_model_next_step_01/2026-12-17/native_axial_transport_source_01/SOURCE_CHECK.json`
