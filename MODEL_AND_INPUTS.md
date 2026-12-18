# Actual SAM model and inputs

This companion preserves the SECONDARY legacy case/model/BC/input definitions before interpreting its results. Primary search_00/01/02 source identities are separate in contracts/SAM_SUPPORT_LOCK_GUIDANCE.json; these legacy copies are not substituted by coefficient equality. Read the main paper’s common table and every relevant case table first. The retained model is known-duty conditional; selected switches, documentation and assembled-term evidence remain distinct.



The following common table, ten case-specific tables and archived standalone inputs define the cases used throughout this report. All numerical comparisons later in the report are conditional on these definitions. The archived records retain their original preparation headers; actual command, completion and canonical receiving records establish subsequent execution. The archived omission statements below are declared model assumptions, not independent proof of the historical assembled axial terms. The selected fluid_conduction=false and dim_wall=1 switches, newer documented interface and remaining build-evidence limits are distinguished in the axial-interface section.

| Category | Actual model and evidence limits |
|---|---|
| Question/status | Computational known-duty conditional response of a reduced native SAM model; no experimental validation. |
| Unknowns/form | Steady 1D pressure [Pa], axial velocity [m/s], fluid temperature [K] and radial layered solid temperatures [K]. Closed main path, gravity, acceleration, distributed friction, wall film and radial conduction. |
| Geometry | 32 fluid sections / 28 cylindrical wall models; 3.724029526945976 m hydraulic path. Source rigid frame permutation CFD (x,y,z) to SAM (z,x,y), including gravity. Exact section geometry and stack tables below. |
| Retained/omitted | Temperature-dependent fluid properties; solid heat generation, prescribed fluid cooling, exterior convection and nonlinear radiation, four cap sinks. Selected fluid_conduction=false and dim_wall=1; independent branch thermal dynamics omitted. Exact compiled axial solid connectivity/assembly remains unqualified; see the axial-interface section below. Full CFD enthalpy/pressure-work equivalence unqualified. |
| Material domain | Fluid 420–695 K, positive finite properties and pressure; laminar Re<2300. Source solid laws and geometry-equivalent conductivity factors below are assumptions, not independently measured material properties. |
| Boundaries/initialization | Case-dependent heater/test powers, ambient, convection, emissivity and supplied cooler duty. Initial T is case-specific (Salt1 440 K; Salt3 459 K), u=0.02 m/s, reference p=101000 Pa. No imposed target circulation or outlet temperature. |
| Fixed/estimated | Geometry, source laws, heater/cooler duty and ambient fixed from case sources. Global beta=0.4214328637393796 in [0,1] and eta=1.7748101693393585 in [1,4] fitted, then frozen. No statistical intervals. |
| Discretization | 112 axial linear finite elements, 8 radial elements in insulation and 2 in each other layer; TRAP FIRST. No basis reduction or general mesh-independence claim. |
| Time | Native Steady execution: no requested or accepted physical timestep or transient horizon. Output event 1 is not one second. CFD checkpoint seconds describe another solver’s stored state; elapsed_s is execution wall time. |
| Solvers | Finite-difference Jacobian, full SMP preconditioning, preonly LU/SuperLU_DIST; nonlinear relative/absolute tolerances 1e-8, max 30; linear tolerance 1e-6, max 200. Exact installed build pointers/CLI in each case. |
| Gates | Relative mass spread <=1e-6, global reduced heat and section solid residual <=0.01 W; fluid domain and Re plus positive pressure/properties. Native process/finality/cleanup evidence is separate from numerical gates. |
| Outputs/reference | Supported flow and fluid-temperature operators; local heat/pressure diagnostics separate from fitted targets. Instantaneous CFD native heat.q re-evaluation is not a time mean, literal stored wallHeatFlux, or exterior heat loss. |
| Input/evidence | inputs/as_run/<case>/ contains exact input.i, case/source/configuration/translation, command and completion copies. inputs/training and inputs/testing contain later portable masks; no reconstruction rerun claimed. |
| Limits | Original wall-fidelity, physical/reference and full conservative equivalence flags remain unqualified. No probability-based prediction interval or independent cooler prediction. |

Complete paired CFD and original SAM case routes: [case_table_before_results](sources/case_table_before_results.md) (source S005).

### salt_1: nominal training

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
| Numerical gates | Relative mass spread<=1e-6; whole reduced heat and section solid abs(residual)<=.01W; finite positive properties/pressure; fluid420–695K/Re<2300. Native process and scientific gates separate |
| Observations/reference | Native node/end postprocessors and source-coordinate bracketing; comparison targets and accepted CFD windows belong to separate reference/scoring evidence, never runtime source inputs |
| Limits | Known-duty conditional response; equivalent wall k, common-stack geometry, lumped extensions/caps and finite bulk-film model; no independent CFD/physical/full-energy validation |

Actual standalone [input](inputs/as_run/salt_1/input.i), original [case record](inputs/as_run/salt_1/CASE_RECORD.md), [native command](inputs/as_run/salt_1/EXACT_NATIVE_COMMAND.json), [completion](inputs/as_run/salt_1/completion.json), and portable [mask](inputs/training/salt_1.i). All original absolute paths and SHA256 identities appear in SOURCE_INDEX.json. Preparation wording above is preserved history; it is not a statement that execution is pending.

### salt_2: nominal training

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
| Numerical gates | Relative mass spread<=1e-6; whole reduced heat and section solid abs(residual)<=.01W; finite positive properties/pressure; fluid420–695K/Re<2300. Native process and scientific gates separate |
| Observations/reference | Native node/end postprocessors and source-coordinate bracketing; comparison targets and accepted CFD windows belong to separate reference/scoring evidence, never runtime source inputs |
| Limits | Known-duty conditional response; equivalent wall k, common-stack geometry, lumped extensions/caps and finite bulk-film model; no independent CFD/physical/full-energy validation |

Actual standalone [input](inputs/as_run/salt_2/input.i), original [case record](inputs/as_run/salt_2/CASE_RECORD.md), [native command](inputs/as_run/salt_2/EXACT_NATIVE_COMMAND.json), [completion](inputs/as_run/salt_2/completion.json), and portable [mask](inputs/training/salt_2.i). All original absolute paths and SHA256 identities appear in SOURCE_INDEX.json. Preparation wording above is preserved history; it is not a statement that execution is pending.

### salt_3: nominal training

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
| Numerical gates | Relative mass spread<=1e-6; whole reduced heat and section solid abs(residual)<=.01W; finite positive properties/pressure; fluid420–695K/Re<2300. Native process and scientific gates separate |
| Observations/reference | Native node/end postprocessors and source-coordinate bracketing; comparison targets and accepted CFD windows belong to separate reference/scoring evidence, never runtime source inputs |
| Limits | Known-duty conditional response; equivalent wall k, common-stack geometry, lumped extensions/caps and finite bulk-film model; no independent CFD/physical/full-energy validation |

Actual standalone [input](inputs/as_run/salt_3/input.i), original [case record](inputs/as_run/salt_3/CASE_RECORD.md), [native command](inputs/as_run/salt_3/EXACT_NATIVE_COMMAND.json), [completion](inputs/as_run/salt_3/completion.json), and portable [mask](inputs/training/salt_3.i). All original absolute paths and SHA256 identities appear in SOURCE_INDEX.json. Preparation wording above is preserved history; it is not a statement that execution is pending.

### salt_4: nominal training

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
| Numerical gates | Relative mass spread<=1e-6; whole reduced heat and section solid abs(residual)<=.01W; finite positive properties/pressure; fluid420–695K/Re<2300. Native process and scientific gates separate |
| Observations/reference | Native node/end postprocessors and source-coordinate bracketing; comparison targets and accepted CFD windows belong to separate reference/scoring evidence, never runtime source inputs |
| Limits | Known-duty conditional response; equivalent wall k, common-stack geometry, lumped extensions/caps and finite bulk-film model; no independent CFD/physical/full-energy validation |

Actual standalone [input](inputs/as_run/salt_4/input.i), original [case record](inputs/as_run/salt_4/CASE_RECORD.md), [native command](inputs/as_run/salt_4/EXACT_NATIVE_COMMAND.json), [completion](inputs/as_run/salt_4/completion.json), and portable [mask](inputs/training/salt_4.i). All original absolute paths and SHA256 identities appear in SOURCE_INDEX.json. Preparation wording above is preserved history; it is not a statement that execution is pending.

### salt2_lo5q: previously exposed retrospective test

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
| Numerical gates | Relative mass spread<=1e-6; whole reduced heat and section solid abs(residual)<=.01W; finite positive properties/pressure; fluid420–695K/Re<2300. Native process and scientific gates separate |
| Observations/reference | Native node/end postprocessors and source-coordinate bracketing; comparison targets and accepted CFD windows belong to separate reference/scoring evidence, never runtime source inputs |
| Limits | Known-duty conditional response; equivalent wall k, common-stack geometry, lumped extensions/caps and finite bulk-film model; no independent CFD/physical/full-energy validation |

Actual standalone [input](inputs/as_run/salt2_lo5q/input.i), original [case record](inputs/as_run/salt2_lo5q/CASE_RECORD.md), [native command](inputs/as_run/salt2_lo5q/EXACT_NATIVE_COMMAND.json), [completion](inputs/as_run/salt2_lo5q/completion.json), and portable [mask](inputs/testing/salt2_lo5q.i). All original absolute paths and SHA256 identities appear in SOURCE_INDEX.json. Preparation wording above is preserved history; it is not a statement that execution is pending.

### salt2_hi5q: previously exposed retrospective test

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
| Numerical gates | Relative mass spread<=1e-6; whole reduced heat and section solid abs(residual)<=.01W; finite positive properties/pressure; fluid420–695K/Re<2300. Native process and scientific gates separate |
| Observations/reference | Native node/end postprocessors and source-coordinate bracketing; comparison targets and accepted CFD windows belong to separate reference/scoring evidence, never runtime source inputs |
| Limits | Known-duty conditional response; equivalent wall k, common-stack geometry, lumped extensions/caps and finite bulk-film model; no independent CFD/physical/full-energy validation |

Actual standalone [input](inputs/as_run/salt2_hi5q/input.i), original [case record](inputs/as_run/salt2_hi5q/CASE_RECORD.md), [native command](inputs/as_run/salt2_hi5q/EXACT_NATIVE_COMMAND.json), [completion](inputs/as_run/salt2_hi5q/completion.json), and portable [mask](inputs/testing/salt2_hi5q.i). All original absolute paths and SHA256 identities appear in SOURCE_INDEX.json. Preparation wording above is preserved history; it is not a statement that execution is pending.

### salt2_lo10q: previously exposed retrospective test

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
| Numerical gates | Relative mass spread<=1e-6; whole reduced heat and section solid abs(residual)<=.01W; finite positive properties/pressure; fluid420–695K/Re<2300. Native process and scientific gates separate |
| Observations/reference | Native node/end postprocessors and source-coordinate bracketing; comparison targets and accepted CFD windows belong to separate reference/scoring evidence, never runtime source inputs |
| Limits | Known-duty conditional response; equivalent wall k, common-stack geometry, lumped extensions/caps and finite bulk-film model; no independent CFD/physical/full-energy validation |

Actual standalone [input](inputs/as_run/salt2_lo10q/input.i), original [case record](inputs/as_run/salt2_lo10q/CASE_RECORD.md), [native command](inputs/as_run/salt2_lo10q/EXACT_NATIVE_COMMAND.json), [completion](inputs/as_run/salt2_lo10q/completion.json), and portable [mask](inputs/testing/salt2_lo10q.i). All original absolute paths and SHA256 identities appear in SOURCE_INDEX.json. Preparation wording above is preserved history; it is not a statement that execution is pending.

### salt2_hi10q: previously exposed retrospective test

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
| Numerical gates | Relative mass spread<=1e-6; whole reduced heat and section solid abs(residual)<=.01W; finite positive properties/pressure; fluid420–695K/Re<2300. Native process and scientific gates separate |
| Observations/reference | Native node/end postprocessors and source-coordinate bracketing; comparison targets and accepted CFD windows belong to separate reference/scoring evidence, never runtime source inputs |
| Limits | Known-duty conditional response; equivalent wall k, common-stack geometry, lumped extensions/caps and finite bulk-film model; no independent CFD/physical/full-energy validation |

Actual standalone [input](inputs/as_run/salt2_hi10q/input.i), original [case record](inputs/as_run/salt2_hi10q/CASE_RECORD.md), [native command](inputs/as_run/salt2_hi10q/EXACT_NATIVE_COMMAND.json), [completion](inputs/as_run/salt2_hi10q/completion.json), and portable [mask](inputs/testing/salt2_hi10q.i). All original absolute paths and SHA256 identities appear in SOURCE_INDEX.json. Preparation wording above is preserved history; it is not a statement that execution is pending.

### salt4_lo10q: previously exposed retrospective test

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
| Numerical gates | Relative mass spread<=1e-6; whole reduced heat and section solid abs(residual)<=.01W; finite positive properties/pressure; fluid420–695K/Re<2300. Native process and scientific gates separate |
| Observations/reference | Native node/end postprocessors and source-coordinate bracketing; comparison targets and accepted CFD windows belong to separate reference/scoring evidence, never runtime source inputs |
| Limits | Known-duty conditional response; equivalent wall k, common-stack geometry, lumped extensions/caps and finite bulk-film model; no independent CFD/physical/full-energy validation |

Actual standalone [input](inputs/as_run/salt4_lo10q/input.i), original [case record](inputs/as_run/salt4_lo10q/CASE_RECORD.md), [native command](inputs/as_run/salt4_lo10q/EXACT_NATIVE_COMMAND.json), [completion](inputs/as_run/salt4_lo10q/completion.json), and portable [mask](inputs/testing/salt4_lo10q.i). All original absolute paths and SHA256 identities appear in SOURCE_INDEX.json. Preparation wording above is preserved history; it is not a statement that execution is pending.

### salt4_hi10q: previously exposed retrospective test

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
| Numerical gates | Relative mass spread<=1e-6; whole reduced heat and section solid abs(residual)<=.01W; finite positive properties/pressure; fluid420–695K/Re<2300. Native process and scientific gates separate |
| Observations/reference | Native node/end postprocessors and source-coordinate bracketing; comparison targets and accepted CFD windows belong to separate reference/scoring evidence, never runtime source inputs |
| Limits | Known-duty conditional response; equivalent wall k, common-stack geometry, lumped extensions/caps and finite bulk-film model; no independent CFD/physical/full-energy validation |

Actual standalone [input](inputs/as_run/salt4_hi10q/input.i), original [case record](inputs/as_run/salt4_hi10q/CASE_RECORD.md), [native command](inputs/as_run/salt4_hi10q/EXACT_NATIVE_COMMAND.json), [completion](inputs/as_run/salt4_hi10q/completion.json), and portable [mask](inputs/testing/salt4_hi10q.i). All original absolute paths and SHA256 identities appear in SOURCE_INDEX.json. Preparation wording above is preserved history; it is not a statement that execution is pending.


## Governing equations, dimensions, material laws and worked input

These are explained in REPORT.md before its result sections. Exact standalone inputs, native command/config/completion and all geometry/material/source files are in inputs/as_run/<case>/. Portable masks are in inputs/training/ and inputs/testing/ and include inputs/sam_base.i followed by inputs/model_coefficients.i. SOURCE_INDEX.json pins every original source and compact copy. No future template replaces an actual executed deck.
