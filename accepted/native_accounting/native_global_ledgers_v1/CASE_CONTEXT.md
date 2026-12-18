# Actual cases before global ledger values

These computational reduced-model cases retain the source tables below. Their historical preparation wording is preserved in the original source. The accepted completion and MainSAM receiving establish actual execution; no preparation header is promoted to execution evidence. No field or source integral is recalculated here.

[Complete source model/input record](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/CASE_AND_INPUTS.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/CASE_AND_INPUTS.md`

## salt_1

Source receiving locator: `/cases/0`. Original case use: `training`. Training is calibrated and tests were previously exposed; no blind-validation claim.

| Model/assumption/input | Actual prepared definition |
|---|---|
| Split | training; previously exposed retrospective assessment, not blind validation |
| Model and unknowns | Native SAM pressure [Pa], axial velocity [m/s], fluid and cylindrical layered-wall temperature [K] |
| Equations/closures | Native 1D mass/momentum/sensible transport; temperature-dependent properties; fD=eta*64/Re; radial wall conduction, native bulk-film exchange, exterior convection and nonlinear T^4 radiation |
| Retained/omitted terms | Gravity/acceleration/friction and declared thermal sources; no axial solid/fluid conduction, unresolved separate side-branch dynamics or full CFD enthalpy/pressure-work equivalence claim |
| Geometry/topology | Exact common geometry and source wall layer/area checks against preserved solve_12; 32 sections, 28 cylindrical walls, closed main path, no artificial reservoir/outlet/pump |
| Ordinary dimensions | Bore22.098mm; radial steel1.651mm; radial insulation35.56mm. Quartz bore21mm/radial2.2mm; fitting and heater stacks in DIMENSIONS_AND_RESISTANCE.json |
| Properties/units | Exact shared source EOS; rho=2293.6-0.7497T kg/m^3, Cp1423.47J/(kg K), source102-knot mu/k; fluid420–695K. Solid polynomials with geometry-equivalent k factors, not raw unscaled material k |
| Boundary/source ownership | The source configuration below supplies case heater/test powers, signed cooler duty, ambient and wall h; no target mass flow/temperature/wallHeatFlux read by the preparer |
| Initial/boundary state | Initial T440 K, velocity0.02m/s; pressure datum101000Pa, closed circulation solved |
| Heating magnitude/location | Main232.30000000000001W in original heater annuli; test37W in quartz source. Per-section allocation in MODEL_TRANSLATION.json |
| Cooler | Signed source-135.6031778465713W prescribed in original cooler sections; not a predicted duty or outlet-T pin |
| Ambient | 299.10999999999996K; original case convection hA and radiation emissivity/area retained |
| Estimated parameters | beta=0.4214328637393796 in[0,1], eta=1.7748101693393585 in[1,4], global across cases. No statistical confidence interval or physical property identification implied |
| Mesh/basis | 112 axial linear FE elements,8 radial insulation elements/2 in other layers; TRAP FIRST. No full mesh independence claim |
| Time | Steady solve; no physical timestep/horizon. Event1 not1second. Wall-clock time is recorded by execution, not yet available |
| Nonlinear/linear controls | FD Jacobian/fullSMP/preonly LU SuperLU_DIST; nlrel/nlabs1e-8, max30; ltol1e-6,max200. No tolerance relaxation |
| Numerical gates | Relative mass spread<=1e-6; whole reduced heat and section solid \|residual\|<=.01W; finite positive properties/pressure; fluid420–695K/Re<2300. Native process and scientific gates separate |
| Observations/reference | Native node/end postprocessors and source-coordinate bracketing; comparison targets and accepted CFD windows belong to separate reference/scoring evidence, never runtime source inputs |
| Limits | Known-duty conditional response; equivalent wall k, common-stack geometry, lumped extensions/caps and finite bulk-film model; no independent CFD/physical/full-energy validation |

[Actual CASE_RECORD](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/0338f423cd5b870cf0b627ec/actual/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/0338f423cd5b870cf0b627ec/actual/CASE_RECORD.md`

[Executed deck](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/0338f423cd5b870cf0b627ec/actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/0338f423cd5b870cf0b627ec/actual/input.i`

Deck SHA256: `3710aa540f3d0d5104aace0ef60203cad6f7231dacd9d858c96a9a0e0b8eff63`.

[Accepted completion](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/0338f423cd5b870cf0b627ec/actual/completion.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/0338f423cd5b870cf0b627ec/actual/completion.json`

Completion SHA256: `51c768dc501938d06dc0ecf814dbef83cabe6055a164b7c1eb72e398ec740f02`.

The following three archive views refer to this actual case; they are not three independent simulations.

| Lane | Exact saved CLI source | SHA256 |
|---|---|---|
| search_00 | `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_00/as_run/salt_1/EXACT_NATIVE_COMMAND.json` | `dc2ac0dc386c51f336ee9e7ff54c52ac2b6ccb8a94ab8c777ea2e0f59c2b00f1` |
| search_01 | `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_01/as_run/salt_1/EXACT_NATIVE_COMMAND.json` | `dc2ac0dc386c51f336ee9e7ff54c52ac2b6ccb8a94ab8c777ea2e0f59c2b00f1` |
| search_02 | `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_02/as_run/salt_1/EXACT_NATIVE_COMMAND.json` | `dc2ac0dc386c51f336ee9e7ff54c52ac2b6ccb8a94ab8c777ea2e0f59c2b00f1` |

CLI routes above are displayed as actual absolute paths. All referenced sources and their original source pins are retained in GLOBAL_MODEL_LEDGERS.json; this operation does not rerun commands.

## salt_3

Source receiving locator: `/cases/1`. Original case use: `training`. Training is calibrated and tests were previously exposed; no blind-validation claim.

| Model/assumption/input | Actual prepared definition |
|---|---|
| Split | training; previously exposed retrospective assessment, not blind validation |
| Model and unknowns | Native SAM pressure [Pa], axial velocity [m/s], fluid and cylindrical layered-wall temperature [K] |
| Equations/closures | Native 1D mass/momentum/sensible transport; temperature-dependent properties; fD=eta*64/Re; radial wall conduction, native bulk-film exchange, exterior convection and nonlinear T^4 radiation |
| Retained/omitted terms | Gravity/acceleration/friction and declared thermal sources; no axial solid/fluid conduction, unresolved separate side-branch dynamics or full CFD enthalpy/pressure-work equivalence claim |
| Geometry/topology | Exact common geometry and source wall layer/area checks against preserved solve_12; 32 sections, 28 cylindrical walls, closed main path, no artificial reservoir/outlet/pump |
| Ordinary dimensions | Bore22.098mm; radial steel1.651mm; radial insulation35.56mm. Quartz bore21mm/radial2.2mm; fitting and heater stacks in DIMENSIONS_AND_RESISTANCE.json |
| Properties/units | Exact shared source EOS; rho=2293.6-0.7497T kg/m^3, Cp1423.47J/(kg K), source102-knot mu/k; fluid420–695K. Solid polynomials with geometry-equivalent k factors, not raw unscaled material k |
| Boundary/source ownership | The source configuration below supplies case heater/test powers, signed cooler duty, ambient and wall h; no target mass flow/temperature/wallHeatFlux read by the preparer |
| Initial/boundary state | Initial T459 K, velocity0.02m/s; pressure datum101000Pa, closed circulation solved |
| Heating magnitude/location | Main297.5W in original heater annuli; test37W in quartz source. Per-section allocation in MODEL_TRANSLATION.json |
| Cooler | Signed source-150.7696386734616W prescribed in original cooler sections; not a predicted duty or outlet-T pin |
| Ambient | 299.78999999999996K; original case convection hA and radiation emissivity/area retained |
| Estimated parameters | beta=0.4214328637393796 in[0,1], eta=1.7748101693393585 in[1,4], global across cases. No statistical confidence interval or physical property identification implied |
| Mesh/basis | 112 axial linear FE elements,8 radial insulation elements/2 in other layers; TRAP FIRST. No full mesh independence claim |
| Time | Steady solve; no physical timestep/horizon. Event1 not1second. Wall-clock time is recorded by execution, not yet available |
| Nonlinear/linear controls | FD Jacobian/fullSMP/preonly LU SuperLU_DIST; nlrel/nlabs1e-8, max30; ltol1e-6,max200. No tolerance relaxation |
| Numerical gates | Relative mass spread<=1e-6; whole reduced heat and section solid \|residual\|<=.01W; finite positive properties/pressure; fluid420–695K/Re<2300. Native process and scientific gates separate |
| Observations/reference | Native node/end postprocessors and source-coordinate bracketing; comparison targets and accepted CFD windows belong to separate reference/scoring evidence, never runtime source inputs |
| Limits | Known-duty conditional response; equivalent wall k, common-stack geometry, lumped extensions/caps and finite bulk-film model; no independent CFD/physical/full-energy validation |

[Actual CASE_RECORD](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/97ac6bcb6f233ee499bb88e1/actual/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/97ac6bcb6f233ee499bb88e1/actual/CASE_RECORD.md`

[Executed deck](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/97ac6bcb6f233ee499bb88e1/actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/97ac6bcb6f233ee499bb88e1/actual/input.i`

Deck SHA256: `7db9d3421f289da812a571d523c0906a59ecde5244235596546df0fa45acafee`.

[Accepted completion](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/97ac6bcb6f233ee499bb88e1/actual/completion.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/97ac6bcb6f233ee499bb88e1/actual/completion.json`

Completion SHA256: `ab6aa7fc17b0fbe22213786d0a2fd6a171f34db78b75a8bfbef2f41aba8be205`.

The following three archive views refer to this actual case; they are not three independent simulations.

| Lane | Exact saved CLI source | SHA256 |
|---|---|---|
| search_00 | `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_00/as_run/salt_3/EXACT_NATIVE_COMMAND.json` | `f4c8a0f5fc2f6b521409e90a370d209cdf81b9cf08f193bb6c4f30dd3db7dffd` |
| search_01 | `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_01/as_run/salt_3/EXACT_NATIVE_COMMAND.json` | `f4c8a0f5fc2f6b521409e90a370d209cdf81b9cf08f193bb6c4f30dd3db7dffd` |
| search_02 | `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_02/as_run/salt_3/EXACT_NATIVE_COMMAND.json` | `f4c8a0f5fc2f6b521409e90a370d209cdf81b9cf08f193bb6c4f30dd3db7dffd` |

CLI routes above are displayed as actual absolute paths. All referenced sources and their original source pins are retained in GLOBAL_MODEL_LEDGERS.json; this operation does not rerun commands.

## salt_2

Source receiving locator: `/cases/2`. Original case use: `training`. Training is calibrated and tests were previously exposed; no blind-validation claim.

| Model/assumption/input | Actual prepared definition |
|---|---|
| Split | training; previously exposed retrospective assessment, not blind validation |
| Model and unknowns | Native SAM pressure [Pa], axial velocity [m/s], fluid and cylindrical layered-wall temperature [K] |
| Equations/closures | Native 1D mass/momentum/sensible transport; temperature-dependent properties; fD=eta*64/Re; radial wall conduction, native bulk-film exchange, exterior convection and nonlinear T^4 radiation |
| Retained/omitted terms | Gravity/acceleration/friction and declared thermal sources; no axial solid/fluid conduction, unresolved separate side-branch dynamics or full CFD enthalpy/pressure-work equivalence claim |
| Geometry/topology | Exact common geometry and source wall layer/area checks against preserved solve_12; 32 sections, 28 cylindrical walls, closed main path, no artificial reservoir/outlet/pump |
| Ordinary dimensions | Bore22.098mm; radial steel1.651mm; radial insulation35.56mm. Quartz bore21mm/radial2.2mm; fitting and heater stacks in DIMENSIONS_AND_RESISTANCE.json |
| Properties/units | Exact shared source EOS; rho=2293.6-0.7497T kg/m^3, Cp1423.47J/(kg K), source102-knot mu/k; fluid420–695K. Solid polynomials with geometry-equivalent k factors, not raw unscaled material k |
| Boundary/source ownership | The source configuration below supplies case heater/test powers, signed cooler duty, ambient and wall h; no target mass flow/temperature/wallHeatFlux read by the preparer |
| Initial/boundary state | Initial T447 K, velocity0.02m/s; pressure datum101000Pa, closed circulation solved |
| Heating magnitude/location | Main265.69999999999999W in original heater annuli; test37W in quartz source. Per-section allocation in MODEL_TRANSLATION.json |
| Cooler | Signed source-136.35073990558769W prescribed in original cooler sections; not a predicted duty or outlet-T pin |
| Ambient | 299.19K; original case convection hA and radiation emissivity/area retained |
| Estimated parameters | beta=0.4214328637393796 in[0,1], eta=1.7748101693393585 in[1,4], global across cases. No statistical confidence interval or physical property identification implied |
| Mesh/basis | 112 axial linear FE elements,8 radial insulation elements/2 in other layers; TRAP FIRST. No full mesh independence claim |
| Time | Steady solve; no physical timestep/horizon. Event1 not1second. Wall-clock time is recorded by execution, not yet available |
| Nonlinear/linear controls | FD Jacobian/fullSMP/preonly LU SuperLU_DIST; nlrel/nlabs1e-8, max30; ltol1e-6,max200. No tolerance relaxation |
| Numerical gates | Relative mass spread<=1e-6; whole reduced heat and section solid \|residual\|<=.01W; finite positive properties/pressure; fluid420–695K/Re<2300. Native process and scientific gates separate |
| Observations/reference | Native node/end postprocessors and source-coordinate bracketing; comparison targets and accepted CFD windows belong to separate reference/scoring evidence, never runtime source inputs |
| Limits | Known-duty conditional response; equivalent wall k, common-stack geometry, lumped extensions/caps and finite bulk-film model; no independent CFD/physical/full-energy validation |

[Actual CASE_RECORD](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/83d50f223d0efbe25c9447ed/actual/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/83d50f223d0efbe25c9447ed/actual/CASE_RECORD.md`

[Executed deck](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/83d50f223d0efbe25c9447ed/actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/83d50f223d0efbe25c9447ed/actual/input.i`

Deck SHA256: `9adfa8600cbe6b840153910c92f99492b2a4674e837a53225ff69e83678e45f9`.

[Accepted completion](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/83d50f223d0efbe25c9447ed/actual/completion.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/83d50f223d0efbe25c9447ed/actual/completion.json`

Completion SHA256: `28541e9147489ad5d46e1e129cadbff6d43a00bc78e8750d89a62e2ac7e8ddc5`.

The following three archive views refer to this actual case; they are not three independent simulations.

| Lane | Exact saved CLI source | SHA256 |
|---|---|---|
| search_00 | `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_00/as_run/salt_2/EXACT_NATIVE_COMMAND.json` | `8ae7db0b822bb3be0b664b27ee7f68bc65f7100e8b4147aa859a61522d20911d` |
| search_01 | `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_01/as_run/salt_2/EXACT_NATIVE_COMMAND.json` | `8ae7db0b822bb3be0b664b27ee7f68bc65f7100e8b4147aa859a61522d20911d` |
| search_02 | `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_02/as_run/salt_2/EXACT_NATIVE_COMMAND.json` | `8ae7db0b822bb3be0b664b27ee7f68bc65f7100e8b4147aa859a61522d20911d` |

CLI routes above are displayed as actual absolute paths. All referenced sources and their original source pins are retained in GLOBAL_MODEL_LEDGERS.json; this operation does not rerun commands.

## salt_4

Source receiving locator: `/cases/3`. Original case use: `training`. Training is calibrated and tests were previously exposed; no blind-validation claim.

| Model/assumption/input | Actual prepared definition |
|---|---|
| Split | training; previously exposed retrospective assessment, not blind validation |
| Model and unknowns | Native SAM pressure [Pa], axial velocity [m/s], fluid and cylindrical layered-wall temperature [K] |
| Equations/closures | Native 1D mass/momentum/sensible transport; temperature-dependent properties; fD=eta*64/Re; radial wall conduction, native bulk-film exchange, exterior convection and nonlinear T^4 radiation |
| Retained/omitted terms | Gravity/acceleration/friction and declared thermal sources; no axial solid/fluid conduction, unresolved separate side-branch dynamics or full CFD enthalpy/pressure-work equivalence claim |
| Geometry/topology | Exact common geometry and source wall layer/area checks against preserved solve_12; 32 sections, 28 cylindrical walls, closed main path, no artificial reservoir/outlet/pump |
| Ordinary dimensions | Bore22.098mm; radial steel1.651mm; radial insulation35.56mm. Quartz bore21mm/radial2.2mm; fitting and heater stacks in DIMENSIONS_AND_RESISTANCE.json |
| Properties/units | Exact shared source EOS; rho=2293.6-0.7497T kg/m^3, Cp1423.47J/(kg K), source102-knot mu/k; fluid420–695K. Solid polynomials with geometry-equivalent k factors, not raw unscaled material k |
| Boundary/source ownership | The source configuration below supplies case heater/test powers, signed cooler duty, ambient and wall h; no target mass flow/temperature/wallHeatFlux read by the preparer |
| Initial/boundary state | Initial T475 K, velocity0.02m/s; pressure datum101000Pa, closed circulation solved |
| Heating magnitude/location | Main337.59999999999991W in original heater annuli; test37W in quartz source. Per-section allocation in MODEL_TRANSLATION.json |
| Cooler | Signed source-169.22681503750104W prescribed in original cooler sections; not a predicted duty or outlet-T pin |
| Ambient | 299.96999999999997K; original case convection hA and radiation emissivity/area retained |
| Estimated parameters | beta=0.4214328637393796 in[0,1], eta=1.7748101693393585 in[1,4], global across cases. No statistical confidence interval or physical property identification implied |
| Mesh/basis | 112 axial linear FE elements,8 radial insulation elements/2 in other layers; TRAP FIRST. No full mesh independence claim |
| Time | Steady solve; no physical timestep/horizon. Event1 not1second. Wall-clock time is recorded by execution, not yet available |
| Nonlinear/linear controls | FD Jacobian/fullSMP/preonly LU SuperLU_DIST; nlrel/nlabs1e-8, max30; ltol1e-6,max200. No tolerance relaxation |
| Numerical gates | Relative mass spread<=1e-6; whole reduced heat and section solid \|residual\|<=.01W; finite positive properties/pressure; fluid420–695K/Re<2300. Native process and scientific gates separate |
| Observations/reference | Native node/end postprocessors and source-coordinate bracketing; comparison targets and accepted CFD windows belong to separate reference/scoring evidence, never runtime source inputs |
| Limits | Known-duty conditional response; equivalent wall k, common-stack geometry, lumped extensions/caps and finite bulk-film model; no independent CFD/physical/full-energy validation |

[Actual CASE_RECORD](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/ccb3a126b43f8e005ecfb3a5/actual/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/ccb3a126b43f8e005ecfb3a5/actual/CASE_RECORD.md`

[Executed deck](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/ccb3a126b43f8e005ecfb3a5/actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/ccb3a126b43f8e005ecfb3a5/actual/input.i`

Deck SHA256: `23bae6f1f6b9af60720f860fc00817401cc5ca12014d501bb70f1de6473b7ca6`.

[Accepted completion](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/ccb3a126b43f8e005ecfb3a5/actual/completion.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/ccb3a126b43f8e005ecfb3a5/actual/completion.json`

Completion SHA256: `2fe600941b2988c639c1d14b3034333daf801889cd12e267c170abf3e51c898a`.

The following three archive views refer to this actual case; they are not three independent simulations.

| Lane | Exact saved CLI source | SHA256 |
|---|---|---|
| search_00 | `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_00/as_run/salt_4/EXACT_NATIVE_COMMAND.json` | `b1b67c19d866bc4d36836a329a31fb87ccd6c12cfb06a4b641c7a7012c74c16d` |
| search_01 | `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_01/as_run/salt_4/EXACT_NATIVE_COMMAND.json` | `b1b67c19d866bc4d36836a329a31fb87ccd6c12cfb06a4b641c7a7012c74c16d` |
| search_02 | `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_02/as_run/salt_4/EXACT_NATIVE_COMMAND.json` | `b1b67c19d866bc4d36836a329a31fb87ccd6c12cfb06a4b641c7a7012c74c16d` |

CLI routes above are displayed as actual absolute paths. All referenced sources and their original source pins are retained in GLOBAL_MODEL_LEDGERS.json; this operation does not rerun commands.

## salt2_lo5q

Source receiving locator: `/cases/4`. Original case use: `testing`. Training is calibrated and tests were previously exposed; no blind-validation claim.

| Model/assumption/input | Actual prepared definition |
|---|---|
| Split | testing; previously exposed retrospective assessment, not blind validation |
| Model and unknowns | Native SAM pressure [Pa], axial velocity [m/s], fluid and cylindrical layered-wall temperature [K] |
| Equations/closures | Native 1D mass/momentum/sensible transport; temperature-dependent properties; fD=eta*64/Re; radial wall conduction, native bulk-film exchange, exterior convection and nonlinear T^4 radiation |
| Retained/omitted terms | Gravity/acceleration/friction and declared thermal sources; no axial solid/fluid conduction, unresolved separate side-branch dynamics or full CFD enthalpy/pressure-work equivalence claim |
| Geometry/topology | Exact common geometry and source wall layer/area checks against preserved solve_12; 32 sections, 28 cylindrical walls, closed main path, no artificial reservoir/outlet/pump |
| Ordinary dimensions | Bore22.098mm; radial steel1.651mm; radial insulation35.56mm. Quartz bore21mm/radial2.2mm; fitting and heater stacks in DIMENSIONS_AND_RESISTANCE.json |
| Properties/units | Exact shared source EOS; rho=2293.6-0.7497T kg/m^3, Cp1423.47J/(kg K), source102-knot mu/k; fluid420–695K. Solid polynomials with geometry-equivalent k factors, not raw unscaled material k |
| Boundary/source ownership | The source configuration below supplies case heater/test powers, signed cooler duty, ambient and wall h; no target mass flow/temperature/wallHeatFlux read by the preparer |
| Initial/boundary state | Initial T447 K, velocity0.02m/s; pressure datum101000Pa, closed circulation solved |
| Heating magnitude/location | Main252.41499999999991W in original heater annuli; test37W in quartz source. Per-section allocation in MODEL_TRANSLATION.json |
| Cooler | Signed source-129.53320291040001W prescribed in original cooler sections; not a predicted duty or outlet-T pin |
| Ambient | 299.19K; original case convection hA and radiation emissivity/area retained |
| Estimated parameters | beta=0.4214328637393796 in[0,1], eta=1.7748101693393585 in[1,4], global across cases. No statistical confidence interval or physical property identification implied |
| Mesh/basis | 112 axial linear FE elements,8 radial insulation elements/2 in other layers; TRAP FIRST. No full mesh independence claim |
| Time | Steady solve; no physical timestep/horizon. Event1 not1second. Wall-clock time is recorded by execution, not yet available |
| Nonlinear/linear controls | FD Jacobian/fullSMP/preonly LU SuperLU_DIST; nlrel/nlabs1e-8, max30; ltol1e-6,max200. No tolerance relaxation |
| Numerical gates | Relative mass spread<=1e-6; whole reduced heat and section solid \|residual\|<=.01W; finite positive properties/pressure; fluid420–695K/Re<2300. Native process and scientific gates separate |
| Observations/reference | Native node/end postprocessors and source-coordinate bracketing; comparison targets and accepted CFD windows belong to separate reference/scoring evidence, never runtime source inputs |
| Limits | Known-duty conditional response; equivalent wall k, common-stack geometry, lumped extensions/caps and finite bulk-film model; no independent CFD/physical/full-energy validation |

[Actual CASE_RECORD](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/campaign/requests/5f5c854d2f3e99f4361b0810a083160dc624db04757b0576838c6b94fadd5ab5/native/native_session/source_92846f65411d0bf2/evaluations/f92e28a75606c7891d336c9a/actual/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/campaign/requests/5f5c854d2f3e99f4361b0810a083160dc624db04757b0576838c6b94fadd5ab5/native/native_session/source_92846f65411d0bf2/evaluations/f92e28a75606c7891d336c9a/actual/CASE_RECORD.md`

[Executed deck](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/campaign/requests/5f5c854d2f3e99f4361b0810a083160dc624db04757b0576838c6b94fadd5ab5/native/native_session/source_92846f65411d0bf2/evaluations/f92e28a75606c7891d336c9a/actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/campaign/requests/5f5c854d2f3e99f4361b0810a083160dc624db04757b0576838c6b94fadd5ab5/native/native_session/source_92846f65411d0bf2/evaluations/f92e28a75606c7891d336c9a/actual/input.i`

Deck SHA256: `156232daedffe04856c05713b6d0bb6497b6bc32729c7c58e834cd832a63c614`.

[Accepted completion](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/campaign/requests/5f5c854d2f3e99f4361b0810a083160dc624db04757b0576838c6b94fadd5ab5/native/native_session/source_92846f65411d0bf2/evaluations/f92e28a75606c7891d336c9a/actual/completion.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/campaign/requests/5f5c854d2f3e99f4361b0810a083160dc624db04757b0576838c6b94fadd5ab5/native/native_session/source_92846f65411d0bf2/evaluations/f92e28a75606c7891d336c9a/actual/completion.json`

Completion SHA256: `bff43a2e82a61edf8b67fa01de8b8a546cb6d8063ccd8496081fa6dba307075a`.

The following three archive views refer to this actual case; they are not three independent simulations.

| Lane | Exact saved CLI source | SHA256 |
|---|---|---|
| search_00 | `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_00/as_run/salt2_lo5q/EXACT_NATIVE_COMMAND.json` | `0c38c36f3fa43324e545bd2992e94fd7197e953457c8035fd8e366757e521f63` |
| search_01 | `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_01/as_run/salt2_lo5q/EXACT_NATIVE_COMMAND.json` | `0c38c36f3fa43324e545bd2992e94fd7197e953457c8035fd8e366757e521f63` |
| search_02 | `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_02/as_run/salt2_lo5q/EXACT_NATIVE_COMMAND.json` | `0c38c36f3fa43324e545bd2992e94fd7197e953457c8035fd8e366757e521f63` |

CLI routes above are displayed as actual absolute paths. All referenced sources and their original source pins are retained in GLOBAL_MODEL_LEDGERS.json; this operation does not rerun commands.

## salt2_hi5q

Source receiving locator: `/cases/5`. Original case use: `testing`. Training is calibrated and tests were previously exposed; no blind-validation claim.

| Model/assumption/input | Actual prepared definition |
|---|---|
| Split | testing; previously exposed retrospective assessment, not blind validation |
| Model and unknowns | Native SAM pressure [Pa], axial velocity [m/s], fluid and cylindrical layered-wall temperature [K] |
| Equations/closures | Native 1D mass/momentum/sensible transport; temperature-dependent properties; fD=eta*64/Re; radial wall conduction, native bulk-film exchange, exterior convection and nonlinear T^4 radiation |
| Retained/omitted terms | Gravity/acceleration/friction and declared thermal sources; no axial solid/fluid conduction, unresolved separate side-branch dynamics or full CFD enthalpy/pressure-work equivalence claim |
| Geometry/topology | Exact common geometry and source wall layer/area checks against preserved solve_12; 32 sections, 28 cylindrical walls, closed main path, no artificial reservoir/outlet/pump |
| Ordinary dimensions | Bore22.098mm; radial steel1.651mm; radial insulation35.56mm. Quartz bore21mm/radial2.2mm; fitting and heater stacks in DIMENSIONS_AND_RESISTANCE.json |
| Properties/units | Exact shared source EOS; rho=2293.6-0.7497T kg/m^3, Cp1423.47J/(kg K), source102-knot mu/k; fluid420–695K. Solid polynomials with geometry-equivalent k factors, not raw unscaled material k |
| Boundary/source ownership | The source configuration below supplies case heater/test powers, signed cooler duty, ambient and wall h; no target mass flow/temperature/wallHeatFlux read by the preparer |
| Initial/boundary state | Initial T447 K, velocity0.02m/s; pressure datum101000Pa, closed circulation solved |
| Heating magnitude/location | Main278.98499999999996W in original heater annuli; test37W in quartz source. Per-section allocation in MODEL_TRANSLATION.json |
| Cooler | Signed source-143.16827690080001W prescribed in original cooler sections; not a predicted duty or outlet-T pin |
| Ambient | 299.19K; original case convection hA and radiation emissivity/area retained |
| Estimated parameters | beta=0.4214328637393796 in[0,1], eta=1.7748101693393585 in[1,4], global across cases. No statistical confidence interval or physical property identification implied |
| Mesh/basis | 112 axial linear FE elements,8 radial insulation elements/2 in other layers; TRAP FIRST. No full mesh independence claim |
| Time | Steady solve; no physical timestep/horizon. Event1 not1second. Wall-clock time is recorded by execution, not yet available |
| Nonlinear/linear controls | FD Jacobian/fullSMP/preonly LU SuperLU_DIST; nlrel/nlabs1e-8, max30; ltol1e-6,max200. No tolerance relaxation |
| Numerical gates | Relative mass spread<=1e-6; whole reduced heat and section solid \|residual\|<=.01W; finite positive properties/pressure; fluid420–695K/Re<2300. Native process and scientific gates separate |
| Observations/reference | Native node/end postprocessors and source-coordinate bracketing; comparison targets and accepted CFD windows belong to separate reference/scoring evidence, never runtime source inputs |
| Limits | Known-duty conditional response; equivalent wall k, common-stack geometry, lumped extensions/caps and finite bulk-film model; no independent CFD/physical/full-energy validation |

[Actual CASE_RECORD](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/campaign/requests/5f5c854d2f3e99f4361b0810a083160dc624db04757b0576838c6b94fadd5ab5/native/native_session/source_92846f65411d0bf2/evaluations/36e55e0de3001ffae0e4abf0/actual/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/campaign/requests/5f5c854d2f3e99f4361b0810a083160dc624db04757b0576838c6b94fadd5ab5/native/native_session/source_92846f65411d0bf2/evaluations/36e55e0de3001ffae0e4abf0/actual/CASE_RECORD.md`

[Executed deck](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/campaign/requests/5f5c854d2f3e99f4361b0810a083160dc624db04757b0576838c6b94fadd5ab5/native/native_session/source_92846f65411d0bf2/evaluations/36e55e0de3001ffae0e4abf0/actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/campaign/requests/5f5c854d2f3e99f4361b0810a083160dc624db04757b0576838c6b94fadd5ab5/native/native_session/source_92846f65411d0bf2/evaluations/36e55e0de3001ffae0e4abf0/actual/input.i`

Deck SHA256: `6a61f04989038c113d89b62e2c869e0aae0be9e13490dffed6dbe3cffeed49e7`.

[Accepted completion](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/campaign/requests/5f5c854d2f3e99f4361b0810a083160dc624db04757b0576838c6b94fadd5ab5/native/native_session/source_92846f65411d0bf2/evaluations/36e55e0de3001ffae0e4abf0/actual/completion.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/campaign/requests/5f5c854d2f3e99f4361b0810a083160dc624db04757b0576838c6b94fadd5ab5/native/native_session/source_92846f65411d0bf2/evaluations/36e55e0de3001ffae0e4abf0/actual/completion.json`

Completion SHA256: `29c28d4bb8d5de273fc013d88e15e691609e7e8ad810b6dbdf726bee43b6dd71`.

The following three archive views refer to this actual case; they are not three independent simulations.

| Lane | Exact saved CLI source | SHA256 |
|---|---|---|
| search_00 | `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_00/as_run/salt2_hi5q/EXACT_NATIVE_COMMAND.json` | `d9cbef1ebbc01fb68c26246feaeeee00c5558b6dd9309c198ca45eda2a467a73` |
| search_01 | `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_01/as_run/salt2_hi5q/EXACT_NATIVE_COMMAND.json` | `d9cbef1ebbc01fb68c26246feaeeee00c5558b6dd9309c198ca45eda2a467a73` |
| search_02 | `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_02/as_run/salt2_hi5q/EXACT_NATIVE_COMMAND.json` | `d9cbef1ebbc01fb68c26246feaeeee00c5558b6dd9309c198ca45eda2a467a73` |

CLI routes above are displayed as actual absolute paths. All referenced sources and their original source pins are retained in GLOBAL_MODEL_LEDGERS.json; this operation does not rerun commands.

## salt2_lo10q

Source receiving locator: `/cases/6`. Original case use: `testing`. Training is calibrated and tests were previously exposed; no blind-validation claim.

| Model/assumption/input | Actual prepared definition |
|---|---|
| Split | testing; previously exposed retrospective assessment, not blind validation |
| Model and unknowns | Native SAM pressure [Pa], axial velocity [m/s], fluid and cylindrical layered-wall temperature [K] |
| Equations/closures | Native 1D mass/momentum/sensible transport; temperature-dependent properties; fD=eta*64/Re; radial wall conduction, native bulk-film exchange, exterior convection and nonlinear T^4 radiation |
| Retained/omitted terms | Gravity/acceleration/friction and declared thermal sources; no axial solid/fluid conduction, unresolved separate side-branch dynamics or full CFD enthalpy/pressure-work equivalence claim |
| Geometry/topology | Exact common geometry and source wall layer/area checks against preserved solve_12; 32 sections, 28 cylindrical walls, closed main path, no artificial reservoir/outlet/pump |
| Ordinary dimensions | Bore22.098mm; radial steel1.651mm; radial insulation35.56mm. Quartz bore21mm/radial2.2mm; fitting and heater stacks in DIMENSIONS_AND_RESISTANCE.json |
| Properties/units | Exact shared source EOS; rho=2293.6-0.7497T kg/m^3, Cp1423.47J/(kg K), source102-knot mu/k; fluid420–695K. Solid polynomials with geometry-equivalent k factors, not raw unscaled material k |
| Boundary/source ownership | The source configuration below supplies case heater/test powers, signed cooler duty, ambient and wall h; no target mass flow/temperature/wallHeatFlux read by the preparer |
| Initial/boundary state | Initial T447 K, velocity0.02m/s; pressure datum101000Pa, closed circulation solved |
| Heating magnitude/location | Main239.13W in original heater annuli; test37W in quartz source. Per-section allocation in MODEL_TRANSLATION.json |
| Cooler | Signed source-122.71566591500002W prescribed in original cooler sections; not a predicted duty or outlet-T pin |
| Ambient | 299.19K; original case convection hA and radiation emissivity/area retained |
| Estimated parameters | beta=0.4214328637393796 in[0,1], eta=1.7748101693393585 in[1,4], global across cases. No statistical confidence interval or physical property identification implied |
| Mesh/basis | 112 axial linear FE elements,8 radial insulation elements/2 in other layers; TRAP FIRST. No full mesh independence claim |
| Time | Steady solve; no physical timestep/horizon. Event1 not1second. Wall-clock time is recorded by execution, not yet available |
| Nonlinear/linear controls | FD Jacobian/fullSMP/preonly LU SuperLU_DIST; nlrel/nlabs1e-8, max30; ltol1e-6,max200. No tolerance relaxation |
| Numerical gates | Relative mass spread<=1e-6; whole reduced heat and section solid \|residual\|<=.01W; finite positive properties/pressure; fluid420–695K/Re<2300. Native process and scientific gates separate |
| Observations/reference | Native node/end postprocessors and source-coordinate bracketing; comparison targets and accepted CFD windows belong to separate reference/scoring evidence, never runtime source inputs |
| Limits | Known-duty conditional response; equivalent wall k, common-stack geometry, lumped extensions/caps and finite bulk-film model; no independent CFD/physical/full-energy validation |

[Actual CASE_RECORD](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/campaign/requests/5f5c854d2f3e99f4361b0810a083160dc624db04757b0576838c6b94fadd5ab5/native/native_session/source_92846f65411d0bf2/evaluations/fef4f43e7748d133746b2ab0/actual/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/campaign/requests/5f5c854d2f3e99f4361b0810a083160dc624db04757b0576838c6b94fadd5ab5/native/native_session/source_92846f65411d0bf2/evaluations/fef4f43e7748d133746b2ab0/actual/CASE_RECORD.md`

[Executed deck](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/campaign/requests/5f5c854d2f3e99f4361b0810a083160dc624db04757b0576838c6b94fadd5ab5/native/native_session/source_92846f65411d0bf2/evaluations/fef4f43e7748d133746b2ab0/actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/campaign/requests/5f5c854d2f3e99f4361b0810a083160dc624db04757b0576838c6b94fadd5ab5/native/native_session/source_92846f65411d0bf2/evaluations/fef4f43e7748d133746b2ab0/actual/input.i`

Deck SHA256: `e099aec8c9496f412f8192d79e6bf1cf8a87ed345c1d95288db4c17e73e1e752`.

[Accepted completion](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/campaign/requests/5f5c854d2f3e99f4361b0810a083160dc624db04757b0576838c6b94fadd5ab5/native/native_session/source_92846f65411d0bf2/evaluations/fef4f43e7748d133746b2ab0/actual/completion.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/campaign/requests/5f5c854d2f3e99f4361b0810a083160dc624db04757b0576838c6b94fadd5ab5/native/native_session/source_92846f65411d0bf2/evaluations/fef4f43e7748d133746b2ab0/actual/completion.json`

Completion SHA256: `a00f8f927a33872cd5e2c87513d96e51cf4a5fc1a194aae3efbafc89bb391dc3`.

The following three archive views refer to this actual case; they are not three independent simulations.

| Lane | Exact saved CLI source | SHA256 |
|---|---|---|
| search_00 | `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_00/as_run/salt2_lo10q/EXACT_NATIVE_COMMAND.json` | `a6f9e05a326265eb8ebe50c96977603b0f55400a5e90c02e05e363d6dcae4ccb` |
| search_01 | `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_01/as_run/salt2_lo10q/EXACT_NATIVE_COMMAND.json` | `a6f9e05a326265eb8ebe50c96977603b0f55400a5e90c02e05e363d6dcae4ccb` |
| search_02 | `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_02/as_run/salt2_lo10q/EXACT_NATIVE_COMMAND.json` | `a6f9e05a326265eb8ebe50c96977603b0f55400a5e90c02e05e363d6dcae4ccb` |

CLI routes above are displayed as actual absolute paths. All referenced sources and their original source pins are retained in GLOBAL_MODEL_LEDGERS.json; this operation does not rerun commands.

## salt2_hi10q

Source receiving locator: `/cases/7`. Original case use: `testing`. Training is calibrated and tests were previously exposed; no blind-validation claim.

| Model/assumption/input | Actual prepared definition |
|---|---|
| Split | testing; previously exposed retrospective assessment, not blind validation |
| Model and unknowns | Native SAM pressure [Pa], axial velocity [m/s], fluid and cylindrical layered-wall temperature [K] |
| Equations/closures | Native 1D mass/momentum/sensible transport; temperature-dependent properties; fD=eta*64/Re; radial wall conduction, native bulk-film exchange, exterior convection and nonlinear T^4 radiation |
| Retained/omitted terms | Gravity/acceleration/friction and declared thermal sources; no axial solid/fluid conduction, unresolved separate side-branch dynamics or full CFD enthalpy/pressure-work equivalence claim |
| Geometry/topology | Exact common geometry and source wall layer/area checks against preserved solve_12; 32 sections, 28 cylindrical walls, closed main path, no artificial reservoir/outlet/pump |
| Ordinary dimensions | Bore22.098mm; radial steel1.651mm; radial insulation35.56mm. Quartz bore21mm/radial2.2mm; fitting and heater stacks in DIMENSIONS_AND_RESISTANCE.json |
| Properties/units | Exact shared source EOS; rho=2293.6-0.7497T kg/m^3, Cp1423.47J/(kg K), source102-knot mu/k; fluid420–695K. Solid polynomials with geometry-equivalent k factors, not raw unscaled material k |
| Boundary/source ownership | The source configuration below supplies case heater/test powers, signed cooler duty, ambient and wall h; no target mass flow/temperature/wallHeatFlux read by the preparer |
| Initial/boundary state | Initial T447 K, velocity0.02m/s; pressure datum101000Pa, closed circulation solved |
| Heating magnitude/location | Main292.26999999999992W in original heater annuli; test37W in quartz source. Per-section allocation in MODEL_TRANSLATION.json |
| Cooler | Signed source-149.98581389620003W prescribed in original cooler sections; not a predicted duty or outlet-T pin |
| Ambient | 299.19K; original case convection hA and radiation emissivity/area retained |
| Estimated parameters | beta=0.4214328637393796 in[0,1], eta=1.7748101693393585 in[1,4], global across cases. No statistical confidence interval or physical property identification implied |
| Mesh/basis | 112 axial linear FE elements,8 radial insulation elements/2 in other layers; TRAP FIRST. No full mesh independence claim |
| Time | Steady solve; no physical timestep/horizon. Event1 not1second. Wall-clock time is recorded by execution, not yet available |
| Nonlinear/linear controls | FD Jacobian/fullSMP/preonly LU SuperLU_DIST; nlrel/nlabs1e-8, max30; ltol1e-6,max200. No tolerance relaxation |
| Numerical gates | Relative mass spread<=1e-6; whole reduced heat and section solid \|residual\|<=.01W; finite positive properties/pressure; fluid420–695K/Re<2300. Native process and scientific gates separate |
| Observations/reference | Native node/end postprocessors and source-coordinate bracketing; comparison targets and accepted CFD windows belong to separate reference/scoring evidence, never runtime source inputs |
| Limits | Known-duty conditional response; equivalent wall k, common-stack geometry, lumped extensions/caps and finite bulk-film model; no independent CFD/physical/full-energy validation |

[Actual CASE_RECORD](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/campaign/requests/5f5c854d2f3e99f4361b0810a083160dc624db04757b0576838c6b94fadd5ab5/native/native_session/source_92846f65411d0bf2/evaluations/19a226d6845f3a7796209f44/actual/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/campaign/requests/5f5c854d2f3e99f4361b0810a083160dc624db04757b0576838c6b94fadd5ab5/native/native_session/source_92846f65411d0bf2/evaluations/19a226d6845f3a7796209f44/actual/CASE_RECORD.md`

[Executed deck](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/campaign/requests/5f5c854d2f3e99f4361b0810a083160dc624db04757b0576838c6b94fadd5ab5/native/native_session/source_92846f65411d0bf2/evaluations/19a226d6845f3a7796209f44/actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/campaign/requests/5f5c854d2f3e99f4361b0810a083160dc624db04757b0576838c6b94fadd5ab5/native/native_session/source_92846f65411d0bf2/evaluations/19a226d6845f3a7796209f44/actual/input.i`

Deck SHA256: `3d9794eccc1704aaa23e28f86a742332bdbe618473ff6adcc4588a7b3223a87b`.

[Accepted completion](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/campaign/requests/5f5c854d2f3e99f4361b0810a083160dc624db04757b0576838c6b94fadd5ab5/native/native_session/source_92846f65411d0bf2/evaluations/19a226d6845f3a7796209f44/actual/completion.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/campaign/requests/5f5c854d2f3e99f4361b0810a083160dc624db04757b0576838c6b94fadd5ab5/native/native_session/source_92846f65411d0bf2/evaluations/19a226d6845f3a7796209f44/actual/completion.json`

Completion SHA256: `598bf4acd472bf05751d39e1a440208082c2c6835a977c5490c33ae002bdc30d`.

The following three archive views refer to this actual case; they are not three independent simulations.

| Lane | Exact saved CLI source | SHA256 |
|---|---|---|
| search_00 | `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_00/as_run/salt2_hi10q/EXACT_NATIVE_COMMAND.json` | `d1a92778da5d3f4870d3ba9de06239d099f41da441201ff3e6f090bf8e5095f3` |
| search_01 | `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_01/as_run/salt2_hi10q/EXACT_NATIVE_COMMAND.json` | `d1a92778da5d3f4870d3ba9de06239d099f41da441201ff3e6f090bf8e5095f3` |
| search_02 | `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_02/as_run/salt2_hi10q/EXACT_NATIVE_COMMAND.json` | `d1a92778da5d3f4870d3ba9de06239d099f41da441201ff3e6f090bf8e5095f3` |

CLI routes above are displayed as actual absolute paths. All referenced sources and their original source pins are retained in GLOBAL_MODEL_LEDGERS.json; this operation does not rerun commands.

## salt4_lo10q

Source receiving locator: `/cases/8`. Original case use: `testing`. Training is calibrated and tests were previously exposed; no blind-validation claim.

| Model/assumption/input | Actual prepared definition |
|---|---|
| Split | testing; previously exposed retrospective assessment, not blind validation |
| Model and unknowns | Native SAM pressure [Pa], axial velocity [m/s], fluid and cylindrical layered-wall temperature [K] |
| Equations/closures | Native 1D mass/momentum/sensible transport; temperature-dependent properties; fD=eta*64/Re; radial wall conduction, native bulk-film exchange, exterior convection and nonlinear T^4 radiation |
| Retained/omitted terms | Gravity/acceleration/friction and declared thermal sources; no axial solid/fluid conduction, unresolved separate side-branch dynamics or full CFD enthalpy/pressure-work equivalence claim |
| Geometry/topology | Exact common geometry and source wall layer/area checks against preserved solve_12; 32 sections, 28 cylindrical walls, closed main path, no artificial reservoir/outlet/pump |
| Ordinary dimensions | Bore22.098mm; radial steel1.651mm; radial insulation35.56mm. Quartz bore21mm/radial2.2mm; fitting and heater stacks in DIMENSIONS_AND_RESISTANCE.json |
| Properties/units | Exact shared source EOS; rho=2293.6-0.7497T kg/m^3, Cp1423.47J/(kg K), source102-knot mu/k; fluid420–695K. Solid polynomials with geometry-equivalent k factors, not raw unscaled material k |
| Boundary/source ownership | The source configuration below supplies case heater/test powers, signed cooler duty, ambient and wall h; no target mass flow/temperature/wallHeatFlux read by the preparer |
| Initial/boundary state | Initial T475 K, velocity0.02m/s; pressure datum101000Pa, closed circulation solved |
| Heating magnitude/location | Main303.84000000000003W in original heater annuli; test37W in quartz source. Per-section allocation in MODEL_TRANSLATION.json |
| Cooler | Signed source-152.30413353360001W prescribed in original cooler sections; not a predicted duty or outlet-T pin |
| Ambient | 299.96999999999997K; original case convection hA and radiation emissivity/area retained |
| Estimated parameters | beta=0.4214328637393796 in[0,1], eta=1.7748101693393585 in[1,4], global across cases. No statistical confidence interval or physical property identification implied |
| Mesh/basis | 112 axial linear FE elements,8 radial insulation elements/2 in other layers; TRAP FIRST. No full mesh independence claim |
| Time | Steady solve; no physical timestep/horizon. Event1 not1second. Wall-clock time is recorded by execution, not yet available |
| Nonlinear/linear controls | FD Jacobian/fullSMP/preonly LU SuperLU_DIST; nlrel/nlabs1e-8, max30; ltol1e-6,max200. No tolerance relaxation |
| Numerical gates | Relative mass spread<=1e-6; whole reduced heat and section solid \|residual\|<=.01W; finite positive properties/pressure; fluid420–695K/Re<2300. Native process and scientific gates separate |
| Observations/reference | Native node/end postprocessors and source-coordinate bracketing; comparison targets and accepted CFD windows belong to separate reference/scoring evidence, never runtime source inputs |
| Limits | Known-duty conditional response; equivalent wall k, common-stack geometry, lumped extensions/caps and finite bulk-film model; no independent CFD/physical/full-energy validation |

[Actual CASE_RECORD](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/campaign/requests/5f5c854d2f3e99f4361b0810a083160dc624db04757b0576838c6b94fadd5ab5/native/native_session/source_92846f65411d0bf2/evaluations/3305951d327f1513ef6581f2/actual/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/campaign/requests/5f5c854d2f3e99f4361b0810a083160dc624db04757b0576838c6b94fadd5ab5/native/native_session/source_92846f65411d0bf2/evaluations/3305951d327f1513ef6581f2/actual/CASE_RECORD.md`

[Executed deck](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/campaign/requests/5f5c854d2f3e99f4361b0810a083160dc624db04757b0576838c6b94fadd5ab5/native/native_session/source_92846f65411d0bf2/evaluations/3305951d327f1513ef6581f2/actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/campaign/requests/5f5c854d2f3e99f4361b0810a083160dc624db04757b0576838c6b94fadd5ab5/native/native_session/source_92846f65411d0bf2/evaluations/3305951d327f1513ef6581f2/actual/input.i`

Deck SHA256: `c86b8ab224e57a37edcdf208e509db6750bd9e9aacc566a9f09cb8ae1a761041`.

[Accepted completion](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/campaign/requests/5f5c854d2f3e99f4361b0810a083160dc624db04757b0576838c6b94fadd5ab5/native/native_session/source_92846f65411d0bf2/evaluations/3305951d327f1513ef6581f2/actual/completion.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/campaign/requests/5f5c854d2f3e99f4361b0810a083160dc624db04757b0576838c6b94fadd5ab5/native/native_session/source_92846f65411d0bf2/evaluations/3305951d327f1513ef6581f2/actual/completion.json`

Completion SHA256: `b74f311a6322bc7962672fb6d35e8fc45a9eecca367259769b2017fc9ae15674`.

The following three archive views refer to this actual case; they are not three independent simulations.

| Lane | Exact saved CLI source | SHA256 |
|---|---|---|
| search_00 | `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_00/as_run/salt4_lo10q/EXACT_NATIVE_COMMAND.json` | `ca6c3129e6760ab4852d081a5c0dbe2d15b35f6c1e011259662d5ec0dfb4c724` |
| search_01 | `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_01/as_run/salt4_lo10q/EXACT_NATIVE_COMMAND.json` | `ca6c3129e6760ab4852d081a5c0dbe2d15b35f6c1e011259662d5ec0dfb4c724` |
| search_02 | `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_02/as_run/salt4_lo10q/EXACT_NATIVE_COMMAND.json` | `ca6c3129e6760ab4852d081a5c0dbe2d15b35f6c1e011259662d5ec0dfb4c724` |

CLI routes above are displayed as actual absolute paths. All referenced sources and their original source pins are retained in GLOBAL_MODEL_LEDGERS.json; this operation does not rerun commands.

## salt4_hi10q

Source receiving locator: `/cases/9`. Original case use: `testing`. Training is calibrated and tests were previously exposed; no blind-validation claim.

| Model/assumption/input | Actual prepared definition |
|---|---|
| Split | testing; previously exposed retrospective assessment, not blind validation |
| Model and unknowns | Native SAM pressure [Pa], axial velocity [m/s], fluid and cylindrical layered-wall temperature [K] |
| Equations/closures | Native 1D mass/momentum/sensible transport; temperature-dependent properties; fD=eta*64/Re; radial wall conduction, native bulk-film exchange, exterior convection and nonlinear T^4 radiation |
| Retained/omitted terms | Gravity/acceleration/friction and declared thermal sources; no axial solid/fluid conduction, unresolved separate side-branch dynamics or full CFD enthalpy/pressure-work equivalence claim |
| Geometry/topology | Exact common geometry and source wall layer/area checks against preserved solve_12; 32 sections, 28 cylindrical walls, closed main path, no artificial reservoir/outlet/pump |
| Ordinary dimensions | Bore22.098mm; radial steel1.651mm; radial insulation35.56mm. Quartz bore21mm/radial2.2mm; fitting and heater stacks in DIMENSIONS_AND_RESISTANCE.json |
| Properties/units | Exact shared source EOS; rho=2293.6-0.7497T kg/m^3, Cp1423.47J/(kg K), source102-knot mu/k; fluid420–695K. Solid polynomials with geometry-equivalent k factors, not raw unscaled material k |
| Boundary/source ownership | The source configuration below supplies case heater/test powers, signed cooler duty, ambient and wall h; no target mass flow/temperature/wallHeatFlux read by the preparer |
| Initial/boundary state | Initial T475 K, velocity0.02m/s; pressure datum101000Pa, closed circulation solved |
| Heating magnitude/location | Main371.36000000000104W in original heater annuli; test37W in quartz source. Per-section allocation in MODEL_TRANSLATION.json |
| Cooler | Signed source-186.14949654160003W prescribed in original cooler sections; not a predicted duty or outlet-T pin |
| Ambient | 299.96999999999997K; original case convection hA and radiation emissivity/area retained |
| Estimated parameters | beta=0.4214328637393796 in[0,1], eta=1.7748101693393585 in[1,4], global across cases. No statistical confidence interval or physical property identification implied |
| Mesh/basis | 112 axial linear FE elements,8 radial insulation elements/2 in other layers; TRAP FIRST. No full mesh independence claim |
| Time | Steady solve; no physical timestep/horizon. Event1 not1second. Wall-clock time is recorded by execution, not yet available |
| Nonlinear/linear controls | FD Jacobian/fullSMP/preonly LU SuperLU_DIST; nlrel/nlabs1e-8, max30; ltol1e-6,max200. No tolerance relaxation |
| Numerical gates | Relative mass spread<=1e-6; whole reduced heat and section solid \|residual\|<=.01W; finite positive properties/pressure; fluid420–695K/Re<2300. Native process and scientific gates separate |
| Observations/reference | Native node/end postprocessors and source-coordinate bracketing; comparison targets and accepted CFD windows belong to separate reference/scoring evidence, never runtime source inputs |
| Limits | Known-duty conditional response; equivalent wall k, common-stack geometry, lumped extensions/caps and finite bulk-film model; no independent CFD/physical/full-energy validation |

[Actual CASE_RECORD](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/campaign/requests/5f5c854d2f3e99f4361b0810a083160dc624db04757b0576838c6b94fadd5ab5/native/native_session/source_92846f65411d0bf2/evaluations/daac06df96c69b274537401a/actual/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/campaign/requests/5f5c854d2f3e99f4361b0810a083160dc624db04757b0576838c6b94fadd5ab5/native/native_session/source_92846f65411d0bf2/evaluations/daac06df96c69b274537401a/actual/CASE_RECORD.md`

[Executed deck](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/campaign/requests/5f5c854d2f3e99f4361b0810a083160dc624db04757b0576838c6b94fadd5ab5/native/native_session/source_92846f65411d0bf2/evaluations/daac06df96c69b274537401a/actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/campaign/requests/5f5c854d2f3e99f4361b0810a083160dc624db04757b0576838c6b94fadd5ab5/native/native_session/source_92846f65411d0bf2/evaluations/daac06df96c69b274537401a/actual/input.i`

Deck SHA256: `be115a46c72ecfa2283c660d0399903224bcd09dbbb2d6def428390572fd6132`.

[Accepted completion](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/campaign/requests/5f5c854d2f3e99f4361b0810a083160dc624db04757b0576838c6b94fadd5ab5/native/native_session/source_92846f65411d0bf2/evaluations/daac06df96c69b274537401a/actual/completion.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/campaign/requests/5f5c854d2f3e99f4361b0810a083160dc624db04757b0576838c6b94fadd5ab5/native/native_session/source_92846f65411d0bf2/evaluations/daac06df96c69b274537401a/actual/completion.json`

Completion SHA256: `01138532b3052541c1177771b6a338a6149dfd326eb1ab41a7d2ef03ba40f211`.

The following three archive views refer to this actual case; they are not three independent simulations.

| Lane | Exact saved CLI source | SHA256 |
|---|---|---|
| search_00 | `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_00/as_run/salt4_hi10q/EXACT_NATIVE_COMMAND.json` | `63db6c95c2be0ad405d1e63e1a50428a5f958cb54b5ec9ba24faaab80d85a828` |
| search_01 | `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_01/as_run/salt4_hi10q/EXACT_NATIVE_COMMAND.json` | `63db6c95c2be0ad405d1e63e1a50428a5f958cb54b5ec9ba24faaab80d85a828` |
| search_02 | `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_02/as_run/salt4_hi10q/EXACT_NATIVE_COMMAND.json` | `63db6c95c2be0ad405d1e63e1a50428a5f958cb54b5ec9ba24faaab80d85a828` |

CLI routes above are displayed as actual absolute paths. All referenced sources and their original source pins are retained in GLOBAL_MODEL_LEDGERS.json; this operation does not rerun commands.
