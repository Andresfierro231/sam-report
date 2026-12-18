# Models, assumptions and actual inputs before outcomes

Original preparation headers and historical statements are preserved. Actual execution and acceptance/rejection are established by the linked completion/provenance files, not by rewriting those headers.

## search_00 / salt_1

Actual case record: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_00/as_run/salt_1/CASE_RECORD.md`

Executed input: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_00/as_run/salt_1/input.i`

Actual CLI/evidence: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_00/as_run/salt_1/EXACT_NATIVE_COMMAND.json`

# Prepared native PBPipe case: salt_1

This is a computational reduced model, not an experimental observation. **Prepared, not yet executed.** The engineering question is whether one globally trained coefficient pair transfers across nominal and heater-power cases under the source-declared cooler duty.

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
| Numerical gates | Relative mass spread<=1e-6; whole reduced heat and section solid |residual|<=.01W; finite positive properties/pressure; fluid420–695K/Re<2300. Native process and scientific gates separate |
| Observations/reference | Native node/end postprocessors and source-coordinate bracketing; comparison targets and accepted CFD windows belong to separate reference/scoring evidence, never runtime source inputs |
| Limits | Known-duty conditional response; equivalent wall k, common-stack geometry, lumped extensions/caps and finite bulk-film model; no independent CFD/physical/full-energy validation |

Declared source configuration: [SOURCE_CONFIG.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt_1/SOURCE_CONFIG.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt_1/SOURCE_CONFIG.json`

Source SHA256 `eb29d49c6c69c16e0b5463ca341f67ec85ca15342432813843686426e16638a4`. Full original baseline assumptions, numerical definitions and source caveats: [baseline case](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md).

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md`

Exact candidate input, numeric parameter values, source config, source checks and material/geometry evidence are adjacent to this case record. Execution must add its actual argv/runtime configuration/completion and separate receiving evidence. No native/parser invocation was made by preparation.


## search_00 / salt_2

Actual case record: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_00/as_run/salt_2/CASE_RECORD.md`

Executed input: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_00/as_run/salt_2/input.i`

Actual CLI/evidence: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_00/as_run/salt_2/EXACT_NATIVE_COMMAND.json`

# Prepared native PBPipe case: salt_2

This is a computational reduced model, not an experimental observation. **Prepared, not yet executed.** The engineering question is whether one globally trained coefficient pair transfers across nominal and heater-power cases under the source-declared cooler duty.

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
| Numerical gates | Relative mass spread<=1e-6; whole reduced heat and section solid |residual|<=.01W; finite positive properties/pressure; fluid420–695K/Re<2300. Native process and scientific gates separate |
| Observations/reference | Native node/end postprocessors and source-coordinate bracketing; comparison targets and accepted CFD windows belong to separate reference/scoring evidence, never runtime source inputs |
| Limits | Known-duty conditional response; equivalent wall k, common-stack geometry, lumped extensions/caps and finite bulk-film model; no independent CFD/physical/full-energy validation |

Declared source configuration: [SOURCE_CONFIG.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt_2/SOURCE_CONFIG.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt_2/SOURCE_CONFIG.json`

Source SHA256 `1cbea67e8ad290ba5acb19a90d6d588707dd265bd976f48b05c4754d9a3cef05`. Full original baseline assumptions, numerical definitions and source caveats: [baseline case](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md).

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md`

Exact candidate input, numeric parameter values, source config, source checks and material/geometry evidence are adjacent to this case record. Execution must add its actual argv/runtime configuration/completion and separate receiving evidence. No native/parser invocation was made by preparation.


## search_00 / salt_3

Actual case record: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_00/as_run/salt_3/CASE_RECORD.md`

Executed input: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_00/as_run/salt_3/input.i`

Actual CLI/evidence: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_00/as_run/salt_3/EXACT_NATIVE_COMMAND.json`

# Prepared native PBPipe case: salt_3

This is a computational reduced model, not an experimental observation. **Prepared, not yet executed.** The engineering question is whether one globally trained coefficient pair transfers across nominal and heater-power cases under the source-declared cooler duty.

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
| Numerical gates | Relative mass spread<=1e-6; whole reduced heat and section solid |residual|<=.01W; finite positive properties/pressure; fluid420–695K/Re<2300. Native process and scientific gates separate |
| Observations/reference | Native node/end postprocessors and source-coordinate bracketing; comparison targets and accepted CFD windows belong to separate reference/scoring evidence, never runtime source inputs |
| Limits | Known-duty conditional response; equivalent wall k, common-stack geometry, lumped extensions/caps and finite bulk-film model; no independent CFD/physical/full-energy validation |

Declared source configuration: [SOURCE_CONFIG.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt_3/SOURCE_CONFIG.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt_3/SOURCE_CONFIG.json`

Source SHA256 `8ab516eb2b922297f016e0a59b7779cbacd523d3dc81c49fd2a61b752157d2a7`. Full original baseline assumptions, numerical definitions and source caveats: [baseline case](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md).

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md`

Exact candidate input, numeric parameter values, source config, source checks and material/geometry evidence are adjacent to this case record. Execution must add its actual argv/runtime configuration/completion and separate receiving evidence. No native/parser invocation was made by preparation.


## search_00 / salt_4

Actual case record: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_00/as_run/salt_4/CASE_RECORD.md`

Executed input: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_00/as_run/salt_4/input.i`

Actual CLI/evidence: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_00/as_run/salt_4/EXACT_NATIVE_COMMAND.json`

# Prepared native PBPipe case: salt_4

This is a computational reduced model, not an experimental observation. **Prepared, not yet executed.** The engineering question is whether one globally trained coefficient pair transfers across nominal and heater-power cases under the source-declared cooler duty.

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
| Numerical gates | Relative mass spread<=1e-6; whole reduced heat and section solid |residual|<=.01W; finite positive properties/pressure; fluid420–695K/Re<2300. Native process and scientific gates separate |
| Observations/reference | Native node/end postprocessors and source-coordinate bracketing; comparison targets and accepted CFD windows belong to separate reference/scoring evidence, never runtime source inputs |
| Limits | Known-duty conditional response; equivalent wall k, common-stack geometry, lumped extensions/caps and finite bulk-film model; no independent CFD/physical/full-energy validation |

Declared source configuration: [SOURCE_CONFIG.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt_4/SOURCE_CONFIG.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt_4/SOURCE_CONFIG.json`

Source SHA256 `42fc9e84821c6a2c9d34892bff302e07bef1ce922312bbf02de49d9473e4fea3`. Full original baseline assumptions, numerical definitions and source caveats: [baseline case](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md).

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md`

Exact candidate input, numeric parameter values, source config, source checks and material/geometry evidence are adjacent to this case record. Execution must add its actual argv/runtime configuration/completion and separate receiving evidence. No native/parser invocation was made by preparation.


## search_00 / salt2_lo5q

Actual case record: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_00/as_run/salt2_lo5q/CASE_RECORD.md`

Executed input: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_00/as_run/salt2_lo5q/input.i`

Actual CLI/evidence: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_00/as_run/salt2_lo5q/EXACT_NATIVE_COMMAND.json`

# Prepared native PBPipe case: salt2_lo5q

This is a computational reduced model, not an experimental observation. **Prepared, not yet executed.** The engineering question is whether one globally trained coefficient pair transfers across nominal and heater-power cases under the source-declared cooler duty.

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
| Numerical gates | Relative mass spread<=1e-6; whole reduced heat and section solid |residual|<=.01W; finite positive properties/pressure; fluid420–695K/Re<2300. Native process and scientific gates separate |
| Observations/reference | Native node/end postprocessors and source-coordinate bracketing; comparison targets and accepted CFD windows belong to separate reference/scoring evidence, never runtime source inputs |
| Limits | Known-duty conditional response; equivalent wall k, common-stack geometry, lumped extensions/caps and finite bulk-film model; no independent CFD/physical/full-energy validation |

Declared source configuration: [SOURCE_CONFIG.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt2_lo5q/SOURCE_CONFIG.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt2_lo5q/SOURCE_CONFIG.json`

Source SHA256 `241c80d347f673e119bb0de9182dacc188d36c412fe6a8df44b193e8e12e09a9`. Full original baseline assumptions, numerical definitions and source caveats: [baseline case](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md).

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md`

Exact candidate input, numeric parameter values, source config, source checks and material/geometry evidence are adjacent to this case record. Execution must add its actual argv/runtime configuration/completion and separate receiving evidence. No native/parser invocation was made by preparation.


## search_00 / salt2_hi5q

Actual case record: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_00/as_run/salt2_hi5q/CASE_RECORD.md`

Executed input: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_00/as_run/salt2_hi5q/input.i`

Actual CLI/evidence: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_00/as_run/salt2_hi5q/EXACT_NATIVE_COMMAND.json`

# Prepared native PBPipe case: salt2_hi5q

This is a computational reduced model, not an experimental observation. **Prepared, not yet executed.** The engineering question is whether one globally trained coefficient pair transfers across nominal and heater-power cases under the source-declared cooler duty.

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
| Numerical gates | Relative mass spread<=1e-6; whole reduced heat and section solid |residual|<=.01W; finite positive properties/pressure; fluid420–695K/Re<2300. Native process and scientific gates separate |
| Observations/reference | Native node/end postprocessors and source-coordinate bracketing; comparison targets and accepted CFD windows belong to separate reference/scoring evidence, never runtime source inputs |
| Limits | Known-duty conditional response; equivalent wall k, common-stack geometry, lumped extensions/caps and finite bulk-film model; no independent CFD/physical/full-energy validation |

Declared source configuration: [SOURCE_CONFIG.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt2_hi5q/SOURCE_CONFIG.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt2_hi5q/SOURCE_CONFIG.json`

Source SHA256 `4b079c3eb4904a9d95039c09586326d528d09bc4317535b2cb8fe1a7efce6d88`. Full original baseline assumptions, numerical definitions and source caveats: [baseline case](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md).

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md`

Exact candidate input, numeric parameter values, source config, source checks and material/geometry evidence are adjacent to this case record. Execution must add its actual argv/runtime configuration/completion and separate receiving evidence. No native/parser invocation was made by preparation.


## search_00 / salt2_lo10q

Actual case record: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_00/as_run/salt2_lo10q/CASE_RECORD.md`

Executed input: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_00/as_run/salt2_lo10q/input.i`

Actual CLI/evidence: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_00/as_run/salt2_lo10q/EXACT_NATIVE_COMMAND.json`

# Prepared native PBPipe case: salt2_lo10q

This is a computational reduced model, not an experimental observation. **Prepared, not yet executed.** The engineering question is whether one globally trained coefficient pair transfers across nominal and heater-power cases under the source-declared cooler duty.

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
| Numerical gates | Relative mass spread<=1e-6; whole reduced heat and section solid |residual|<=.01W; finite positive properties/pressure; fluid420–695K/Re<2300. Native process and scientific gates separate |
| Observations/reference | Native node/end postprocessors and source-coordinate bracketing; comparison targets and accepted CFD windows belong to separate reference/scoring evidence, never runtime source inputs |
| Limits | Known-duty conditional response; equivalent wall k, common-stack geometry, lumped extensions/caps and finite bulk-film model; no independent CFD/physical/full-energy validation |

Declared source configuration: [SOURCE_CONFIG.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt2_lo10q/SOURCE_CONFIG.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt2_lo10q/SOURCE_CONFIG.json`

Source SHA256 `49ad48ad9bb371a78933257b1308bccd3de4390483a6e6d4c5bee64f929acabb`. Full original baseline assumptions, numerical definitions and source caveats: [baseline case](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md).

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md`

Exact candidate input, numeric parameter values, source config, source checks and material/geometry evidence are adjacent to this case record. Execution must add its actual argv/runtime configuration/completion and separate receiving evidence. No native/parser invocation was made by preparation.


## search_00 / salt2_hi10q

Actual case record: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_00/as_run/salt2_hi10q/CASE_RECORD.md`

Executed input: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_00/as_run/salt2_hi10q/input.i`

Actual CLI/evidence: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_00/as_run/salt2_hi10q/EXACT_NATIVE_COMMAND.json`

# Prepared native PBPipe case: salt2_hi10q

This is a computational reduced model, not an experimental observation. **Prepared, not yet executed.** The engineering question is whether one globally trained coefficient pair transfers across nominal and heater-power cases under the source-declared cooler duty.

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
| Numerical gates | Relative mass spread<=1e-6; whole reduced heat and section solid |residual|<=.01W; finite positive properties/pressure; fluid420–695K/Re<2300. Native process and scientific gates separate |
| Observations/reference | Native node/end postprocessors and source-coordinate bracketing; comparison targets and accepted CFD windows belong to separate reference/scoring evidence, never runtime source inputs |
| Limits | Known-duty conditional response; equivalent wall k, common-stack geometry, lumped extensions/caps and finite bulk-film model; no independent CFD/physical/full-energy validation |

Declared source configuration: [SOURCE_CONFIG.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt2_hi10q/SOURCE_CONFIG.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt2_hi10q/SOURCE_CONFIG.json`

Source SHA256 `0870a1f7726da5b4945934c51f851e5b2e809f43aa98b0f0b2195761efb600ca`. Full original baseline assumptions, numerical definitions and source caveats: [baseline case](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md).

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md`

Exact candidate input, numeric parameter values, source config, source checks and material/geometry evidence are adjacent to this case record. Execution must add its actual argv/runtime configuration/completion and separate receiving evidence. No native/parser invocation was made by preparation.


## search_00 / salt4_lo10q

Actual case record: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_00/as_run/salt4_lo10q/CASE_RECORD.md`

Executed input: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_00/as_run/salt4_lo10q/input.i`

Actual CLI/evidence: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_00/as_run/salt4_lo10q/EXACT_NATIVE_COMMAND.json`

# Prepared native PBPipe case: salt4_lo10q

This is a computational reduced model, not an experimental observation. **Prepared, not yet executed.** The engineering question is whether one globally trained coefficient pair transfers across nominal and heater-power cases under the source-declared cooler duty.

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
| Numerical gates | Relative mass spread<=1e-6; whole reduced heat and section solid |residual|<=.01W; finite positive properties/pressure; fluid420–695K/Re<2300. Native process and scientific gates separate |
| Observations/reference | Native node/end postprocessors and source-coordinate bracketing; comparison targets and accepted CFD windows belong to separate reference/scoring evidence, never runtime source inputs |
| Limits | Known-duty conditional response; equivalent wall k, common-stack geometry, lumped extensions/caps and finite bulk-film model; no independent CFD/physical/full-energy validation |

Declared source configuration: [SOURCE_CONFIG.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt4_lo10q/SOURCE_CONFIG.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt4_lo10q/SOURCE_CONFIG.json`

Source SHA256 `9586524e3ea2bf203cb5dec7446393f75f90fb737bdd0665503a6810da55f0cd`. Full original baseline assumptions, numerical definitions and source caveats: [baseline case](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md).

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md`

Exact candidate input, numeric parameter values, source config, source checks and material/geometry evidence are adjacent to this case record. Execution must add its actual argv/runtime configuration/completion and separate receiving evidence. No native/parser invocation was made by preparation.


## search_00 / salt4_hi10q

Actual case record: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_00/as_run/salt4_hi10q/CASE_RECORD.md`

Executed input: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_00/as_run/salt4_hi10q/input.i`

Actual CLI/evidence: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_00/as_run/salt4_hi10q/EXACT_NATIVE_COMMAND.json`

# Prepared native PBPipe case: salt4_hi10q

This is a computational reduced model, not an experimental observation. **Prepared, not yet executed.** The engineering question is whether one globally trained coefficient pair transfers across nominal and heater-power cases under the source-declared cooler duty.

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
| Numerical gates | Relative mass spread<=1e-6; whole reduced heat and section solid |residual|<=.01W; finite positive properties/pressure; fluid420–695K/Re<2300. Native process and scientific gates separate |
| Observations/reference | Native node/end postprocessors and source-coordinate bracketing; comparison targets and accepted CFD windows belong to separate reference/scoring evidence, never runtime source inputs |
| Limits | Known-duty conditional response; equivalent wall k, common-stack geometry, lumped extensions/caps and finite bulk-film model; no independent CFD/physical/full-energy validation |

Declared source configuration: [SOURCE_CONFIG.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt4_hi10q/SOURCE_CONFIG.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt4_hi10q/SOURCE_CONFIG.json`

Source SHA256 `4a2716ea68a670b8f55d661d8d57fb27db4fc8fe08488f0836477ab63cd013d9`. Full original baseline assumptions, numerical definitions and source caveats: [baseline case](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md).

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md`

Exact candidate input, numeric parameter values, source config, source checks and material/geometry evidence are adjacent to this case record. Execution must add its actual argv/runtime configuration/completion and separate receiving evidence. No native/parser invocation was made by preparation.


## search_01 / salt_1

Actual case record: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_01/as_run/salt_1/CASE_RECORD.md`

Executed input: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_01/as_run/salt_1/input.i`

Actual CLI/evidence: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_01/as_run/salt_1/EXACT_NATIVE_COMMAND.json`

# Prepared native PBPipe case: salt_1

This is a computational reduced model, not an experimental observation. **Prepared, not yet executed.** The engineering question is whether one globally trained coefficient pair transfers across nominal and heater-power cases under the source-declared cooler duty.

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
| Numerical gates | Relative mass spread<=1e-6; whole reduced heat and section solid |residual|<=.01W; finite positive properties/pressure; fluid420–695K/Re<2300. Native process and scientific gates separate |
| Observations/reference | Native node/end postprocessors and source-coordinate bracketing; comparison targets and accepted CFD windows belong to separate reference/scoring evidence, never runtime source inputs |
| Limits | Known-duty conditional response; equivalent wall k, common-stack geometry, lumped extensions/caps and finite bulk-film model; no independent CFD/physical/full-energy validation |

Declared source configuration: [SOURCE_CONFIG.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt_1/SOURCE_CONFIG.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt_1/SOURCE_CONFIG.json`

Source SHA256 `eb29d49c6c69c16e0b5463ca341f67ec85ca15342432813843686426e16638a4`. Full original baseline assumptions, numerical definitions and source caveats: [baseline case](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md).

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md`

Exact candidate input, numeric parameter values, source config, source checks and material/geometry evidence are adjacent to this case record. Execution must add its actual argv/runtime configuration/completion and separate receiving evidence. No native/parser invocation was made by preparation.


## search_01 / salt_2

Actual case record: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_01/as_run/salt_2/CASE_RECORD.md`

Executed input: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_01/as_run/salt_2/input.i`

Actual CLI/evidence: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_01/as_run/salt_2/EXACT_NATIVE_COMMAND.json`

# Prepared native PBPipe case: salt_2

This is a computational reduced model, not an experimental observation. **Prepared, not yet executed.** The engineering question is whether one globally trained coefficient pair transfers across nominal and heater-power cases under the source-declared cooler duty.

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
| Numerical gates | Relative mass spread<=1e-6; whole reduced heat and section solid |residual|<=.01W; finite positive properties/pressure; fluid420–695K/Re<2300. Native process and scientific gates separate |
| Observations/reference | Native node/end postprocessors and source-coordinate bracketing; comparison targets and accepted CFD windows belong to separate reference/scoring evidence, never runtime source inputs |
| Limits | Known-duty conditional response; equivalent wall k, common-stack geometry, lumped extensions/caps and finite bulk-film model; no independent CFD/physical/full-energy validation |

Declared source configuration: [SOURCE_CONFIG.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt_2/SOURCE_CONFIG.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt_2/SOURCE_CONFIG.json`

Source SHA256 `1cbea67e8ad290ba5acb19a90d6d588707dd265bd976f48b05c4754d9a3cef05`. Full original baseline assumptions, numerical definitions and source caveats: [baseline case](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md).

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md`

Exact candidate input, numeric parameter values, source config, source checks and material/geometry evidence are adjacent to this case record. Execution must add its actual argv/runtime configuration/completion and separate receiving evidence. No native/parser invocation was made by preparation.


## search_01 / salt_3

Actual case record: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_01/as_run/salt_3/CASE_RECORD.md`

Executed input: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_01/as_run/salt_3/input.i`

Actual CLI/evidence: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_01/as_run/salt_3/EXACT_NATIVE_COMMAND.json`

# Prepared native PBPipe case: salt_3

This is a computational reduced model, not an experimental observation. **Prepared, not yet executed.** The engineering question is whether one globally trained coefficient pair transfers across nominal and heater-power cases under the source-declared cooler duty.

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
| Numerical gates | Relative mass spread<=1e-6; whole reduced heat and section solid |residual|<=.01W; finite positive properties/pressure; fluid420–695K/Re<2300. Native process and scientific gates separate |
| Observations/reference | Native node/end postprocessors and source-coordinate bracketing; comparison targets and accepted CFD windows belong to separate reference/scoring evidence, never runtime source inputs |
| Limits | Known-duty conditional response; equivalent wall k, common-stack geometry, lumped extensions/caps and finite bulk-film model; no independent CFD/physical/full-energy validation |

Declared source configuration: [SOURCE_CONFIG.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt_3/SOURCE_CONFIG.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt_3/SOURCE_CONFIG.json`

Source SHA256 `8ab516eb2b922297f016e0a59b7779cbacd523d3dc81c49fd2a61b752157d2a7`. Full original baseline assumptions, numerical definitions and source caveats: [baseline case](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md).

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md`

Exact candidate input, numeric parameter values, source config, source checks and material/geometry evidence are adjacent to this case record. Execution must add its actual argv/runtime configuration/completion and separate receiving evidence. No native/parser invocation was made by preparation.


## search_01 / salt_4

Actual case record: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_01/as_run/salt_4/CASE_RECORD.md`

Executed input: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_01/as_run/salt_4/input.i`

Actual CLI/evidence: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_01/as_run/salt_4/EXACT_NATIVE_COMMAND.json`

# Prepared native PBPipe case: salt_4

This is a computational reduced model, not an experimental observation. **Prepared, not yet executed.** The engineering question is whether one globally trained coefficient pair transfers across nominal and heater-power cases under the source-declared cooler duty.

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
| Numerical gates | Relative mass spread<=1e-6; whole reduced heat and section solid |residual|<=.01W; finite positive properties/pressure; fluid420–695K/Re<2300. Native process and scientific gates separate |
| Observations/reference | Native node/end postprocessors and source-coordinate bracketing; comparison targets and accepted CFD windows belong to separate reference/scoring evidence, never runtime source inputs |
| Limits | Known-duty conditional response; equivalent wall k, common-stack geometry, lumped extensions/caps and finite bulk-film model; no independent CFD/physical/full-energy validation |

Declared source configuration: [SOURCE_CONFIG.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt_4/SOURCE_CONFIG.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt_4/SOURCE_CONFIG.json`

Source SHA256 `42fc9e84821c6a2c9d34892bff302e07bef1ce922312bbf02de49d9473e4fea3`. Full original baseline assumptions, numerical definitions and source caveats: [baseline case](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md).

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md`

Exact candidate input, numeric parameter values, source config, source checks and material/geometry evidence are adjacent to this case record. Execution must add its actual argv/runtime configuration/completion and separate receiving evidence. No native/parser invocation was made by preparation.


## search_01 / salt2_lo5q

Actual case record: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_01/as_run/salt2_lo5q/CASE_RECORD.md`

Executed input: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_01/as_run/salt2_lo5q/input.i`

Actual CLI/evidence: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_01/as_run/salt2_lo5q/EXACT_NATIVE_COMMAND.json`

# Prepared native PBPipe case: salt2_lo5q

This is a computational reduced model, not an experimental observation. **Prepared, not yet executed.** The engineering question is whether one globally trained coefficient pair transfers across nominal and heater-power cases under the source-declared cooler duty.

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
| Numerical gates | Relative mass spread<=1e-6; whole reduced heat and section solid |residual|<=.01W; finite positive properties/pressure; fluid420–695K/Re<2300. Native process and scientific gates separate |
| Observations/reference | Native node/end postprocessors and source-coordinate bracketing; comparison targets and accepted CFD windows belong to separate reference/scoring evidence, never runtime source inputs |
| Limits | Known-duty conditional response; equivalent wall k, common-stack geometry, lumped extensions/caps and finite bulk-film model; no independent CFD/physical/full-energy validation |

Declared source configuration: [SOURCE_CONFIG.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt2_lo5q/SOURCE_CONFIG.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt2_lo5q/SOURCE_CONFIG.json`

Source SHA256 `241c80d347f673e119bb0de9182dacc188d36c412fe6a8df44b193e8e12e09a9`. Full original baseline assumptions, numerical definitions and source caveats: [baseline case](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md).

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md`

Exact candidate input, numeric parameter values, source config, source checks and material/geometry evidence are adjacent to this case record. Execution must add its actual argv/runtime configuration/completion and separate receiving evidence. No native/parser invocation was made by preparation.


## search_01 / salt2_hi5q

Actual case record: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_01/as_run/salt2_hi5q/CASE_RECORD.md`

Executed input: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_01/as_run/salt2_hi5q/input.i`

Actual CLI/evidence: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_01/as_run/salt2_hi5q/EXACT_NATIVE_COMMAND.json`

# Prepared native PBPipe case: salt2_hi5q

This is a computational reduced model, not an experimental observation. **Prepared, not yet executed.** The engineering question is whether one globally trained coefficient pair transfers across nominal and heater-power cases under the source-declared cooler duty.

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
| Numerical gates | Relative mass spread<=1e-6; whole reduced heat and section solid |residual|<=.01W; finite positive properties/pressure; fluid420–695K/Re<2300. Native process and scientific gates separate |
| Observations/reference | Native node/end postprocessors and source-coordinate bracketing; comparison targets and accepted CFD windows belong to separate reference/scoring evidence, never runtime source inputs |
| Limits | Known-duty conditional response; equivalent wall k, common-stack geometry, lumped extensions/caps and finite bulk-film model; no independent CFD/physical/full-energy validation |

Declared source configuration: [SOURCE_CONFIG.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt2_hi5q/SOURCE_CONFIG.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt2_hi5q/SOURCE_CONFIG.json`

Source SHA256 `4b079c3eb4904a9d95039c09586326d528d09bc4317535b2cb8fe1a7efce6d88`. Full original baseline assumptions, numerical definitions and source caveats: [baseline case](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md).

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md`

Exact candidate input, numeric parameter values, source config, source checks and material/geometry evidence are adjacent to this case record. Execution must add its actual argv/runtime configuration/completion and separate receiving evidence. No native/parser invocation was made by preparation.


## search_01 / salt2_lo10q

Actual case record: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_01/as_run/salt2_lo10q/CASE_RECORD.md`

Executed input: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_01/as_run/salt2_lo10q/input.i`

Actual CLI/evidence: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_01/as_run/salt2_lo10q/EXACT_NATIVE_COMMAND.json`

# Prepared native PBPipe case: salt2_lo10q

This is a computational reduced model, not an experimental observation. **Prepared, not yet executed.** The engineering question is whether one globally trained coefficient pair transfers across nominal and heater-power cases under the source-declared cooler duty.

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
| Numerical gates | Relative mass spread<=1e-6; whole reduced heat and section solid |residual|<=.01W; finite positive properties/pressure; fluid420–695K/Re<2300. Native process and scientific gates separate |
| Observations/reference | Native node/end postprocessors and source-coordinate bracketing; comparison targets and accepted CFD windows belong to separate reference/scoring evidence, never runtime source inputs |
| Limits | Known-duty conditional response; equivalent wall k, common-stack geometry, lumped extensions/caps and finite bulk-film model; no independent CFD/physical/full-energy validation |

Declared source configuration: [SOURCE_CONFIG.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt2_lo10q/SOURCE_CONFIG.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt2_lo10q/SOURCE_CONFIG.json`

Source SHA256 `49ad48ad9bb371a78933257b1308bccd3de4390483a6e6d4c5bee64f929acabb`. Full original baseline assumptions, numerical definitions and source caveats: [baseline case](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md).

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md`

Exact candidate input, numeric parameter values, source config, source checks and material/geometry evidence are adjacent to this case record. Execution must add its actual argv/runtime configuration/completion and separate receiving evidence. No native/parser invocation was made by preparation.


## search_01 / salt2_hi10q

Actual case record: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_01/as_run/salt2_hi10q/CASE_RECORD.md`

Executed input: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_01/as_run/salt2_hi10q/input.i`

Actual CLI/evidence: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_01/as_run/salt2_hi10q/EXACT_NATIVE_COMMAND.json`

# Prepared native PBPipe case: salt2_hi10q

This is a computational reduced model, not an experimental observation. **Prepared, not yet executed.** The engineering question is whether one globally trained coefficient pair transfers across nominal and heater-power cases under the source-declared cooler duty.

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
| Numerical gates | Relative mass spread<=1e-6; whole reduced heat and section solid |residual|<=.01W; finite positive properties/pressure; fluid420–695K/Re<2300. Native process and scientific gates separate |
| Observations/reference | Native node/end postprocessors and source-coordinate bracketing; comparison targets and accepted CFD windows belong to separate reference/scoring evidence, never runtime source inputs |
| Limits | Known-duty conditional response; equivalent wall k, common-stack geometry, lumped extensions/caps and finite bulk-film model; no independent CFD/physical/full-energy validation |

Declared source configuration: [SOURCE_CONFIG.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt2_hi10q/SOURCE_CONFIG.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt2_hi10q/SOURCE_CONFIG.json`

Source SHA256 `0870a1f7726da5b4945934c51f851e5b2e809f43aa98b0f0b2195761efb600ca`. Full original baseline assumptions, numerical definitions and source caveats: [baseline case](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md).

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md`

Exact candidate input, numeric parameter values, source config, source checks and material/geometry evidence are adjacent to this case record. Execution must add its actual argv/runtime configuration/completion and separate receiving evidence. No native/parser invocation was made by preparation.


## search_01 / salt4_lo10q

Actual case record: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_01/as_run/salt4_lo10q/CASE_RECORD.md`

Executed input: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_01/as_run/salt4_lo10q/input.i`

Actual CLI/evidence: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_01/as_run/salt4_lo10q/EXACT_NATIVE_COMMAND.json`

# Prepared native PBPipe case: salt4_lo10q

This is a computational reduced model, not an experimental observation. **Prepared, not yet executed.** The engineering question is whether one globally trained coefficient pair transfers across nominal and heater-power cases under the source-declared cooler duty.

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
| Numerical gates | Relative mass spread<=1e-6; whole reduced heat and section solid |residual|<=.01W; finite positive properties/pressure; fluid420–695K/Re<2300. Native process and scientific gates separate |
| Observations/reference | Native node/end postprocessors and source-coordinate bracketing; comparison targets and accepted CFD windows belong to separate reference/scoring evidence, never runtime source inputs |
| Limits | Known-duty conditional response; equivalent wall k, common-stack geometry, lumped extensions/caps and finite bulk-film model; no independent CFD/physical/full-energy validation |

Declared source configuration: [SOURCE_CONFIG.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt4_lo10q/SOURCE_CONFIG.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt4_lo10q/SOURCE_CONFIG.json`

Source SHA256 `9586524e3ea2bf203cb5dec7446393f75f90fb737bdd0665503a6810da55f0cd`. Full original baseline assumptions, numerical definitions and source caveats: [baseline case](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md).

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md`

Exact candidate input, numeric parameter values, source config, source checks and material/geometry evidence are adjacent to this case record. Execution must add its actual argv/runtime configuration/completion and separate receiving evidence. No native/parser invocation was made by preparation.


## search_01 / salt4_hi10q

Actual case record: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_01/as_run/salt4_hi10q/CASE_RECORD.md`

Executed input: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_01/as_run/salt4_hi10q/input.i`

Actual CLI/evidence: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_01/as_run/salt4_hi10q/EXACT_NATIVE_COMMAND.json`

# Prepared native PBPipe case: salt4_hi10q

This is a computational reduced model, not an experimental observation. **Prepared, not yet executed.** The engineering question is whether one globally trained coefficient pair transfers across nominal and heater-power cases under the source-declared cooler duty.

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
| Numerical gates | Relative mass spread<=1e-6; whole reduced heat and section solid |residual|<=.01W; finite positive properties/pressure; fluid420–695K/Re<2300. Native process and scientific gates separate |
| Observations/reference | Native node/end postprocessors and source-coordinate bracketing; comparison targets and accepted CFD windows belong to separate reference/scoring evidence, never runtime source inputs |
| Limits | Known-duty conditional response; equivalent wall k, common-stack geometry, lumped extensions/caps and finite bulk-film model; no independent CFD/physical/full-energy validation |

Declared source configuration: [SOURCE_CONFIG.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt4_hi10q/SOURCE_CONFIG.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt4_hi10q/SOURCE_CONFIG.json`

Source SHA256 `4a2716ea68a670b8f55d661d8d57fb27db4fc8fe08488f0836477ab63cd013d9`. Full original baseline assumptions, numerical definitions and source caveats: [baseline case](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md).

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md`

Exact candidate input, numeric parameter values, source config, source checks and material/geometry evidence are adjacent to this case record. Execution must add its actual argv/runtime configuration/completion and separate receiving evidence. No native/parser invocation was made by preparation.


## search_02 / salt_1

Actual case record: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_02/as_run/salt_1/CASE_RECORD.md`

Executed input: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_02/as_run/salt_1/input.i`

Actual CLI/evidence: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_02/as_run/salt_1/EXACT_NATIVE_COMMAND.json`

# Prepared native PBPipe case: salt_1

This is a computational reduced model, not an experimental observation. **Prepared, not yet executed.** The engineering question is whether one globally trained coefficient pair transfers across nominal and heater-power cases under the source-declared cooler duty.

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
| Numerical gates | Relative mass spread<=1e-6; whole reduced heat and section solid |residual|<=.01W; finite positive properties/pressure; fluid420–695K/Re<2300. Native process and scientific gates separate |
| Observations/reference | Native node/end postprocessors and source-coordinate bracketing; comparison targets and accepted CFD windows belong to separate reference/scoring evidence, never runtime source inputs |
| Limits | Known-duty conditional response; equivalent wall k, common-stack geometry, lumped extensions/caps and finite bulk-film model; no independent CFD/physical/full-energy validation |

Declared source configuration: [SOURCE_CONFIG.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt_1/SOURCE_CONFIG.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt_1/SOURCE_CONFIG.json`

Source SHA256 `eb29d49c6c69c16e0b5463ca341f67ec85ca15342432813843686426e16638a4`. Full original baseline assumptions, numerical definitions and source caveats: [baseline case](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md).

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md`

Exact candidate input, numeric parameter values, source config, source checks and material/geometry evidence are adjacent to this case record. Execution must add its actual argv/runtime configuration/completion and separate receiving evidence. No native/parser invocation was made by preparation.


## search_02 / salt_2

Actual case record: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_02/as_run/salt_2/CASE_RECORD.md`

Executed input: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_02/as_run/salt_2/input.i`

Actual CLI/evidence: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_02/as_run/salt_2/EXACT_NATIVE_COMMAND.json`

# Prepared native PBPipe case: salt_2

This is a computational reduced model, not an experimental observation. **Prepared, not yet executed.** The engineering question is whether one globally trained coefficient pair transfers across nominal and heater-power cases under the source-declared cooler duty.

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
| Numerical gates | Relative mass spread<=1e-6; whole reduced heat and section solid |residual|<=.01W; finite positive properties/pressure; fluid420–695K/Re<2300. Native process and scientific gates separate |
| Observations/reference | Native node/end postprocessors and source-coordinate bracketing; comparison targets and accepted CFD windows belong to separate reference/scoring evidence, never runtime source inputs |
| Limits | Known-duty conditional response; equivalent wall k, common-stack geometry, lumped extensions/caps and finite bulk-film model; no independent CFD/physical/full-energy validation |

Declared source configuration: [SOURCE_CONFIG.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt_2/SOURCE_CONFIG.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt_2/SOURCE_CONFIG.json`

Source SHA256 `1cbea67e8ad290ba5acb19a90d6d588707dd265bd976f48b05c4754d9a3cef05`. Full original baseline assumptions, numerical definitions and source caveats: [baseline case](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md).

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md`

Exact candidate input, numeric parameter values, source config, source checks and material/geometry evidence are adjacent to this case record. Execution must add its actual argv/runtime configuration/completion and separate receiving evidence. No native/parser invocation was made by preparation.


## search_02 / salt_3

Actual case record: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_02/as_run/salt_3/CASE_RECORD.md`

Executed input: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_02/as_run/salt_3/input.i`

Actual CLI/evidence: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_02/as_run/salt_3/EXACT_NATIVE_COMMAND.json`

# Prepared native PBPipe case: salt_3

This is a computational reduced model, not an experimental observation. **Prepared, not yet executed.** The engineering question is whether one globally trained coefficient pair transfers across nominal and heater-power cases under the source-declared cooler duty.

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
| Numerical gates | Relative mass spread<=1e-6; whole reduced heat and section solid |residual|<=.01W; finite positive properties/pressure; fluid420–695K/Re<2300. Native process and scientific gates separate |
| Observations/reference | Native node/end postprocessors and source-coordinate bracketing; comparison targets and accepted CFD windows belong to separate reference/scoring evidence, never runtime source inputs |
| Limits | Known-duty conditional response; equivalent wall k, common-stack geometry, lumped extensions/caps and finite bulk-film model; no independent CFD/physical/full-energy validation |

Declared source configuration: [SOURCE_CONFIG.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt_3/SOURCE_CONFIG.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt_3/SOURCE_CONFIG.json`

Source SHA256 `8ab516eb2b922297f016e0a59b7779cbacd523d3dc81c49fd2a61b752157d2a7`. Full original baseline assumptions, numerical definitions and source caveats: [baseline case](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md).

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md`

Exact candidate input, numeric parameter values, source config, source checks and material/geometry evidence are adjacent to this case record. Execution must add its actual argv/runtime configuration/completion and separate receiving evidence. No native/parser invocation was made by preparation.


## search_02 / salt_4

Actual case record: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_02/as_run/salt_4/CASE_RECORD.md`

Executed input: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_02/as_run/salt_4/input.i`

Actual CLI/evidence: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_02/as_run/salt_4/EXACT_NATIVE_COMMAND.json`

# Prepared native PBPipe case: salt_4

This is a computational reduced model, not an experimental observation. **Prepared, not yet executed.** The engineering question is whether one globally trained coefficient pair transfers across nominal and heater-power cases under the source-declared cooler duty.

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
| Numerical gates | Relative mass spread<=1e-6; whole reduced heat and section solid |residual|<=.01W; finite positive properties/pressure; fluid420–695K/Re<2300. Native process and scientific gates separate |
| Observations/reference | Native node/end postprocessors and source-coordinate bracketing; comparison targets and accepted CFD windows belong to separate reference/scoring evidence, never runtime source inputs |
| Limits | Known-duty conditional response; equivalent wall k, common-stack geometry, lumped extensions/caps and finite bulk-film model; no independent CFD/physical/full-energy validation |

Declared source configuration: [SOURCE_CONFIG.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt_4/SOURCE_CONFIG.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt_4/SOURCE_CONFIG.json`

Source SHA256 `42fc9e84821c6a2c9d34892bff302e07bef1ce922312bbf02de49d9473e4fea3`. Full original baseline assumptions, numerical definitions and source caveats: [baseline case](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md).

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md`

Exact candidate input, numeric parameter values, source config, source checks and material/geometry evidence are adjacent to this case record. Execution must add its actual argv/runtime configuration/completion and separate receiving evidence. No native/parser invocation was made by preparation.


## search_02 / salt2_lo5q

Actual case record: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_02/as_run/salt2_lo5q/CASE_RECORD.md`

Executed input: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_02/as_run/salt2_lo5q/input.i`

Actual CLI/evidence: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_02/as_run/salt2_lo5q/EXACT_NATIVE_COMMAND.json`

# Prepared native PBPipe case: salt2_lo5q

This is a computational reduced model, not an experimental observation. **Prepared, not yet executed.** The engineering question is whether one globally trained coefficient pair transfers across nominal and heater-power cases under the source-declared cooler duty.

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
| Numerical gates | Relative mass spread<=1e-6; whole reduced heat and section solid |residual|<=.01W; finite positive properties/pressure; fluid420–695K/Re<2300. Native process and scientific gates separate |
| Observations/reference | Native node/end postprocessors and source-coordinate bracketing; comparison targets and accepted CFD windows belong to separate reference/scoring evidence, never runtime source inputs |
| Limits | Known-duty conditional response; equivalent wall k, common-stack geometry, lumped extensions/caps and finite bulk-film model; no independent CFD/physical/full-energy validation |

Declared source configuration: [SOURCE_CONFIG.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt2_lo5q/SOURCE_CONFIG.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt2_lo5q/SOURCE_CONFIG.json`

Source SHA256 `241c80d347f673e119bb0de9182dacc188d36c412fe6a8df44b193e8e12e09a9`. Full original baseline assumptions, numerical definitions and source caveats: [baseline case](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md).

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md`

Exact candidate input, numeric parameter values, source config, source checks and material/geometry evidence are adjacent to this case record. Execution must add its actual argv/runtime configuration/completion and separate receiving evidence. No native/parser invocation was made by preparation.


## search_02 / salt2_hi5q

Actual case record: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_02/as_run/salt2_hi5q/CASE_RECORD.md`

Executed input: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_02/as_run/salt2_hi5q/input.i`

Actual CLI/evidence: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_02/as_run/salt2_hi5q/EXACT_NATIVE_COMMAND.json`

# Prepared native PBPipe case: salt2_hi5q

This is a computational reduced model, not an experimental observation. **Prepared, not yet executed.** The engineering question is whether one globally trained coefficient pair transfers across nominal and heater-power cases under the source-declared cooler duty.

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
| Numerical gates | Relative mass spread<=1e-6; whole reduced heat and section solid |residual|<=.01W; finite positive properties/pressure; fluid420–695K/Re<2300. Native process and scientific gates separate |
| Observations/reference | Native node/end postprocessors and source-coordinate bracketing; comparison targets and accepted CFD windows belong to separate reference/scoring evidence, never runtime source inputs |
| Limits | Known-duty conditional response; equivalent wall k, common-stack geometry, lumped extensions/caps and finite bulk-film model; no independent CFD/physical/full-energy validation |

Declared source configuration: [SOURCE_CONFIG.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt2_hi5q/SOURCE_CONFIG.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt2_hi5q/SOURCE_CONFIG.json`

Source SHA256 `4b079c3eb4904a9d95039c09586326d528d09bc4317535b2cb8fe1a7efce6d88`. Full original baseline assumptions, numerical definitions and source caveats: [baseline case](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md).

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md`

Exact candidate input, numeric parameter values, source config, source checks and material/geometry evidence are adjacent to this case record. Execution must add its actual argv/runtime configuration/completion and separate receiving evidence. No native/parser invocation was made by preparation.


## search_02 / salt2_lo10q

Actual case record: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_02/as_run/salt2_lo10q/CASE_RECORD.md`

Executed input: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_02/as_run/salt2_lo10q/input.i`

Actual CLI/evidence: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_02/as_run/salt2_lo10q/EXACT_NATIVE_COMMAND.json`

# Prepared native PBPipe case: salt2_lo10q

This is a computational reduced model, not an experimental observation. **Prepared, not yet executed.** The engineering question is whether one globally trained coefficient pair transfers across nominal and heater-power cases under the source-declared cooler duty.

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
| Numerical gates | Relative mass spread<=1e-6; whole reduced heat and section solid |residual|<=.01W; finite positive properties/pressure; fluid420–695K/Re<2300. Native process and scientific gates separate |
| Observations/reference | Native node/end postprocessors and source-coordinate bracketing; comparison targets and accepted CFD windows belong to separate reference/scoring evidence, never runtime source inputs |
| Limits | Known-duty conditional response; equivalent wall k, common-stack geometry, lumped extensions/caps and finite bulk-film model; no independent CFD/physical/full-energy validation |

Declared source configuration: [SOURCE_CONFIG.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt2_lo10q/SOURCE_CONFIG.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt2_lo10q/SOURCE_CONFIG.json`

Source SHA256 `49ad48ad9bb371a78933257b1308bccd3de4390483a6e6d4c5bee64f929acabb`. Full original baseline assumptions, numerical definitions and source caveats: [baseline case](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md).

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md`

Exact candidate input, numeric parameter values, source config, source checks and material/geometry evidence are adjacent to this case record. Execution must add its actual argv/runtime configuration/completion and separate receiving evidence. No native/parser invocation was made by preparation.


## search_02 / salt2_hi10q

Actual case record: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_02/as_run/salt2_hi10q/CASE_RECORD.md`

Executed input: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_02/as_run/salt2_hi10q/input.i`

Actual CLI/evidence: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_02/as_run/salt2_hi10q/EXACT_NATIVE_COMMAND.json`

# Prepared native PBPipe case: salt2_hi10q

This is a computational reduced model, not an experimental observation. **Prepared, not yet executed.** The engineering question is whether one globally trained coefficient pair transfers across nominal and heater-power cases under the source-declared cooler duty.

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
| Numerical gates | Relative mass spread<=1e-6; whole reduced heat and section solid |residual|<=.01W; finite positive properties/pressure; fluid420–695K/Re<2300. Native process and scientific gates separate |
| Observations/reference | Native node/end postprocessors and source-coordinate bracketing; comparison targets and accepted CFD windows belong to separate reference/scoring evidence, never runtime source inputs |
| Limits | Known-duty conditional response; equivalent wall k, common-stack geometry, lumped extensions/caps and finite bulk-film model; no independent CFD/physical/full-energy validation |

Declared source configuration: [SOURCE_CONFIG.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt2_hi10q/SOURCE_CONFIG.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt2_hi10q/SOURCE_CONFIG.json`

Source SHA256 `0870a1f7726da5b4945934c51f851e5b2e809f43aa98b0f0b2195761efb600ca`. Full original baseline assumptions, numerical definitions and source caveats: [baseline case](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md).

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md`

Exact candidate input, numeric parameter values, source config, source checks and material/geometry evidence are adjacent to this case record. Execution must add its actual argv/runtime configuration/completion and separate receiving evidence. No native/parser invocation was made by preparation.


## search_02 / salt4_lo10q

Actual case record: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_02/as_run/salt4_lo10q/CASE_RECORD.md`

Executed input: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_02/as_run/salt4_lo10q/input.i`

Actual CLI/evidence: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_02/as_run/salt4_lo10q/EXACT_NATIVE_COMMAND.json`

# Prepared native PBPipe case: salt4_lo10q

This is a computational reduced model, not an experimental observation. **Prepared, not yet executed.** The engineering question is whether one globally trained coefficient pair transfers across nominal and heater-power cases under the source-declared cooler duty.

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
| Numerical gates | Relative mass spread<=1e-6; whole reduced heat and section solid |residual|<=.01W; finite positive properties/pressure; fluid420–695K/Re<2300. Native process and scientific gates separate |
| Observations/reference | Native node/end postprocessors and source-coordinate bracketing; comparison targets and accepted CFD windows belong to separate reference/scoring evidence, never runtime source inputs |
| Limits | Known-duty conditional response; equivalent wall k, common-stack geometry, lumped extensions/caps and finite bulk-film model; no independent CFD/physical/full-energy validation |

Declared source configuration: [SOURCE_CONFIG.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt4_lo10q/SOURCE_CONFIG.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt4_lo10q/SOURCE_CONFIG.json`

Source SHA256 `9586524e3ea2bf203cb5dec7446393f75f90fb737bdd0665503a6810da55f0cd`. Full original baseline assumptions, numerical definitions and source caveats: [baseline case](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md).

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md`

Exact candidate input, numeric parameter values, source config, source checks and material/geometry evidence are adjacent to this case record. Execution must add its actual argv/runtime configuration/completion and separate receiving evidence. No native/parser invocation was made by preparation.


## search_02 / salt4_hi10q

Actual case record: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_02/as_run/salt4_hi10q/CASE_RECORD.md`

Executed input: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_02/as_run/salt4_hi10q/input.i`

Actual CLI/evidence: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/search_02/as_run/salt4_hi10q/EXACT_NATIVE_COMMAND.json`

# Prepared native PBPipe case: salt4_hi10q

This is a computational reduced model, not an experimental observation. **Prepared, not yet executed.** The engineering question is whether one globally trained coefficient pair transfers across nominal and heater-power cases under the source-declared cooler duty.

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
| Numerical gates | Relative mass spread<=1e-6; whole reduced heat and section solid |residual|<=.01W; finite positive properties/pressure; fluid420–695K/Re<2300. Native process and scientific gates separate |
| Observations/reference | Native node/end postprocessors and source-coordinate bracketing; comparison targets and accepted CFD windows belong to separate reference/scoring evidence, never runtime source inputs |
| Limits | Known-duty conditional response; equivalent wall k, common-stack geometry, lumped extensions/caps and finite bulk-film model; no independent CFD/physical/full-energy validation |

Declared source configuration: [SOURCE_CONFIG.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt4_hi10q/SOURCE_CONFIG.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/sources/salt4_hi10q/SOURCE_CONFIG.json`

Source SHA256 `4a2716ea68a670b8f55d661d8d57fb27db4fc8fe08488f0836477ab63cd013d9`. Full original baseline assumptions, numerical definitions and source caveats: [baseline case](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md).

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/CASE_RECORD.md`

Exact candidate input, numeric parameter values, source config, source checks and material/geometry evidence are adjacent to this case record. Execution must add its actual argv/runtime configuration/completion and separate receiving evidence. No native/parser invocation was made by preparation.

