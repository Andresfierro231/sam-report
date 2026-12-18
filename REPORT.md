# Thermal and hydraulic assessment of a retained SAM model against ten TAMU CFD cases

## Abstract

A reduced pipe-network model must reproduce circulation and temperature while representing the paths that carry heat into and out of a natural-circulation loop. This working paper identifies three separately labelled terminal-search comparisons as primary and retains the legacy comparison as secondary context, across four nominal CFD training cases and all six previously exposed heater-power tests. It explains the actual input, thermal and hydraulic closures, regional observations and numerical acceptance separately from physical validation. Existing quantitative comparisons are retained, and missing matched pressure, wall-temperature and path-budget evidence is assigned to explicit analysis tasks. Cooler duty remains a supplied boundary condition. No new native solve, observer or parameter fit is performed by this manuscript integration.

## Introduction: SAM and the question addressed here

The System Analysis Module (SAM), developed at Argonne National Laboratory, is a system-analysis code for advanced non-light-water reactors. Its scope includes rapid whole-plant transient analysis, pipe networks and coupled fluid/solid components. SAM uses MOOSE with libMesh and PETSc for its computational framework, finite-element infrastructure and algebraic solvers. These capabilities make a pipe-and-wall representation available for engineering studies, but they do not establish the accuracy of a particular loop reduction. [SAM program description](https://www.anl.gov/nse/system-analysis-module).

The SAM User’s Guide describes component inputs, heat structures and example problems. It documents the fluid axial-conduction switch and distinguishes one-dimensional heat structures from two-dimensional wall meshes. Those descriptions help interpret a model deck; they do not certify the operator assembled by an older installed executable. This study therefore separates selected inputs, documented interface intent and available historical build evidence. [SAM User’s Guide, April 2025, Sections 4.4.1–4.4.3](https://publications.anl.gov/anlpubs/2025/05/196122.pdf).

Natural circulation couples the temperature field to buoyancy and hydraulic resistance. Heating changes fluid density, the resulting buoyancy drives flow, and the flow redistributes thermal energy. Wall conduction, exterior convection, radiation and exposed ends determine how much of the specified heating reaches the fluid or escapes to ambient. Agreement in net power or mass circulation can therefore coexist with errors in local temperatures and heat-transfer paths. The comparison must inspect these mechanisms separately.

The engineering question is whether one fixed pair of fitted thermal and hydraulic coefficients gives useful agreement across changes in heating under the supplied cooler duties. The retained model solves pressure, velocity, bulk fluid temperature and radial wall temperatures. Geometry, source properties and boundary inputs are fixed; the cap-transport attenuation and distributed-friction multiplier were calibrated and then frozen. Their numerical values are identified in the case record below, before any result.

The main comparison contains Salt1–Salt4 for training and all six retrospective tests: Salt2 at −5%, +5%, −10% and +10% heater power, and Salt4 at −10% and +10%. Prior exposure prevents a blind-validation interpretation. Computational agreement with these CFD observations is also distinct from validation against experiments or transfer to ACU/VCU facilities. The paper reports existing discrepancies in their native units and uses evidence status where a defensible performance tolerance is unavailable.

The resulting argument proceeds from actual cases and inputs to governing balances and heat paths, then to flow/temperature discrepancies, regional heat-transfer differences and native pressure diagnostics. The final analysis ledger identifies the work still required for matched physical-section budgets, pressure assessment and thermal-profile grades. This ledger keeps the paper actionable while preserving the retained baseline and scientific owner’s release authority.

## Selected primary and legacy source lanes

[MainSAM’s source-lane guidance](contracts/SAM_SUPPORT_LOCK_GUIDANCE.json) selects search_00, search_01 and search_02 as PRIMARY terminal-campaign comparisons. Each keeps its own exact input, command, completion, freeze and received-result ancestry. The legacy frozen ten-case report is a separately labelled secondary reproduction and diagnostic context. A shared coefficient point, byte-identical deck or alias does not by itself establish execution or observation equivalence.

The three primary labels identify optimizer policies (A/B/C) applied to the same declared SAM model and coefficient definitions, as specified in the [controlling method protocol](accepted/method/PROTOCOL.md). They are not three alternative heat-transfer or friction-factor model forms. The [separate master model-form comparison](accepted/method/ALL_TEN_SHARED_OBSERVABLE_COMPARISON.md) retains its own sources and limits; this optimizer comparison does not complete the requested P6/localized comparison or certify compiled native equation bodies.

| Source lane | Paper role | Required identity and counting |
|---|---|---|
| search_00 | PRIMARY terminal comparison | Exact search_00 freeze and all-ten input/command/completion bindings; retain label. |
| search_01 | PRIMARY terminal comparison | Exact search_01 freeze and all-ten input/command/completion bindings; retain label. |
| search_02 | PRIMARY terminal comparison | Exact search_02 freeze and all-ten input/command/completion bindings; retain label. |
| Shared retrospective assessment | One six-case execution associated with the three exact freezes | Count once through the accepted deduplication receipt, not as three independent six-case tests. |
| legacy_frozen_ten_case_report | SECONDARY reproduction and existing diagnostic context | Retain its own source/receiver/run identity; not a terminal-lane substitute. |

The [accepted terminal assessment receipt](contracts/PRIMARY_FINAL_ASSESSMENT_RECEIPT.json) binds all three exact training freezes to the shared six-case execution. This ancestry is the basis for the single execution count; coefficient equality is not the basis. No test-error winner is selected, and all six cases remain retrospective.

The original observation contract is eighteen training rows (four flow and fourteen fluid temperatures) and eighteen retrospective rows (six flow and twelve temperatures). Wall temperatures, heat paths and pressure remain diagnostic. Physical32 mapping remains NULL. The quantitative legacy tables and issued legacy heat figure below retain that lane label; they are not relabelled terminal results. Lane-specific primary scalar tables below now transcribe accepted immutable outputs with their exact receiver/source bindings; no new observer or scoring is performed by the paper workflow.

The [thermal-profile completion](contracts/THERMAL_READINESS_COMPLETION.json) receives source readiness only, with the [typed thermal-support catalog](contracts/THERMAL_SUPPORT.json). It does not receive endpoint/profile values, admit observations, grade predictions or qualify physical equivalence. Typed NULL endpoint receiving and mixed-radius limits remain explicit; that source-readiness packet alone selects no score or native runtime. The accepted original scalar comparison below is distinct from pending endpoint/profile receiving.

## Legacy case and input contract before results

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

### Received observation definitions and scientific lanes

The coordinator’s [source-definition freeze](contracts/CONTRACT_FREEZE_RECEIPT.json), [case matrix](contracts/CASE_MATRIX.json) and [observation contract](contracts/CASE_AND_OBSERVATIONS.md) freeze all ten case identities, exact provenance and existing observation definitions. The status is SOURCE_DEFINITIONS_FROZEN_REVIEW_PENDING. That source-definition freeze alone did not select a scientific lane, admit observations or authorize scoring. MainSAM subsequently selected the existing source lanes described above; the source-only guidance selected no new observation or native runtime; accepted scalar postprocessing is documented below. Original candidate headers in the copied packet remain preserved under the coordinator’s freeze notice.

The quantitative tables in this paper retain the legacy frozen comparison. Three later terminal-winner input lanes remain separately identified in the matrix; they are not merged with the legacy decks merely because a coefficient point is shared. The original training contract contains four flow and fourteen fluid-temperature rows, while the separate later common comparison uses four flows and five temperatures. All six retrospective cases retain six flows and twelve temperatures. Those row sets and their objectives are not interchangeable.

The following received operator/window definitions explain the support before any reported errors. Typed missing windows remain NULL rather than assumed steady averages.

| Cases | Flow reference | Fluid-temperature reference and time support |
|---|---|---|
| salt_1 | Original terminal-window mass reference; 7284–7884 s | TP4/TP5 exported physical point probes; arithmetic mean of 601 one-second samples over 7284–7884 s |
| salt_2, salt_3, salt_4 | Magnitude of signed mass sum at the declared right-middle CFD facezone; individual checkpoints 7915, 7618, 10000 s | Four original source-centroid transport-temperature references per case; signed mass-flux sensible-equivalent temperature with source reference h = Cp(T−298.15 K). Not an area mean or centerline value. The later common comparison uses only the supported left-test-section temperature per case. |
| salt2_lo5q, salt2_hi5q | Historical released terminal scalar circulation; exact window NULL in admitted row | TP4/TP5 processed adjacent-span boundary-layer ray/core reconstructions; unweighted mean of two reconstructed t_core_k values per TP. Explicit window NULL. The retained probe-header location does not turn these values into direct point-probe measurements. |
| salt2_lo10q | Released terminal circulation; exact flow window NULL in admitted row | TP4/TP5 point-probe mean over 301 samples, 14507–14807 s |
| salt2_hi10q | Released terminal circulation; exact flow window NULL in admitted row | TP4/TP5 point-probe mean over 301 samples, 13469–13769 s |
| salt4_lo10q | Released terminal circulation; exact flow window NULL in admitted row | TP4/TP5 point-probe mean over 301 samples, 15092–15392 s |
| salt4_hi10q | Released terminal circulation; exact flow window NULL in admitted row | TP4/TP5 point-probe mean over 301 samples, 15354–15654 s |

## What is fixed, fitted, enforced, predicted or unknown

Prescribing both heater power and cooler duty constrains the total steady exterior rejection through the reduced energy balance. It leaves circulation, fluid and solid temperatures, and the allocation between wall and cap paths to be solved. Agreement with a supplied duty therefore tests bookkeeping rather than an independent cooler forecast.

| Category | Meaning in this report |
|---|---|
| Fixed inputs | Geometry, source material tables, ambient and boundary laws, solid generation and signed cooler sink. Fixed does not mean well measured. |
| Fitted | One cap-transport attenuation beta and one distributed-friction multiplier eta, shared across all cases. Neither uniquely identifies a physical material property. |
| Enforced | Closed-loop continuity, pressure datum and numerical reduced balances within stated gates; heater/cooler integrals follow specified sources. |
| Predicted conditionally | Solved circulation, supported fluid temperatures, layered-wall temperatures and regional transfers under the supplied duties and assumed closures. Six tests are previously exposed retrospective assessments. |
| Unknown/unqualified | Independent cooler performance, exact installed film correlation body, local branch temperatures and transport, cold-property/phase applicability, full energy equivalence, physical validation and uncertainty distributions. |

## Selected axial switches, documented interface and assembled terms

The retained standalone inputs select `fluid_conduction=false` and `dim_wall=1`. These settings are source evidence for the selected configuration. Fluid advection still transports energy axially; disabling fluid conduction is not a statement that all axial heat transport is absent.

The 112 axial elements describe the fluid discretization. Wall temperatures sampled at axial locations do not by themselves prove that solid conduction connects those locations. The original case records’ omission statements are retained as declared model assumptions; they are not independent proof of every term assembled by the historical executable.

The April 2025 SAM User’s Guide, Sections 4.4.1–4.4.3, documents the fluid axial-conduction switch and distinguishes one-dimensional heat structures from two-dimensional wall meshes. In that documented interface, the axial count describes intervals between one-dimensional structures versus axial elements of a two-dimensional structure. This newer guide establishes documented intent, not compiled-build proof for the January 29, 2025 lite installation.

The inspected installed package contains examples and only two MOOSE headers, with no SAM C++ component headers/source identified in that package. Packaged examples establish available example inputs; they were not executed for this clarification. The matching component-to-kernel implementation, cross-component wall connectivity and assembled axial terms remain unqualified by the inspected source evidence. This package-level absence is not proof that no matching source exists elsewhere.

The [MainSAM source note](sources/axial_interface/README.md), [exact source checks](sources/axial_interface/SOURCE_CHECK.json) and [directional-property constraint](sources/axial_interface/AXIAL_PROPERTY_COMPATIBILITY.md) preserve the evidence and its limits. The preserved note records its review status at that snapshot; its living source has since advanced, as recorded separately in SOURCE_INDEX.json. No model, parameter, source allocation, gate or run changed, and no diagnostic execution is released by this report.

The current scalar equivalent-conductivity tables preserve parallel radial conduction at the declared common-temperature supports. They do not independently establish an axial conductivity law, axial solid area or connectivity. If the native two-dimensional operator applies that scalar conductivity isotropically, the radial equivalence factors could also modify axial transport. This is a conditional method risk, not a claim about an observed assembled operator or calculated axial heat rate.

An extension therefore requires the actual directional operator, supported axial geometry/connectivity and a conservative reassignment of each moved path. Changing the wall dimension cannot be described as a harmless refinement of the retained model. [MainSAM’s method decision](sources/axial_interface/sam_METHOD_DECISION.json) retains the baseline and selects no full-model dim_wall=2 trial with the current radial-equivalent tables. A separate constant-conductivity cylindrical component diagnostic is only a possible next source-preparation task; no run is selected.

## Governing balances and heat paths

Let s be axial distance [m], A the flow area [m2], rho the density [kg/m3], u the signed velocity [m/s], p the static pressure [Pa], T the bulk temperature [K], cp the specific heat [J/(kg K)], and g_s the signed axial gravity [m/s2]. Let mass flow $\dot m=\rho u A$ be in kg/s, $D_h$ be hydraulic diameter [m], and $f_D$ be Darcy friction factor. The terms $q'_{{wf}}$, $q'_c$ and $q'_{{cap}}$ are wall-to-fluid, signed cooler and outward cap powers per axial metre [W/m]. For a constant-area section, the reduced steady balances can be expressed as

$$
\frac{d(\rho u A)}{ds}=0,\qquad
\frac{dp}{ds}+\rho u\frac{du}{ds}=\rho g_s-\frac{f_D\rho u|u|}{2D_h},\qquad
\dot m c_p\frac{dT}{ds}=q'_{wf}+q'_c-q'_{cap}.
$$

Wall-to-fluid exchange is positive into fluid; cooler source is signed negative and cap rejection positive outward. These are the explanatory steady sensible balances; the exact native weak form and source allocation remain in the executed inputs. Full enthalpy/internal-energy and pressure-work parity with CFD has not been demonstrated.

For dynamic viscosity mu [Pa s], Reynolds number Re=rho|u|Dh/mu and the retained multiplier eta,

$$
f_D=\eta\frac{64}{Re}.
$$

Extra native junction K is zero. Historical developing-friction and explicit bend-loss models use a different closure and cannot be silently substituted for this equation.

For a cylindrical layer j of conductivity kj [W/(m K)], inner and outer radii rj and rj+1 [m], and length L [m], its constant-property resistance Rj [K/W] and fluid film resistance Rfilm [K/W], with film coefficient hi [W/(m2 K)], are

$$
R_j=\frac{\ln(r_{j+1}/r_j)}{2\pi L k_j},\qquad R_{film}=\frac{1}{h_i\pi D_i L}.
$$

Native SAM solves the radial layer temperatures and deposits heat uniformly in the specified solid annulus, with power Ps [W] and volumetric source qvol [W/m3] related by

$$
P_s=q_{vol}\pi(r_o^2-r_i^2)L.
$$

At the exterior, convection and radiation reject heat to ambient Ta [K]. With exterior area Ao [m2], surface temperature To [K], convection coefficient ha [W/(m2 K)], emissivity epsilon and Stefan–Boltzmann constant sigma [W/(m2 K4)], the retained paths have the form

$$
Q_{conv}=h_a A_o(T_o-T_a),\qquad Q_{rad}=\epsilon\sigma A_o(T_o^4-T_a^4).
$$

Source areas and native cylindrical normalization are recorded per section. The equivalent conductivity k_eff=g(T) k_source, with dimensionless geometry factor g(T), matches the source parallel-path resistance at common-temperature table nodes. It is a geometry reduction coefficient, not intrinsic measured conductivity; different layer temperatures can break that common-temperature equivalence.

The installed input uses the native Default/Pipe fluid film option. Its registry defaults and recorded coefficient do not establish the exact installed Nu/Re/Pr formula, regime logic, length fallback or entry reset. No constant Nusselt number is assumed here. This unresolved closure body limits physical interpretation without preventing documentation of the actual selected input.

The four cap paths instead use solved core bulk temperature Tbar_s and prescribed ambient, with grouped conductance Us [W/K] and cap heat Qcap,s [W]:

$$
U_s=\sum_{p\in s}h_p A_p,\qquad Q_{cap,s}=\beta U_s(\overline T_s-T_a).
$$

Beta scales these four direct sinks only. It does not scale wall conductivity. Seven source cap patches map to four sinks; eleven layered side-wall paths are already folded into equivalent wall terms. Adding those side-wall paths again would count them twice. Separate branch temperatures, branch geometry and conservative core-to-branch transport are unresolved, so a cap discrepancy cannot uniquely identify an insulation resistance.

Let P be total solid generation, Qw outward solid exterior transfer, Qwf wall-to-fluid transfer, Qc the signed cooler source and Qcap outward direct-cap transfer, all [W]. The reduced ledgers are

$$
P-Q_w-Q_{wf}=0,\qquad Q_{wf}+Q_c-Q_{cap}=0,\qquad P+Q_c-Q_w-Q_{cap}=0.
$$

Because heater power $P$ and signed supplied cooler duty $Q_c$ are prescribed, the accepted steady reduced balance constrains total modeled ambient rejection $Q_w+Q_{cap}$ to their net input $P+Q_c$, within the existing 0.01 W global balance gate. Local temperatures, circulation and the division of that rejection among wall and cap paths remain conditional predictions under the fitted closures. Matching total rejection to this prescribed net budget is therefore not an independent prediction or validation of total heat loss or cooler capacity. Local path comparisons remain necessary and retain their support limitations. The [original reduced-balance checker](sources/heat/check_native_balances.py#L225-L250) records the unchanged residual and gate; it was not executed for this clarification.

Cap heat is counted once. The core cooler sections pipe_10 and pipe_11 have no native wall or film state; a zero wall-to-fluid entry there records an absent exchange path, not zero applied cooler removal. Adjacent ordinary-wall temperatures cannot be reassigned to unsupported cooler surfaces.

Equation/source discussion: [report_model_equations](sources/report_model_equations.md) (source S004); cap grouping: [accepted interpretation](sources/heat/DIRECT_CAP_INTERPRETATION.md); current source inventory: [current_source_inventory](sources/current_source_inventory.md) (source S014).

## Dimensions, topology and material laws

These tables transcribe the retained Salt3 geometry/translation packet shared by the declared model. Case-specific boundary values and powers remain in the ten tables above. Stack identifiers refer to source material combinations, not additional adjustable parameters.

| Section | L [m] | D [m] | A [m2] | Axial elements | Stack |
|---|---|---|---|---|---|
| pipe_00 | 0.3059500556 | 0.022098 | 0.0003835268909 | 7 | wall_stack_01 |
| pipe_01 | 0.00115475925 | 0.022098 | 0.0003835268909 | 2 | none |
| pipe_02_fit_in | 0.03134844238 | 0.021 | 0.0003463605901 | 2 | wall_stack_02 |
| pipe_02_quartz | 0.1851285967 | 0.021 | 0.0003463605901 | 8 | wall_stack_03 |
| pipe_02_fit_out | 0.03134844238 | 0.021 | 0.0003463605901 | 2 | wall_stack_02 |
| pipe_03 | 0.00115475925 | 0.022098 | 0.0003835268909 | 2 | none |
| pipe_04 | 0.3571871519 | 0.022098 | 0.0003835268909 | 8 | wall_stack_01 |
| pipe_05 | 0.02562916385 | 0.022098 | 0.0003835268909 | 2 | wall_stack_00 |
| pipe_06 | 0.1087224742 | 0.022098 | 0.0003835268909 | 3 | wall_stack_01 |
| pipe_07 | 0.01058738452 | 0.022098 | 0.0003835268909 | 2 | wall_stack_01 |
| pipe_08 | 0.1142438726 | 0.022098 | 0.0003835268909 | 3 | wall_stack_01 |
| pipe_09 | 0.08337721914 | 0.022098 | 0.0003835268909 | 2 | wall_stack_01 |
| pipe_10 | 0.2625000399 | 0.022098 | 0.0003835268909 | 6 | none |
| pipe_11 | 0.08337496013 | 0.022098 | 0.0003835268909 | 2 | none |
| pipe_12 | 0.1153727809 | 0.022098 | 0.0003835268909 | 3 | wall_stack_01 |
| pipe_13 | 0.01058738454 | 0.022098 | 0.0003835268909 | 2 | wall_stack_01 |
| pipe_14 | 0.1087224742 | 0.022098 | 0.0003835268909 | 3 | wall_stack_01 |
| pipe_15 | 0.02562993904 | 0.022098 | 0.0003835268909 | 2 | wall_stack_00 |
| pipe_16 | 0.2810064957 | 0.022098 | 0.0003835268909 | 6 | wall_stack_01 |
| pipe_17 | 0.3512581197 | 0.022098 | 0.0003835268909 | 8 | wall_stack_01 |
| pipe_18 | 0.2810064957 | 0.022098 | 0.0003835268909 | 6 | wall_stack_01 |
| pipe_19 | 0.02564196066 | 0.022098 | 0.0003835268909 | 2 | wall_stack_00 |
| pipe_20 | 0.0314805596 | 0.022098 | 0.0003835268909 | 2 | wall_stack_00 |
| pipe_21 | 0.0772233623 | 0.022098 | 0.0003835268909 | 2 | wall_stack_01 |
| pipe_22 | 0.01058747769 | 0.022098 | 0.0003835268909 | 2 | wall_stack_04 |
| pipe_23 | 0.22 | 0.022098 | 0.0003835268909 | 5 | wall_stack_04 |
| pipe_24 | 0.22 | 0.022098 | 0.0003835268909 | 5 | wall_stack_04 |
| pipe_25 | 0.2188717949 | 0.022098 | 0.0003835268909 | 5 | wall_stack_04 |
| pipe_26 | 0.01058747767 | 0.022098 | 0.0003835268909 | 2 | wall_stack_04 |
| pipe_27 | 0.07837444041 | 0.022098 | 0.0003835268909 | 2 | wall_stack_01 |
| pipe_28 | 0.03032948148 | 0.022098 | 0.0003835268909 | 2 | wall_stack_00 |
| pipe_29 | 0.0256419607 | 0.022098 | 0.0003835268909 | 2 | wall_stack_00 |

| Stack | Inner radius [m] | Radial thicknesses [m] | Materials in order | Radial elements |
|---|---|---|---|---|
| wall_stack_00 | 0.011049 | 0.006096001, 0.03556 | cfd_material_00, cfd_material_01 | [2, 8] |
| wall_stack_01 | 0.011049 | 0.001651, 0.03556 | cfd_material_00, cfd_material_01 | [2, 8] |
| wall_stack_02 | 0.0105 | 0.0022, 0.006096001, 0.03556 | cfd_material_02, cfd_material_00, cfd_material_01 | [2, 2, 8] |
| wall_stack_03 | 0.0105 | 0.0022 | cfd_material_02 | [2] |
| wall_stack_04 | 0.011049 | 0.001651, 0.003175, 0.03556 | cfd_material_00, cfd_material_03, cfd_material_01 | [2, 2, 8] |

For each source property a(T)=sum a_n T^n, T is kelvin. The following coefficient vectors start at n=0 and omit trailing zeros. Conductivity units are W/(m K), density kg/m3 and specific heat J/(kg K). They are source-assumed laws; the input applies its documented equivalent conductivity transformation. Tabulation over 250–900 K does not establish physical applicability over that whole range.

| Material source ID | Property | Polynomial coefficients |
|---|---|---|
| cfd_material_00 | k | 9.248, 0.01571 |
| cfd_material_00 | rho | 8084.2, -0.42086, -3.8942e-05 |
| cfd_material_00 | Cp | 458.98, 0.1328 |
| cfd_material_01 | k | 0.036056549855, -6.2436910698e-05, 1.9275102287e-07 |
| cfd_material_01 | rho | 128.0 |
| cfd_material_01 | Cp | 1000.0 |
| cfd_material_02 | k | 1.4 |
| cfd_material_02 | rho | 2214.39 |
| cfd_material_02 | Cp | 740.0 |
| cfd_material_03 | k | 50.0 |
| cfd_material_03 | rho | 1200.0 |
| cfd_material_03 | Cp | 1000.0 |

Fluid density is rho(T)=2293.6−0.7497T kg/m3 and cp=1423.47 J/(kg K). Viscosity and conductivity are the exact 102-knot source tables in the executed deck, not newly evaluated laws. The numerical fluid gate is 420–695 K; it does not establish cold-branch phase applicability. Steel, insulation, quartz and heater-stack source IDs, their exact tables and resistance transformations are preserved in [salt3_DIMENSIONS_AND_RESISTANCE.json](sources/salt3_DIMENSIONS_AND_RESISTANCE.json.json) (source S020) and [salt3_MODEL_TRANSLATION.json](sources/salt3_MODEL_TRANSLATION.json.json) (source S018).

## Input composition and actual execution

The portable case masks load the base model, then the frozen coefficients, then override case-specific boundary/source values. For example:

```text
!include ../sam_base.i
!include ../model_coefficients.i
ambient_K := 299.78999999999996
initial_T_K := 459
pressure_reference_Pa := 101000
initial_velocity_m_s := 0.02
```

The base retains its historical beta default near 0.65. The later coefficient include overrides it to 0.4214328637393796; reading the base alone gives the wrong retained model. Portable include composition is an archived reconstruction, not proof of a new solve. The standalone inputs under inputs/as_run are the actual executed decks and control their historical identity. All ten masks, the complete base and coefficients are included, with exact hashes in SOURCE_INDEX.json.

### Worked actual input: Salt3

The preceding Salt3 case table defines the physical question, inputs, boundary/initial conditions, mesh and gates for this example. The following selected lines are copied from its actual executed standalone deck; omitted placement, functions and other components remain in the complete input. This annotated excerpt is explanatory and is not a separate executable case.

```text
[GlobalParams]
  SC_WF = 1.7748101693393585
  global_init_P = 101000
  global_init_T = 459
  global_init_V = 0.02
  gravity = '0 0 -9.81'
  p_order = 1
[]

# Selected ordinary wall parameter lines; remaining source deck is linked.
  [wall_stack_01]
    type = PBPipeParameters
    eos = eos
    hs_type = cylinder
    dim_wall = 1
    A = 0.00038352689092889601
    Dh = 0.022098
    radius_i = 0.011049
    wall_thickness = '0.001651 0.035559999999999994'
    material_wall = 'cfd_material_00 cfd_material_01'
    n_wall_elems = '2 8'
    heat_source_solid = '0 0'
  []

# Selected pipe_00 lines; placement and remaining components omitted here.
  [pipe_00]
    type = PBPipe
    input_parameters = wall_stack_01
    length = 0.30595005555499999
    n_elems = 7
    WF_user_option = User
    User_defined_WF_parameters = '0 64 -1'
    fluid_conduction = false
    heat_source = 0
    HS_BC_type = Convective
    T_amb = 299.78999999999996
    h_amb = 3.6696393903456288
    heat_source_solid = '0 0'
    material_wall = 'pipe_00_equivalent_layer_0 pipe_00_equivalent_layer_1'
  []
```

Global SC_WF carries the retained Darcy multiplier. The ordinary wall parameter object supplies hydraulic area/diameter, cylindrical radius, layer thicknesses, materials and radial elements; pipe_00 references that object and adds its actual axial length and fluid mesh. User_defined_WF_parameters selects the 64/Re friction form, while fluid_conduction=false is an explicit fluid switch. These friction settings do not identify the native thermal film correlation. The wall dimension declaration does not independently prove axial solid connectivity.

The [complete Salt3 executed input](inputs/as_run/salt_3/input.i), [native command](inputs/as_run/salt_3/EXACT_NATIVE_COMMAND.json), [completion](inputs/as_run/salt_3/completion.json) and [source translation](inputs/as_run/salt_3/MODEL_TRANSLATION.json) preserve the complete case. [MODEL_AND_INPUTS.md](MODEL_AND_INPUTS.md) provides all ten full case records and the source/input index. The shared base/coefficient/mask composition above is a later portable reconstruction; it is not substituted for the standalone deck that actually ran.

Each case’s exact command preserves application path, launcher/CLI overrides and runtime configuration. Completion and native endpoint proofs remain distinct from source preparation and numerical acceptance. Source-to-binary correspondence is limited by the original evidence; hashing today cannot recreate a historical build proof.

## Accepted primary scalar comparisons

### Actual model, inputs and observation support before results

Read the [full primary case/model/boundary/input tables](PRIMARY_CASE_AND_INPUTS.md), [original primary export case record](accepted/PRIMARY_CASE_AND_INPUTS.original.md), and [frozen observation contract](contracts/CASE_AND_OBSERVATIONS.md) before the discrepancies below. Each of search_00, search_01 and search_02 retains its own executed decks, commands, completions and accepted source ancestry. The preceding governing balances, assumed property laws and closure limits explain the model; the primary records control each actual case. Missing original CFD evolution controls and uncertainty remain explicit rather than being reconstructed.

The comparison uses specified heater powers, ambient conditions and supplied cooler removal. It solves steady circulation and fluid/wall temperatures under the retained fitted closures and original numerical gates. The new operation is saved-scalar postprocessing of already received simulations, not a new simulation, observer, interpolation or fit. Its processing duration is not the archived simulation cost. [RESULTS.json](accepted/actual_scalars/RESULTS.json) places full case and observation context before its metrics; [COMPLETION.json](accepted/actual_scalars/COMPLETION.json) records exact code/data/source bindings, and [MainSAM receiving](accepted/actual_scalars/MainSAM_RECEIVING.json) bounds the accepted reporting scope.

Ten actual case records yield thirty archive-lane case views, thirty-six unique original scalar pairs and one hundred eight labelled observation views. The accepted output contains one hundred two source-defined reporting groups. These are provenance/reporting counts, not numbers of independent experiments or native solver invocations. The shared six-case assessment is counted once through its accepted ancestry. The three primary labels and secondary legacy context remain distinct, even where accepted source reuse leads to repeated numbers.

The accepted completion and [MainSAM receiving/history records](accepted/actual_scalars/MainSAM_RECEIVING.json) control evaluation status; preparation labels in source snapshots remain historical text. Both reviewed receipt generations, including the [original reviewed completion](accepted/actual_scalars/ORIGINAL_REVIEWED_COMPLETION.json), are preserved additively with the immutable result. No original record is replaced, and no retry is needed for the closed receipt-history clarification.

### Meaning of the discrepancies and completeness

Discrepancy means SAM minus the original source-defined CFD reference: negative indicates underprediction and positive indicates overprediction. Mass-flow discrepancies use kg/s and temperature discrepancies use K. Flow bias is the signed mean, MAE the mean absolute discrepancy, RMSE the root mean square discrepancy and maximum the largest absolute discrepancy, under the frozen source-group weights. Unit flow weights are comparison-case weights, not uncertainty, duration, area or normalization weights. Maximum-case locations are copied from the result.

Temperature rows are individual admitted observation pairs. The displayed signed discrepancy is the accepted single-observation bias; no new pooled temperature statistic is formed. The earlier mixed-operator objectives/legacy pooled statistics remain separately labelled historical and are not replaced or extended by these source groups. All numbers below are transcribed from the immutable accepted result, rounded only to nine significant digits for display. Full precision, expected support IDs, missing reasons and source/operator/window identities remain in the result and exported tables. No subtraction, averaging, reweighting or other metric evaluation is performed by the paper exporter.

No arbitrary performance bands, uncertainty intervals or unsupported relative errors are introduced. Wall/heat/exterior/source-cooler/pressure quantities remain diagnostic and are not included in the new scalar metrics. Shares and full physical energy residuals remain withheld. Supplied cooler duty and the constrained net heat budget do not establish independent cooler capacity, total-loss prediction or physical validation.

### Flow source groups

Salt1’s training terminal-window mean is separate from the Salt2–4 instantaneous group. Each retrospective flow case remains its own comparison because common time-window equivalence is unresolved. These are the literal frozen source groups; none is created by pooling new operators. The required cases/supports and missing reasons accompany every reported group.
| ID | Original source group | Expected cases |
|---|---|---|
| F01 | flow_training_salt1_terminal_mean_7284_7884 | salt_1 |
| F02 | flow_training_salt234_instant_facezone | salt_2, salt_3, salt_4 |
| F03 | flow_testing_salt2_lo5q_source_window_unresolved | salt2_lo5q |
| F04 | flow_testing_salt2_hi5q_source_window_unresolved | salt2_hi5q |
| F05 | flow_testing_salt2_lo10q_source_window_unresolved | salt2_lo10q |
| F06 | flow_testing_salt2_hi10q_source_window_unresolved | salt2_hi10q |
| F07 | flow_testing_salt4_lo10q_source_window_unresolved | salt4_lo10q |
| F08 | flow_testing_salt4_hi10q_source_window_unresolved | salt4_hi10q |

#### search_00 flow: source-defined groups [kg/s]

| Group | Required cases | Missing | Bias | MAE | RMSE | Max absolute | Max case |
|---|---|---|---|---|---|---|---|
| F01 | salt_1 | none | -0.000289388914 | 0.000289388914 | 0.000289388914 | 0.000289388914 | salt_1 |
| F02 | salt_2, salt_3, salt_4 | none | 0.000874872571 | 0.000874872571 | 0.000902320136 | 0.00116508307 | salt_4 |
| F03 | salt2_lo5q | none | 0.000348561361 | 0.000348561361 | 0.000348561361 | 0.000348561361 | salt2_lo5q |
| F04 | salt2_hi5q | none | 0.000941944823 | 0.000941944823 | 0.000941944823 | 0.000941944823 | salt2_hi5q |
| F05 | salt2_lo10q | none | 0.000277566912 | 0.000277566912 | 0.000277566912 | 0.000277566912 | salt2_lo10q |
| F06 | salt2_hi10q | none | 0.000895629597 | 0.000895629597 | 0.000895629597 | 0.000895629597 | salt2_hi10q |
| F07 | salt4_lo10q | none | 0.000709479961 | 0.000709479961 | 0.000709479961 | 0.000709479961 | salt4_lo10q |
| F08 | salt4_hi10q | none | 0.00147948593 | 0.00147948593 | 0.00147948593 | 0.00147948593 | salt4_hi10q |

#### search_01 flow: source-defined groups [kg/s]

| Group | Required cases | Missing | Bias | MAE | RMSE | Max absolute | Max case |
|---|---|---|---|---|---|---|---|
| F01 | salt_1 | none | -0.000289388914 | 0.000289388914 | 0.000289388914 | 0.000289388914 | salt_1 |
| F02 | salt_2, salt_3, salt_4 | none | 0.000874872571 | 0.000874872571 | 0.000902320136 | 0.00116508307 | salt_4 |
| F03 | salt2_lo5q | none | 0.000348561361 | 0.000348561361 | 0.000348561361 | 0.000348561361 | salt2_lo5q |
| F04 | salt2_hi5q | none | 0.000941944823 | 0.000941944823 | 0.000941944823 | 0.000941944823 | salt2_hi5q |
| F05 | salt2_lo10q | none | 0.000277566912 | 0.000277566912 | 0.000277566912 | 0.000277566912 | salt2_lo10q |
| F06 | salt2_hi10q | none | 0.000895629597 | 0.000895629597 | 0.000895629597 | 0.000895629597 | salt2_hi10q |
| F07 | salt4_lo10q | none | 0.000709479961 | 0.000709479961 | 0.000709479961 | 0.000709479961 | salt4_lo10q |
| F08 | salt4_hi10q | none | 0.00147948593 | 0.00147948593 | 0.00147948593 | 0.00147948593 | salt4_hi10q |

#### search_02 flow: source-defined groups [kg/s]

| Group | Required cases | Missing | Bias | MAE | RMSE | Max absolute | Max case |
|---|---|---|---|---|---|---|---|
| F01 | salt_1 | none | -0.000289388914 | 0.000289388914 | 0.000289388914 | 0.000289388914 | salt_1 |
| F02 | salt_2, salt_3, salt_4 | none | 0.000874872571 | 0.000874872571 | 0.000902320136 | 0.00116508307 | salt_4 |
| F03 | salt2_lo5q | none | 0.000348561361 | 0.000348561361 | 0.000348561361 | 0.000348561361 | salt2_lo5q |
| F04 | salt2_hi5q | none | 0.000941944823 | 0.000941944823 | 0.000941944823 | 0.000941944823 | salt2_hi5q |
| F05 | salt2_lo10q | none | 0.000277566912 | 0.000277566912 | 0.000277566912 | 0.000277566912 | salt2_lo10q |
| F06 | salt2_hi10q | none | 0.000895629597 | 0.000895629597 | 0.000895629597 | 0.000895629597 | salt2_hi10q |
| F07 | salt4_lo10q | none | 0.000709479961 | 0.000709479961 | 0.000709479961 | 0.000709479961 | salt4_lo10q |
| F08 | salt4_hi10q | none | 0.00147948593 | 0.00147948593 | 0.00147948593 | 0.00147948593 | salt4_hi10q |

Repeated test rows are labelled views of the one accepted six-case execution, not three new tests. The single-case groups preserve their unresolved temporal support; the Salt2–4 group alone summarizes its admitted instantaneous training observations. Full source/group membership and maximum locations remain in [PRIMARY_FLOW_TABLE.json](data/PRIMARY_FLOW_TABLE.json).

### Individual temperature observation pairs

The original observations include transport-weighted temperatures, direct point-probe arithmetic means and reconstructed ray/core values. Their spatial support and temporal operation remain unchanged, as explained in the case/observation tables above. A native one-dimensional component temperature is not automatically an identical three-dimensional surface/profile observable. Pair IDs below are display labels in source order, not rankings; exact original observation IDs, coordinates/local position, reference operator/window and source pointers are in [PRIMARY_TEMPERATURE_TABLE.json](data/PRIMARY_TEMPERATURE_TABLE.json). Each label represents one expected support per lane, with its own missing reason, rather than a homogeneous pooled temperature sample.
| Pair ID | Case | Native component | Missing supports | search_00 deltaT [K] | search_01 deltaT [K] | search_02 deltaT [K] |
|---|---|---|---|---|---|---|
| T01 | salt_1 | pipe_00 | none | 2.50213385 | 2.50213385 | 2.50213385 |
| T02 | salt_1 | pipe_04 | none | 1.34086703 | 1.34086703 | 1.34086703 |
| T03 | salt_3 | pipe_17 | none | 5.28895297 | 5.28895297 | 5.28895297 |
| T04 | salt_3 | pipe_24 | none | 4.96154075 | 4.96154075 | 4.96154075 |
| T05 | salt_3 | pipe_10 | none | 4.84976104 | 4.84976104 | 4.84976104 |
| T06 | salt_3 | pipe_02_quartz | none | 4.5846448 | 4.5846448 | 4.5846448 |
| T07 | salt_2 | pipe_17 | none | 4.68689688 | 4.68689688 | 4.68689688 |
| T08 | salt_2 | pipe_24 | none | 4.36533737 | 4.36533737 | 4.36533737 |
| T09 | salt_2 | pipe_10 | none | 4.23920568 | 4.23920568 | 4.23920568 |
| T10 | salt_2 | pipe_02_quartz | none | 4.00537723 | 4.00537723 | 4.00537723 |
| T11 | salt_4 | pipe_17 | none | 5.55665276 | 5.55665276 | 5.55665276 |
| T12 | salt_4 | pipe_24 | none | 5.18752242 | 5.18752242 | 5.18752242 |
| T13 | salt_4 | pipe_10 | none | 5.09894124 | 5.09894124 | 5.09894124 |
| T14 | salt_4 | pipe_02_quartz | none | 4.76861565 | 4.76861565 | 4.76861565 |
| T15 | salt2_lo5q | pipe_00 | none | 7.34048037 | 7.34048037 | 7.34048037 |
| T16 | salt2_lo5q | pipe_04 | none | 5.87867915 | 5.87867915 | 5.87867915 |
| T17 | salt2_hi5q | pipe_00 | none | 12.8118591 | 12.8118591 | 12.8118591 |
| T18 | salt2_hi5q | pipe_04 | none | 11.2817326 | 11.2817326 | 11.2817326 |
| T19 | salt2_lo10q | pipe_00 | none | 6.77585643 | 6.77585643 | 6.77585643 |
| T20 | salt2_lo10q | pipe_04 | none | 5.46776392 | 5.46776392 | 5.46776392 |
| T21 | salt2_hi10q | pipe_00 | none | 11.464999 | 11.464999 | 11.464999 |
| T22 | salt2_hi10q | pipe_04 | none | 10.2434329 | 10.2434329 | 10.2434329 |
| T23 | salt4_lo10q | pipe_00 | none | 6.90563521 | 6.90563521 | 6.90563521 |
| T24 | salt4_lo10q | pipe_04 | none | 5.7746785 | 5.7746785 | 5.7746785 |
| T25 | salt4_hi10q | pipe_00 | none | 11.6418663 | 11.6418663 | 11.6418663 |
| T26 | salt4_hi10q | pipe_04 | none | 10.5498595 | 10.5498595 | 10.5498595 |

The table reports local, source-defined discrepancies rather than an overall thermal accuracy grade. Positive and negative values retain their sign, and no new cross-observation mean, RMSE, percentage or uncertainty band is inferred. Any repeated values are justified only by the accepted receiver/source ancestry preserved with each view. Local support, averaging and property/closure limitations remain part of interpretation.

### What the accepted scalar comparison establishes

These accepted saved-data calculations make the source-defined flow groups and individual temperature discrepancies available for all ten cases under the three primary labels. They do not assess independent cooler performance, wall/heat/pressure fidelity or experimental physical validity. Full path/pressure/wall-profile assessment remains open under its own evidence gates. Historical mixed objectives remain at their issued sources: the new result explicitly leaves their replacement unavailable. The secondary legacy results below remain historical context, not new primary pooled temperature scores.

## Issued native model heat and pressure accounting

### Case and source context before accounting values

Read the [complete native ledger case/model/input context](accepted/native_accounting/native_global_ledgers_v1/CASE_CONTEXT.md), [section context and original field definitions](accepted/native_accounting/native_sections_v1/README.md), and [primary executed case/input tables](PRIMARY_CASE_AND_INPUTS.md) before the values below. These records retain the original closures, geometry, properties, heating/cooling/ambient boundaries, initialization, steady mesh/solver controls, gates and exact execution sources for all ten cases. Original preparation headers remain historical; actual input/command/completion/receiving binds what ran.

The engineering question is where the retained native model places its heat and pressure contributions under those inputs. The [native accounting receiving](accepted/native_accounting/NATIVE_ACCOUNTING_RECEIVING.json) accepts literal issued accounting, not a new calculation, new score or matched CFD assessment. The complete package preserves 320 native component rows and ten original global ledgers, with source/cell hashes, equality checks, zeros, missing states and original flags. These counts are model accounting rows, not additional executions or independent tests. The accepted scalar comparisons above retain their separate flow/fluid-temperature scope.

The linked [bounded framing review](accepted/native_accounting/SAM_NATIVE_DIAGNOSTIC_FRAMING_REVIEW.json) covers explanatory portions of the source README and ACCOUNTING_GUIDE and reports no blocking finding within that documented read scope. Its remit excludes numerical equality checks, unread detailed case tables/scripts/cells, this publication revision and local CFD admission. The case/input routes, original flags and NULL pairing limits above remain controlling; matched PAPER003/004 comparisons remain open.

### Global exterior rejection includes cap heat

Thermal values below are watts. Specified solid power is an input, and signed supplied cooler power is negative for removal. GLOBAL exterior_heat_W already includes direct caps: it represents total modeled ambient rejection. SECTION exterior_heat_W instead denotes solid exterior transfer only, excluding caps. Adding cap heat to the GLOBAL exterior field would count it twice. Wall-to-fluid exchange is internal transfer, not another ambient loss. Seven physical cap surfaces remain four grouped model sinks; eleven folded sidewall paths already contribute through the reduced wall/exterior terms.

The first table copies prescribed powers and the issued GLOBAL ambient-rejection field. Values are the original serialized CSV cells; no sum, residual, share, ratio, maximum or grade is calculated or reformatted. Specified heating and signed cooler duty constrain steady total modeled rejection within the existing reduced balance gate, so matching that total is not independent heat-loss or cooler-capacity prediction.
| Case | Specified solid power [W] | Signed supplied cooler [W] | GLOBAL ambient rejection [W], caps included |
|---|---|---|---|
| salt_1 | 269.3 | -135.60317784657133 | 133.69841144667004 |
| salt_3 | 334.49999999999994 | -150.76963867346163 | 183.73318255475277 |
| salt_2 | 302.7 | -136.35073990558772 | 166.35195817339357 |
| salt_4 | 374.59999999999997 | -169.22681503750104 | 205.37577425779835 |
| salt2_lo5q | 289.4149999999999 | -129.5332029104 | 159.88455907314776 |
| salt2_hi5q | 315.985 | -143.16827690079998 | 172.81922565332746 |
| salt2_lo10q | 276.12999999999994 | -122.715665915 | 153.41665507218923 |
| salt2_hi10q | 329.26999999999987 | -149.98581389619997 | 179.28649594175548 |
| salt4_lo10q | 340.84 | -152.30413353359998 | 188.5386475550893 |
| salt4_hi10q | 408.36000000000104 | -186.14949654160006 | 222.21310724188925 |

The next table copies the separately recorded path terms. Its cap column is already included in the preceding GLOBAL total; its wall-to-fluid column is internal exchange. The columns are not instructions to add further removal to that total.
| Case | Solid exterior only [W] | Direct caps [W], included in GLOBAL | Internal wall-to-fluid [W] |
|---|---|---|---|
| salt_1 | 120.66804359458352 | 13.0303678520865 | 148.631958637465 |
| salt_3 | 166.42101514913662 | 17.31216740561616 | 168.07898553561952 |
| salt_2 | 150.68252203823056 | 15.669436135163023 | 152.01747809827089 |
| salt_4 | 185.9595755856696 | 19.41619867212875 | 188.64042534613517 |
| salt2_lo5q | 144.73919018778253 | 15.14536888536524 | 144.67580990617938 |
| salt2_hi5q | 156.6336818999119 | 16.18554375341558 | 159.35131829093604 |
| salt2_lo10q | 138.80386979529973 | 14.612785276889502 | 137.32613027111128 |
| salt2_hi10q | 162.59242341494667 | 16.69407252680881 | 166.67757683960352 |
| salt4_lo10q | 170.44182254139596 | 18.096825013693348 | 170.3981780109286 |
| salt4_hi10q | 201.52237730971723 | 20.69072993217203 | 206.8376244532098 |

All ten complete [global ledgers in JSON](accepted/native_accounting/native_global_ledgers_v1/GLOBAL_MODEL_LEDGERS.json) and [literal CSV](accepted/native_accounting/native_global_ledgers_v1/GLOBAL_MODEL_LEDGERS.csv) retain original reduced residuals, the producer-recorded section maximum, gate flags and source pointers. These are copied diagnostics; they are correlated accounting quantities, not independent physical conservation tests or full enthalpy/internal-energy/pressure-work/storage equivalence. Original CFD-match and physical-validation flags remain as issued, including false flags. Scalar receiving does not upgrade them.

### Component thermal and pressure fields

The full [section JSON](accepted/native_accounting/native_sections_v1/NATIVE_SECTION_TABLE.json) and [section CSV](accepted/native_accounting/native_sections_v1/NATIVE_SECTION_TABLE.csv) preserve every issued component row and its field states/cell provenance. Case and component keys locate records; no physical CFD match is inferred from their names. The [accounting guide](accepted/native_accounting/native_global_ledgers_v1/ACCOUNTING_GUIDE.md) defines original signs and units. The following preview is the first issued component record in source order, with its case identified before the values.

Case salt_1, native component pipe_00. Thermal fields are watts; section exterior excludes caps. A native zero can identify an absent modeled path and does not establish zero CFD transfer.

| Original SECTION field | Literal value [W] | Accounting meaning |
|---|---|---|
| sensible_advective_gain_W | -7.0766620523925825 | Issued fluid sensible-transport diagnostic. |
| solid_source_W | 0 | Specified solid generation in the component. |
| cooler_W | 0 | Signed supplied fluid cooling source. |
| exterior_heat_W | 7.076815584929096 | SECTION solid exterior only; direct caps excluded. |
| direct_endcap_heat_out_W | 0.0 | Grouped cap removal, separate at SECTION scope. |
| wall_to_fluid_W | -7.076815584740085 | Internal modeled wall-to-fluid exchange. |
| exterior_convection_W | 2.634633379733442 | Issued solid exterior convection. |
| exterior_radiation_W | 4.442182205195654 | Issued solid exterior radiation. |

Companion pressure fields use pascals along each native component coordinate. Static pressure at the component start minus its end can contain gravity and acceleration as well as resistance. The selected wall term is a model diagnostic; the reconstructed remainder is neither the assembled native weak residual nor qualified CFD irreversible loss. No global fitted loss is allocated over guessed physical sections. The same first issued component record provides the following literal pressure preview.
| Original native pressure field | Literal value [Pa] | Meaning and limit |
|---|---|---|
| pressure_drop_Pa | 5915.813514199224 | Static p(start) minus p(end). |
| gravity_along_flow_Pa | -5909.948273142695 | Signed integrated gravity term. |
| selected_effective_wall_pressure_Pa | 5.8652950900553655 | Selected effective distributed wall term. |
| advective_pressure_Pa | -7.14940300773877e-05 | Signed acceleration contribution. |
| equation_residual_Pa | 1.746050386935722e-05 | Copied reconstructed pressure remainder, not a new gate. |

### Unavailable CFD pairing and remaining scope

Physical32 CFD correspondence, paired CFD heat/pressure entries and a complete physical CFD energy ledger remain NULL with source reasons. The earlier legacy CFD group diagnostics stay in their separate source lane; they are not substituted for these native component records. This section does not create new diagnostic targets, resums, residuals, shares, ratios or grades, and does not complete the full scientific PAPER003/004 work. It makes already issued native bookkeeping accessible while preserving the unresolved physical matching and the accepted scalar reporting boundary.

The [exact import manifest](data/NATIVE_ACCOUNTING_IMPORT.json) pins the original artifacts, source-copy checks and case context. Source producer scripts are preserved for audit; the manuscript presentation script only selects literal CSV cells and never executes those producers or any numerical observer, property function or native solver.

## Wall receiving outcome and pressure source limits

### Case and input context before the receiving outcome

The attempted assessment asks whether saved SAM wall profiles have sufficient spatial support for a matched CFD endpoint comparison. It uses existing computational steady cases, with prescribed heater power and signed cooler duty; it is not a new solve or an experimental wall-temperature assessment. Read the [common model/BC table and all ten source-case records](MODEL_AND_INPUTS.md), the [frozen case and observation definitions](contracts/CASE_AND_OBSERVATIONS.md), and the following attempt-specific record before interpreting its outcome. The separately accepted primary scalar comparisons retain their own [primary case/input tables](PRIMARY_CASE_AND_INPUTS.md); no case-name or coefficient equivalence transfers this receiving outcome between source lanes.

| Attempt context | Definition and exact evidence route |
|---|---|
| Question and requested quantity | Receive saved wall-temperature profiles in K over their committed intervals before comparing corresponding CFD endpoints. The reviewed runtime plan targets the ten original cases, but completion of all ten is a separate acceptance requirement. |
| Model, states, geometry and closures | Existing native steady SAM pressure, axial velocity, fluid temperature and layered cylindrical-wall temperature model. The linked common and case tables specify all 32 fluid sections, 28 wall models, dimensions, property laws, units, retained/omitted terms and applicability limits. These definitions do not qualify assembled axial-wall transport or local CFD equivalence. |
| Boundaries, sources and parameters | Actual case tables and archived decks specify heater magnitudes/locations, signed supplied cooler duty, ambient convection/radiation, cap paths, initialization, fixed laws and fitted coefficients with their original bounds. No new coefficient, boundary or uncertainty estimate was selected for receiving. |
| Discretization, time and numerical gates | Existing steady discretization, solver controls and original convergence/conservation gates remain as recorded in the common/case tables and original completions. No physical timestep or transient horizon is introduced. Receiver execution wall time and process status are separate from those scientific gates. |
| Exact Salt1 context for the endpoint-method review | [Original Salt1 case record](inputs/as_run/salt_1/CASE_RECORD.md) and [executed input](inputs/as_run/salt_1/input.i); the original preparation header is preserved. [Salt1 execution directory](inputs/as_run/salt_1/) retains configuration, command and completion evidence. The method review identifies this exact case/deck by hash, rather than substituting a primary optimizer-lane input. |
| Receiving method, support and provenance | [Source freeze](accepted/wall_receiving/source_freeze.json), [runtime plan](accepted/wall_receiving/plan.json), [source review](accepted/wall_receiving/review.json), [release](accepted/wall_receiving/release.json) and [dispatch](accepted/wall_receiving/dispatch.json) bind the committed sources, interval-support rule and one authorized attempt. The plan and [import index](data/WALL_RECEIVING_IMPORT.json) retain exact original input/payload pointers and hashes; referenced scientific payloads were not reopened for this report update. |
| Observation and interpretation limits | A wall endpoint requires supported interface/radius, coordinate frame, node identity, interval and temporal correspondence. A successful native solve or a matching coefficient does not establish those conditions. No new error measure, pooled wall cohort, uncertainty interval or physical-validation threshold is admitted. |

### Strict interval support rejected the receiving attempt

The [actual receiving record](accepted/wall_receiving/actual.json) and [independent receiving review](accepted/wall_receiving/independent_actual.json) preserve one attempted saved-wall assessment rejected by the strict predicate “Exact interval covered without extrapolation.” Under the reviewed code ordering, that predicate precedes the all-ten acceptance barrier and CFD endpoint reads, so the comparison stage was not reached. This stage interpretation follows the reviewed control flow; it is not a new I/O trace. No accepted wall values or successful wall-comparison output were produced.

The [outer terminal record](accepted/wall_receiving/terminal.json) reports exit code 2, reaping of the owned child, no guard action and no automatic retry. The [preserved receiver failure](accepted/wall_receiving/failure.json) separately records its ValueError and inner exit code 1; the two statuses describe different process levels. There were no new native calls. This outcome is a rejection of receiving support, not solver divergence, physical model failure or evidence that the computed wall temperatures are wrong.

### Endpoint equivalence remains unestablished

The [endpoint-method disposition](accepted/wall_receiving/endpoint_method.json) considers only Salt1 and the supplied [coordinate trace](accepted/wall_receiving/coordinate_trace.json). The declared section length and mapped upper endpoint agree, while the saved projected terminal coordinate differs. The missing link is evidence connecting that saved coordinate to the exact endpoint: committed endpoint-node/topology identity, the producer/native coordinate construction, and a justified representation-error bound. The review does not establish that the difference is only roundoff or exclude a genuine support gap, frame change or ambiguous node identity.

The actual cause and an applicable revised endpoint policy therefore remain NULL. The original mesh-admission allowance is not a derived roundoff bound or proof of endpoint equivalence. The strict gate and failed attempt are retained without snapping, clipping, interval extension, extrapolation, normalization or a selected epsilon. No retry or method change follows from this report update; any further source decision remains separately owned by MainSAM.

### Pressure source gap is limited to the named inventory

For the same ten case definitions, the [pressure source review](accepted/wall_receiving/pressure_review.json) accepts a specific source gap with qualifications: the ten records in the exact named primary CFD inventory do not expose a reviewed right-middle pressure-port producer/operator/payload reference. This finding is limited to those inventory fields; it does not establish global absence of pressure data. A separately preserved Salt3 source-only port contract cannot establish producer custody for all ten current cases.

Reusing an earlier combined-port output requires a reviewed bridge binding its current case, time/support, payload hash, producer and operator. The required pressure quantity is thermodynamic static pressure in Pa, with its pressure-area scalar moment, positive port area, original ordered-side ownership/setup/operator and reviewed upper/lower ports. Matching names, coefficients or aliases cannot supply that bridge. An arbitrary common constant pressure datum cancels in a within-model pressure difference; the missing evidence concerns port and source correspondence. Static pressure remains distinct from hydrostatic-reduced pressure, total pressure, traction/work and irreversible pressure loss.

No complete pressure API, actual matched pressure comparison, pressure score or runtime release was accepted by that source review. Canonical CFD bridge source work remains pending, and PAPER-004 remains incomplete. The accepted original scalar comparisons and literal native component/global accounting retain their separate stated limits. These narrow receiving and source gaps neither invalidate the whole model nor establish local physical validation.

## Conditional two-cut static-pressure diagnostic against archived snapshots

The engineering question is whether the existing reduced native model and a distinct archived CFD snapshot give different static-pressure differences at selected right-middle cuts. This bounded diagnostic has four training cases and six previously exposed retrospective cases, with the shared six-case execution assessed once. Thirty archive views do not create thirty independent native cases. It is separate from the accepted original flow/fluid-temperature comparisons and literal native accounting above. This later archived-snapshot diagnostic does not resolve the earlier current-primary port-bridge gap.

### Actual cases, inputs and observation support before the values

Read the [full pressure-case and archived-snapshot context](PRESSURE_CASE_AND_SNAPSHOTS.md), including the preserved comprehensive case/model/BC/input tables, before interpreting the values. The [primary case/input companion](PRIMARY_CASE_AND_INPUTS.md) retains the existing executed native input/CLI/completion identities; the archived CFD snapshots used here have their own source and version context. The same author’s [additive full-context correction](accepted/pressure_e2/CASE_CONTEXT_CORRECTED.md) and [all-ten explicit case-ID mapping](accepted/pressure_e2/MAPPING_DISPOSITION.json) govern the companion: Salt2 uses snapshot7915 with nonNULL direct commitments; Salt3 uses snapshot7618, historical code0095a617 and both typed NULL direct commitments. Native source-list locators Salt3 index1/Salt2 index2 differ from result locators Salt3 row2/Salt2 row1. Source headers and the [original frozen context](accepted/pressure_e2/CASE_CONTEXT.md) remain preserved, with the transposed original context descriptions qualified by that correction; the result table and exact numeric tokens are unchanged. The [coordinator correction verification](accepted/pressure_e2/PRESSURE_E2_CONTEXT_CORRECTION_VERIFICATION.json) and [source/import index](data/PRESSURE_E2_IMPORT.json) retain this history. This source publication does not establish current-primary CFD equivalence.

The [MainSAM snapshot identity reconciliation](accepted/pressure_e2/SAM_PRESSURE_SNAPSHOT_IDENTITY_RECONCILIATION.json) confirms all ten original source-context/result joins by unique case ID, including snapshot label, nested context, worker, source-proof and response references. Original result labels, frozen source records and scoped acceptance remain unchanged; array positions are locators. The additive reader-context correction above concerns the derived Salt2/Salt3 descriptions, whose original text remains preserved.

The [subsequent MainSAM reader-context receiving](accepted/pressure_e2/SAM_PRESSURE_READER_CONTEXT_CORRECTION_RECEIVING.json) separately checks all ten corrected human-readable case headings and their source/input/result associations. It confirms that the earlier reconciliation was limited to JSON equality and did not resolve the original Markdown heading mismatch; the corrected reader context remains preferred before the unchanged pressure table.

| Model or observation category | Actual definition and interpretation limit |
|---|---|
| Status and unknowns | Conditional computational steady reduced native SAM model with 32 fluid sections and 28 coupled cylindrical walls; pressure in Pa, axial velocity in m/s, fluid and layered-wall temperatures in K. No experimental assessment. |
| Equations, geometry and properties | Original mass/momentum/sensible-energy transport, gravity, acceleration and selected friction with reduced radial wall conduction, bulk-film exchange, ambient convection/radiation. Exact dimensions, material laws/units/applicability and retained/omitted terms are in the linked comprehensive per-case tables. Assembled axial-wall transport and full CFD enthalpy/pressure-work equivalence remain unqualified. |
| Sources, BCs and parameters | Case heater magnitudes/allocations, signed supplied cooler duty, ambient, initialization, fixed laws and historically calibrated coefficients retain their source definitions and bounds. No pressure target, fitting or uncertainty estimate is introduced; supplied cooler duty is not predicted capacity. |
| Discretization, time and acceptance | Existing steady mesh/basis, nonlinear/linear controls and reduced numerical gates remain in the case tables and actual completions. Native event 1 is not one simulated second. Instantaneous archived CFD snapshots do not establish common steady, time or storage support; receiver execution wall time is separate. |
| Native pressure observation | Original axial linear finite-element (P1) pressure observation at the reviewed pipe17 source coordinates 0.02322905982692397 m and 0.32802905980692343 m. Within-model sign is upper-cut minus lower-cut static pressure, in Pa. No operator replay is performed here. |
| Archived pressure observation | Thermodynamic static pressure from face interpolation and each ordered port's pressure-area moment divided by that port's own positive area. Original owner/peer sides 14→15, 15→14, 14→13, 13→14 and paired-side gates are retained; reference sign is upper14→15 minus lower14→13. Unequal own areas and volumes are retained without common-area normalization or rescaling. |
| Comparison and limits | The displayed signed discrepancy is the issued native within-model difference minus the issued archived within-model difference, in Pa. Datum cancellation within a model difference does not establish common absolute datum. Observer-declared Pa does not independently qualify the native pressure build or physical applicability; historical source proof does not establish producer-time build qualification. |
| Salt3 and source custody | Salt3 retains its distinct archived historical code version and typed NULL direct case-binding/mesh commitments; later versions do not fill those NULLs. Exact current native case/input/CLI/completion and distinct archived context are supplied in the linked companion before the table. |

### Original pressure observation equations

The [accepted interpretation receiving](accepted/pressure_e2/SAM_PRESSURE_INTERPRETATION_RECEIVING.json) requires editable definitions of the original observation operators. The following equations state those definitions; no operator is evaluated for this paper integration. For native pressure, $s$ is the pipe's source axial coordinate in m; $s_i,s_{i+1}$ are the original bracketing node coordinates, and $p_i^N,p_{i+1}^N$ are their static pressures in Pa. The dimensionless linear weight $\lambda$ defines the original axial P1 observation within that bracket:

$$
\lambda(s)=\frac{s-s_i}{s_{i+1}-s_i},\qquad
p^N(s)=[1-\lambda(s)]p_i^N+\lambda(s)p_{i+1}^N,
\qquad s_i\le s\le s_{i+1}.
$$

For an archived ordered port $j$, $p_f^{\mathrm{face}}$ is its originally interpolated face static pressure in Pa and $a_f$ is the positive face area in m$^2$. Its pressure-area moment $M_j^p$ has units Pa m$^2$; $A_j$ is that port's own positive area in m$^2$. The original static-pressure observation $\bar p_j^A$ in Pa is

$$
M_j^p=\sum_{f\in j}p_f^{\mathrm{face}}a_f,\qquad
A_j=\sum_{f\in j}a_f>0,\qquad
\bar p_j^A=\frac{M_j^p}{A_j}.
$$

Each port retains its own area; the ordered counterpart sides retain their original paired-side gates. The native upper/lower cuts are $s_U,s_L$, and the archived upper/lower ordered ports are $14\to15$ and $14\to13$. Define their within-model differences $\Delta p^N,\Delta p^A$ and the issued signed discrepancy $d_p$, all in Pa:

$$
\begin{aligned}
\Delta p^N&=p^N(s_U)-p^N(s_L),\\
\Delta p^A&=\bar p_{14\to15}^A-\bar p_{14\to13}^A,\\
d_p&=\Delta p^N-\Delta p^A.
\end{aligned}
$$

These definitions preserve upper-minus-lower and native-minus-reference signs. They do not transform static pressure into irreversible loss, establish a common absolute datum, or supply an uncertainty or performance criterion. The exact numeric tokens below are copied from the accepted result rather than obtained by evaluating these equations.

### Literal accepted pressure differences in Pa

The following table transcribes the original hydraulics author's frozen interpretation and its [copied-value field pointers/tokens](accepted/pressure_e2/COPIED_RESULTS.json). The [independent actual review](accepted/pressure_e2/INDEPENDENT_ACTUAL_REVIEW.json) and [MainSAM actual acceptance](accepted/pressure_e2/SAM_PRESSURE_ACTUAL_ACCEPTANCE.json) accept the exact copied conditional artifact and record linkage with limits. The additional [MainSAM interpretation receiving](accepted/pressure_e2/SAM_PRESSURE_INTERPRETATION_RECEIVING.json) accepts the literal reporting note with limits; it predates the additive case-context correction, which governs the preferred companion above. No pressure subtraction, operator replay, averaging, new statistic or independent numerical-accuracy check is performed by the writer.

| Case | Role | Archived snapshot label | Native upper−lower (Pa) | Archived upper−lower (Pa) | Issued signed native−reference discrepancy (Pa) | Result row |
|---|---|---|---|---|---|---|
| salt_1 | training | 7884 | -5906.937763158538 | -5900.390214300893 | -6.54754885764487 | `/cases/0` |
| salt_2 | training | 7915 | -5844.37503533141 | -5855.922017088204 | 11.546981756793684 | `/cases/1` |
| salt_3 | training | 7618 | -5814.097220785901 | -5826.13244895324 | 12.035228167338573 | `/cases/2` |
| salt_4 | training | 10000 | -5779.09064445713 | -5791.4319065670925 | 12.341262109962372 | `/cases/3` |
| salt2_lo5q | retrospective | 10275 | -5855.976378629595 | -5861.4044234381745 | 5.428044808579216 | `/cases/4` |
| salt2_hi5q | retrospective | 9780 | -5832.950417674045 | -5851.10498082962 | 18.154563155575488 | `/cases/5` |
| salt2_lo10q | retrospective | 14805 | -5867.764862605589 | -5871.582538477784 | 3.817675872194741 | `/cases/6` |
| salt2_hi10q | retrospective | 13765 | -5821.6938040881505 | -5837.255268565326 | 15.561464477175832 | `/cases/7` |
| salt4_lo10q | retrospective | 15390 | -5806.972953577293 | -5813.562468937035 | 6.589515359742109 | `/cases/8` |
| salt4_hi10q | retrospective | 15650 | -5752.158233966446 | -5770.026643439897 | 17.86840947345172 | `/cases/9` |

Each `/cases/i` points to that row in the [byte-identical accepted result copy](accepted/pressure_e2/ACCEPTED_RESULT_BYTES.json). The [frozen reporting completion](accepted/pressure_e2/COMPLETION.json) and [coordinator verification](accepted/pressure_e2/PRESSURE_E2_INTERPRETATION_VERIFICATION.json) preserve the ten-row literal transcription and source linkage. The native and archived differences are negative under the declared upper-minus-lower convention. Salt1's issued signed discrepancy is negative; the other displayed discrepancies are positive. These signs describe the direction of conditional disagreement at the selected cuts and supply no physical performance threshold or grade.

### What this diagnostic does and does not establish

The reference remains a distinct archived instantaneous snapshot. Own unequal areas and volumes, version differences and temporal/datum/unit/build limits prevent interpreting this table as current-primary CFD equivalence or independent physical validation. Static pressure includes gravity and acceleration; no decomposition here identifies irreversible loss or assigns the disagreement to friction, geometry or a closure. Full32 physical correspondence and complete enthalpy/work/storage equivalence remain unqualified. Performance ratios, percentages, scores and grades remain NULL, and no fitting or new target was introduced.

The successful e2 attempt and be3e release are consumed, with no remaining authorized attempt or retry. The earlier e1 control-type failure and all issued receipts remain preserved; the [actual receiving](accepted/pressure_e2/ACTUAL_RECEIVING.json), [terminal record](accepted/pressure_e2/TERMINAL.json) and [run completion](accepted/pressure_e2/RUN_COMPLETION.json) retain the process history separately from subsequent acceptance. PAPER-004 remains open. The strict wall HOLD, absent accepted wall values, NULL cause/policy and no-retry decision above remain unchanged. This paper integration opens no underlying native profile, CFD payload, raw field or log and grants no runtime authority.

## Legacy solver acceptance and execution records

The requested and accepted time scheme is Steady in all ten cases; there is no physical timestep to report. The following completion entries record elapsed wall seconds for each original evaluation wrapper. They are not summed as elapsed campaign time and are not pure linear-solver timings.

| Case | Numerical receipt status | Wall [s] | Native accepted | Cleanup | Physical validation |
|---|---|---|---|---|---|
| salt_1 | DECLARED_REDUCED_MODEL_GATES_PASS | 322.372553 | True | True | False |
| salt_2 | DECLARED_REDUCED_MODEL_GATES_PASS | 320.865858 | True | True | False |
| salt_3 | DECLARED_REDUCED_MODEL_GATES_PASS | 326.033163 | True | True | False |
| salt_4 | DECLARED_REDUCED_MODEL_GATES_PASS | 319.763753 | True | True | False |
| salt2_lo5q | DECLARED_REDUCED_MODEL_GATES_PASS | 317.495201 | True | True | False |
| salt2_hi5q | DECLARED_REDUCED_MODEL_GATES_PASS | 312.324221 | True | True | False |
| salt2_lo10q | DECLARED_REDUCED_MODEL_GATES_PASS | 314.425455 | True | True | False |
| salt2_hi10q | DECLARED_REDUCED_MODEL_GATES_PASS | 308.038356 | True | True | False |
| salt4_lo10q | DECLARED_REDUCED_MODEL_GATES_PASS | 314.688821 | True | True | False |
| salt4_hi10q | DECLARED_REDUCED_MODEL_GATES_PASS | 312.147305 | True | True | False |

These statuses admit the declared reduced outputs under their original gates. They do not assess every closure or demonstrate CFD reproduction. Nonlinear stopping, mesh sensitivity and conservation answer different questions; a small reduced balance can coexist with appreciable temperature discrepancy.

## Legacy fitting method, observed errors and uncertainty

The original deterministic bounded coordinate-poll fit varied beta and eta only. It used engineering-scaled flow and fluid-temperature errors with case/family balancing; absent or rejected observations were unavailable, never zero errors. The frozen temperature scales came from historical six-point ranges, not measurement standard deviations. Leave-one-nominal-out variation describes sensitivity to training membership with prior model-development exposure, not independent statistical samples or coefficient confidence intervals.

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/assessment_metrics_01/training_replay_01/README.md`

The coordinate-poll fit selected $\beta=0.4214328637393796$ and $\eta=1.774810169339359$. The same pair was used for the six fixed test predictions. All ten cases passed the original declared reduced-model checks. That numerical result allows their inputs and supported observations to be received; it does not establish close CFD agreement.

Let $e_i=\widehat y_i-y_i$ be model prediction minus its assessed reference. Flow errors have units kg/s and temperature errors have units K. For $N$ observations within one family, root mean square error is

$$
\mathrm{RMSE}=\sqrt{\frac{1}{N}\sum_{i=1}^{N}e_i^2}.
$$

The following values are copied from the issued statistics; no calculation or scoring was repeated for this draft.

| Dataset and available observation | Observations | RMSE | Units | Provenance |
|---|---:|---:|---|---|
| Four nominal cases: flow |4|0.000794715488|kg/s|Reconstructed after freeze using the unchanged original scorer|
| Four nominal cases: fluid temperature |14|4.525723449|K|Same training reconstruction|
| Six heater-power cases: flow |6|0.00087370774|kg/s|Stored original assessment rows|
| Six heater-power cases: fluid temperature |12|9.2191505|K|Stored original assessment rows|

The available test rows overpredict their references: reported mean signed errors are 0.00077544476 kg/s for flow and 8.8447369 K for fluid temperature. The larger reported test temperature error is a warning for the supported comparison. Training and test stations, sample counts, operators and time windows differ, so these two RMSE values do not by themselves isolate generalization error or define a prediction interval. The dimensionless weighted optimization objective is a separate quantity, not a percentage error.

The training reconstruction exactly reproduced the published objective without refitting. Its residual rows were newly reconstructed after freeze, rather than recovered from a producer-published training-error table. Its preservation step also physically hashed test-bearing parent files while logically decoding and scoring only training responses. That distinction is retained in the provenance clarification:

[Training reconstruction: physical hash access and logical response use](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/assessment_metrics_01/training_replay_01/PROVENANCE_ADDENDUM.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/assessment_metrics_01/training_replay_01/PROVENANCE_ADDENDUM.md`

### Legacy per-case supported flow and temperature errors

These are copied stored descriptive statistics, with signed bias defined as prediction minus reference. The training rows were reconstructed after freeze with the original scorer; test rows were already stored. Displayed per-case values are rounded to nine significant digits; preserved CSV values are unchanged. Family counts and operator differences prevent interpreting them as identical sampling. Native units remain separate. The actual case tables precede these results; no new scoring is performed.

#### Four nominal training cases

| Case | Family [unit] | n | Bias | RMSE | Maximum absolute error |
|---|---|---|---|---|---|
| salt_1 | flow [kg/s] | 1 | -0.000289388914 | 0.000289388914 | 0.000289388914 |
| salt_1 | fluid_temperature [K] | 2 | 1.92150044 | 2.00731141 | 2.50213385 |
| salt_2 | flow [kg/s] | 1 | 0.000629753232 | 0.000629753232 | 0.000629753232 |
| salt_2 | fluid_temperature [K] | 4 | 4.32420429 | 4.33119742 | 4.68689688 |
| salt_3 | flow [kg/s] | 1 | 0.000829781411 | 0.000829781411 | 0.000829781411 |
| salt_3 | fluid_temperature [K] | 4 | 4.92122489 | 4.92770383 | 5.28895297 |
| salt_4 | flow [kg/s] | 1 | 0.00116508307 | 0.00116508307 | 0.00116508307 |
| salt_4 | fluid_temperature [K] | 4 | 5.15293302 | 5.16056382 | 5.55665276 |

#### Six retrospective tests

| Case | Family [unit] | n | Bias | RMSE | Maximum absolute error |
|---|---|---|---|---|---|
| salt2_hi10q | flow [kg/s] | 1 | 0.000895629597 | 0.000895629597 | 0.000895629597 |
| salt2_hi10q | fluid_temperature [K] | 2 | 10.854216 | 10.8713872 | 11.464999 |
| salt2_hi5q | flow [kg/s] | 1 | 0.000941944823 | 0.000941944823 | 0.000941944823 |
| salt2_hi5q | fluid_temperature [K] | 2 | 12.0467958 | 12.071065 | 12.8118591 |
| salt2_lo10q | flow [kg/s] | 1 | 0.000277566912 | 0.000277566912 | 0.000277566912 |
| salt2_lo10q | fluid_temperature [K] | 2 | 6.12181018 | 6.15664977 | 6.77585643 |
| salt2_lo5q | flow [kg/s] | 1 | 0.000348561361 | 0.000348561361 | 0.000348561361 |
| salt2_lo5q | fluid_temperature [K] | 2 | 6.60957976 | 6.64986919 | 7.34048037 |
| salt4_hi10q | flow [kg/s] | 1 | 0.00147948593 | 0.00147948593 | 0.00147948593 |
| salt4_hi10q | fluid_temperature [K] | 2 | 11.0958629 | 11.1092886 | 11.6418663 |
| salt4_lo10q | flow [kg/s] | 1 | 0.000709479961 | 0.000709479961 | 0.000709479961 |
| salt4_lo10q | fluid_temperature [K] | 2 | 6.34015685 | 6.3653244 | 6.90563521 |

No measurement-noise distribution, input covariance or calibrated discrepancy distribution is supplied. Reference temporal support and observation operators differ. Mesh sensitivity, calibration-member sensitivity and reference discrepancy therefore cannot be combined into a probability-based uncertainty band without another justified model.

## Secondary legacy performance evidence

The error tables above quantify supported observations; they do not supply universal pass/fail tolerances for a physical loop. The following evidence statuses grade what can presently be assessed. They are descriptive reporting categories, not new numerical gates, arbitrary letter grades or probability statements. PAPER-006 froze qualified reporting definitions; no arbitrary performance criteria or physical-error tolerance was introduced. The accepted primary section uses literal flow groups and individual temperature pairs.

| Quantity | Current evidence grade | Supported use / next requirement |
|---|---|---|
| Mass circulation | Quantified computational discrepancy | All four training and six retrospective cases have admitted flow errors; operator/window caveats remain. A local-pressure fidelity claim needs matched ports and mechanical accounting. |
| Fluid temperature | Quantified computational discrepancy | All ten cases have supported rows with differing counts/operators. Training reconstruction and stored test rows retain distinct provenance; no common-window generalization estimate. |
| Wall temperature | Strict receiving rejected; matched assessment incomplete | One saved-wall receiving attempt failed interval support before CFD endpoint comparison; endpoint equivalence and cause remain unestablished. No accepted wall values/score. Missing cooler wall states stay unavailable. |
| Regional fluid-to-wall heat | Descriptive grouped diagnostic | Sixteen inner groups per case have signed comparison rates; no new physical error threshold or independently resolved 28-wall comparison. |
| Cap heat | Descriptive grouped diagnostic | Four sink groups per case are compared separately; local branch temperature and source-boundary equivalence remain unqualified. |
| Static pressure and distributed wall term | Native accounting and conditional archived-snapshot static-Pa diagnostic | Exact ten-row copied pressure artifact accepted with limits; current-primary port equivalence and irreversible-loss assessment remain unqualified. No score, fit or physical-validation claim. |
| Cooler capacity | Imposed boundary | Duty is supplied, so this is not a prediction grade. |
| Reduced conservation and convergence | Original numerical gates assessed | Original case acceptance remains separate from implementation proof, CFD agreement and physical validation. |

A useful assessment can therefore report flow/temperature errors and inspect grouped heat/pressure diagnostics now. It must leave unavailable wall, local-loss and complete-path conclusions open. No result has been promoted from an imposed input or a numerical receipt into independent physical validation.

## Section heat-transfer and heat-loss pathways

The actual cases, stacks and boundary laws above define where heat can move. Solid heating is applied in specified heater annuli; the quartz test section has its own source. Coupled walls exchange heat with the fluid through the native film treatment, conduct radially through the selected layers, and reject heat through exterior convection and radiation. The cap sinks instead connect solved core-fluid temperature directly to ambient through their grouped transport law. Prescribed cooler removal enters the fluid ledger and is not an independently predicted heat-exchanger capacity.

The accepted local comparison groups are the available shared reporting units. They are not a newly proven one-to-one match between every physical CFD section and every native wall. The table gives exact issued group membership from the saved heat comparison, with compact display IDs used in the figure. Per-case rows remain authoritative; a physical32 mapping and conservative full path ledger remain NULL/unqualified in the received PAPER-003 source-only schemas. No source area, nearest coordinate or name similarity is used to create a new match.

| Display ID | Path family / group | Native section membership |
|---|---|---|
| I01 | inner / pipe_00 | pipe_00 |
| I02 | inner / pipe_02_fit_in | pipe_02_fit_in |
| I03 | inner / pipe_02_fit_out | pipe_02_fit_out |
| I04 | inner / pipe_02_quartz | pipe_02_quartz |
| I05 | inner / pipe_04 | pipe_04 |
| I06 | inner / pipe_05 | pipe_05 |
| I07 | inner / pipe_06__pipe_07__pipe_08__pipe_09 | pipe_06, pipe_07, pipe_08, pipe_09 |
| I08 | inner / pipe_12__pipe_13__pipe_14 | pipe_12, pipe_13, pipe_14 |
| I09 | inner / pipe_15 | pipe_15 |
| I10 | inner / pipe_16__pipe_17__pipe_18 | pipe_16, pipe_17, pipe_18 |
| I11 | inner / pipe_19 | pipe_19 |
| I12 | inner / pipe_20 | pipe_20 |
| I13 | inner / pipe_21__pipe_22__pipe_23 | pipe_21, pipe_22, pipe_23 |
| I14 | inner / pipe_24__pipe_25__pipe_26__pipe_27 | pipe_24, pipe_25, pipe_26, pipe_27 |
| I15 | inner / pipe_28 | pipe_28 |
| I16 | inner / pipe_29 | pipe_29 |
| C01 | direct_cap / pipe_05 | pipe_05 |
| C02 | direct_cap / pipe_15 | pipe_15 |
| C03 | direct_cap / pipe_19 | pipe_19 |
| C04 | direct_cap / pipe_29 | pipe_29 |

The [machine-readable group map](data/COMPARISON_GROUPS.json) and [all signed case/group rates](sources/heat/SIGNED_HEAT_COMPARISON.csv) retain CFD patch membership, signs and watts. The following common model-path table identifies what each quantity means before the numerical heat comparison.

| Region or path | Model treatment and output | Interpretation limit |
|---|---|---|
| Main and quartz heaters | Specified solid volumetric generation; solved split toward fluid and exterior | Input generation is not an independently predicted heat rate. |
| Ordinary, fitting, quartz and heater walls | Layered radial conduction, native bulk film, exterior convection and T4 radiation | Equivalent radial conductivity is not intrinsic material conductivity; assembled axial connectivity remains unqualified. |
| Eleven folded side-wall paths | Already included in equivalent wall terms and exterior aggregates | Adding them as new parallel losses would double count them. |
| Seven cap surfaces / four sinks | Four beta-scaled core-fluid-to-ambient paths | Four predictions do not resolve seven independent cap temperatures or heats. |
| Cooler sections | Supplied signed fluid sink; core sections10/11 lack native wall/film states | Integral duty agreement does not qualify local wall flux, cooler skin temperature or independent capacity. |
| Other axial/branch/storage paths | Explicit fluid_conduction=false and wall dim_wall=1; Steady execution | Selected inputs and documented intent do not prove the exact assembled historical wall operator; no transient storage inference. |

## Legacy regional heat comparison for all four training and six retrospective tests

The case/model/BC tables above and paired CFD case routes control these results. Positive inner transfer is fluid to wall: SAM is minus stored wall-to-fluid heat, while CFD is outward native heat.q integrated on its named patches. Multiple SAM sections share a CFD group; there are sixteen shared inner groups, not 28 independent wall observations. Direct-cap rates remain a separate four-path family. The published tables below are copied without refitting or recomputing scientific fields.

### Definitions and signs

Let $Q_{S,g}$ and $Q_{C,g}$ be the SAM and CFD heat-transfer rates for shared group $g$, in watts. For inner groups, positive heat transfer is fluid to wall. The SAM quantity is minus the stored wall-to-fluid rate, summed only over the sections assigned to that group. The CFD quantity is the outward native heat.q integral over its assigned patches. Direct-cap rates are positive from fluid to ambient and are reported independently.

Here N is the number of groups in that family; D_MA and D_max [W] are the mean and maximum absolute differences.

$$
\Delta Q_g=Q_{S,g}-Q_{C,g},\qquad
D_{\mathrm{MA}}=\frac{1}{N}\sum_{g=1}^{N}|\Delta Q_g|,\qquad
D_{\max}=\max_g|\Delta Q_g|.
$$

Here $D_{\mathrm{MA}}$ is the mean absolute numerical difference and $D_{\max}$ is the largest absolute numerical difference, both in watts. They describe the supplied computational quantities; neither is a physical error estimate, a new training objective or an acceptance score. The signed sums below are taken within each path family. Inner and direct-cap totals are never added to construct a new global heat budget.

### Sixteen shared inner-wall groups

The table summarizes all sixteen groups per case. Negative signed inner totals mean that the selected heated/cooled wall groups transfer net energy into the fluid under the chosen sign convention; they are not negative exterior heat losses. A net sum may hide offsetting local differences, so the mean and maximum absolute differences are also reported. Full group membership and signed values remain in the CSV.

| Case | Case use | CFD checkpoint (s) | Σ SAM (W) | Σ CFD (W) | Σ ΔQ (W) | Mean absolute ΔQ (W) | Max absolute ΔQ (W) |
|---|---|---:|---:|---:|---:|---:|---:|
| salt_1 | training | 7884 | -148.631959 | -147.365273 | -1.266686 | 0.251346 | 0.775726 |
| salt_2 | training | 7915 | -152.017478 | -159.895026 | 7.877548 | 0.492347 | 1.912095 |
| salt_3 | training | 7618 | -168.078986 | -177.001139 | 8.922153 | 0.557635 | 2.036123 |
| salt_4 | training | 10000 | -188.640425 | -198.595166 | 9.954741 | 0.622171 | 2.140601 |
| salt2_lo5q | retrospective test | 10275 | -144.675810 | -149.402780 | 4.726970 | 0.320210 | 1.020520 |
| salt2_hi5q | retrospective test | 9780 | -159.351318 | -170.697372 | 11.346054 | 0.709128 | 2.917886 |
| salt2_lo10q | retrospective test | 14805 | -137.326130 | -141.093474 | 3.767343 | 0.271049 | 0.971287 |
| salt2_hi10q | retrospective test | 13765 | -166.677577 | -177.117767 | 10.440190 | 0.652512 | 2.550098 |
| salt4_lo10q | retrospective test | 15390 | -170.398178 | -176.731479 | 6.333301 | 0.404959 | 1.179557 |
| salt4_hi10q | retrospective test | 15650 | -206.837624 | -219.966184 | 13.128559 | 0.820535 | 2.918215 |

### Four direct-cap paths

These are the reduced model's direct fluid-to-ambient cap paths and their separately mapped CFD patches. SAM gives a lower summed cap rate than CFD in every case in this table. That is a descriptive difference between the two defined paths; it does not establish an identified end-loss resistance or justify changing the fitted model.

| Case | Σ SAM caps (W) | Σ CFD caps (W) | Σ ΔQ caps (W) | Mean absolute ΔQ (W) | Max absolute ΔQ (W) |
|---|---:|---:|---:|---:|---:|
| salt_1 | 13.030368 | 20.648981 | -7.618613 | 1.904653 | 4.383050 |
| salt_2 | 15.669436 | 23.418021 | -7.748585 | 1.937146 | 4.725853 |
| salt_3 | 17.312167 | 25.945194 | -8.633026 | 2.158257 | 5.239671 |
| salt_4 | 19.416199 | 29.289126 | -9.872927 | 2.468232 | 5.916973 |
| salt2_lo5q | 15.145369 | 23.023381 | -7.878013 | 1.969503 | 4.721066 |
| salt2_hi5q | 16.185544 | 23.742589 | -7.557045 | 1.889261 | 4.696233 |
| salt2_lo10q | 14.612785 | 22.284824 | -7.672038 | 1.918010 | 4.576041 |
| salt2_hi10q | 16.694073 | 24.790516 | -8.096443 | 2.024111 | 4.960915 |
| salt4_lo10q | 18.096825 | 27.484039 | -9.387214 | 2.346804 | 5.615436 |
| salt4_hi10q | 20.690730 | 31.285309 | -10.594579 | 2.648645 | 6.226906 |

Full signed rates and group membership: [200-row CSV](sources/heat/SIGNED_HEAT_COMPARISON.csv). A small preview follows; all rates are watts. The original accepted report and export receipt identify arithmetic, original input joins and independent receiving: [heat_result_report](sources/heat_result_report.md) (source S006).

| case_id | path_kind | group_id | Q_SAM_W | Q_CFD_W | Delta_SAM_minus_CFD_W |
|---|---|---|---|---|---|
| salt_1 | inner | pipe_00 | 7.07681558 | 7.04244366 | 0.0343719212 |
| salt_1 | inner | pipe_02_fit_in | 0.907827884 | 0.917252485 | -0.00942460062 |
| salt_1 | inner | pipe_02_fit_out | 0.907963967 | 0.914076356 | -0.00611238956 |

The smaller summed SAM cap rate in each case identifies a discrepancy in the declared comparison. It does not isolate a missing resistance: the four-sink reduction uses core temperatures while local branch/cap temperatures and boundary-operator equivalence remain unresolved. No new target or coefficient update follows from this transcription.

### Legacy heat-transfer differences across all ten cases

The actual case/model/BC tables above control every row. The figure displays the issued legacy-lane signed difference, SAM minus CFD, in watts for each shared group; it performs no new field extraction or scoring. Rows preserve the four training cases followed by all six retrospective tests. Left columns I01–I16 are the shared inner-wall groups; right columns C01–C04 are the separate cap paths defined in the group map. Positive values mean larger SAM fluid-to-wall or fluid-to-ambient transfer under that family’s sign convention. A common color scale compares magnitudes but does not make the two families additive or statistically independent.

![Legacy-lane signed regional heat-transfer differences in watts for all four training and six retrospective cases. Source: issued SIGNED_HEAT_COMPARISON.csv; display groups: COMPARISON_GROUPS.json. Color shows descriptive computational differences, not physical error bounds.](figures/heat_difference.svg)

The cap and inner groups retain different physical meanings. Interpret their patterns using the pathway table and unresolved branch-temperature/operator qualifications, rather than treating a uniform color as a fitted local resistance. The [plot receipt](data/FIGURE_RECEIPT.json) identifies its source hash and programmatic layout checks; the figure has not been visually inspected.

## Legacy pressure differences, friction and buoyancy

For axial coordinate s [m], length L [m], static pressure p [Pa], density rho [kg/m3], velocity u [m/s], viscosity mu [Pa s], diameter Dh [m] and vertical tangent tz, define static difference Delta p, signed gravity G, selected wall term W, acceleration A and diagnostic remainder R, all in pascals:

$$
\Delta p=p(0)-p(L),\quad G=\int_0^L\rho(-9.81t_z)ds,\quad W=\int_0^L\frac{32\eta\mu u}{D_h^2}ds,\quad A=\int_0^L\rho u\frac{du}{ds}ds,
$$

$$
R=\Delta p+G-W-A.
$$

Static pressure difference includes gravity and acceleration; it is not irreversible friction loss. R is a reconstructed diagnostic, not the assembled native momentum residual or a new convergence criterion. Variable-density acceleration is not generally an endpoint dynamic-pressure difference.

The historical master’s models use separate developing-flow multipliers, leg corrections and bend/contraction/expansion terms. Their pressure budgets retain their own case/source definitions and cannot be presented as native SAM budgets. Global terms without a supported section allocation stay unallocated. The diagnostic below is copied from the issued native table; it does not infer measured CFD irreversible loss from Cartesian traction.

### Legacy native Salt2 pressure budget

The Salt2 case/model/BC and exact input table above controls this fixed nominal example. It is not selected for the smallest error. The table separates static pressure, gravity, selected distributed wall resistance and acceleration, all in Pa, using the definitions above. The linked CSV retains all 320 rows for all ten cases; these rows are diagnostic reconstructions and add no new acceptance gate.

| Component | p0−pL [Pa] | Gravity G [Pa] | Selected wall W [Pa] | Acceleration A [Pa] | Diagnostic R [Pa] |
|---|---:|---:|---:|---:|---:|
| pipe_00 | 5854.3122 | -5849.1137 | 5.1986057 | -0.00011444759 | 1.612754e-05 |
| pipe_01 | 22.098105 | -22.078431 | 0.019673865 | 1.5338606e-12 | -1.1241783e-09 |
| pipe_02_fit_in | 600.02853 | -599.37346 | 0.65508514 | -1.7992418e-05 | 4.4585193e-07 |
| pipe_02_quartz | 3543.7881 | -3539.9093 | 3.8789029 | -0.00012130151 | 4.040707e-05 |
| pipe_02_fit_out | 600.13408 | -599.47554 | 0.65855997 | -1.7928558e-05 | 4.4536672e-07 |
| pipe_03 | 22.102468 | -22.082677 | 0.019791722 | -3.8000015e-12 | -1.6715675e-09 |
| pipe_04 | 6837.3758 | -6831.2351 | 6.1407568 | -0.00013238714 | 2.2233258e-05 |
| pipe_05 | 347.07178 | -346.62885 | 0.44302109 | -0.00010343128 | 1.2689476e-05 |
| pipe_06 | 1.8855154 | 0 | 1.8855551 | -3.9856494e-05 | 9.9246505e-08 |
| pipe_07 | -37.593982 | 37.777778 | 0.18379941 | -3.8758161e-06 | 1.9152932e-09 |
| pipe_08 | -799.07357 | 801.05892 | 1.9853999 | -4.2217066e-05 | -5.3549959e-06 |
| pipe_09 | -583.28027 | 584.73776 | 1.4577016 | -0.00021001634 | 5.6318742e-07 |
| pipe_10 | -1838.3517 | 1843.115 | 4.7647987 | -0.0013508687 | -0.00011990057 |
| pipe_11 | -584.52281 | 586.09419 | 1.5715935 | -0.00020903091 | -2.1639786e-06 |
| pipe_12 | -808.99076 | 811.17878 | 2.1880623 | -4.0329313e-05 | -1.2257113e-06 |
| pipe_13 | -37.68226 | 37.883272 | 0.20101585 | -3.7118508e-06 | -4.4451679e-10 |
| pipe_14 | 2.0663447 | 0 | 2.0663817 | -3.7118592e-05 | 1.0663811e-07 |
| pipe_15 | -347.23003 | 347.71898 | 0.48909141 | -0.0001222886 | -1.6520013e-05 |
| pipe_16 | -5387.2975 | 5392.6894 | 5.3919793 | -9.6356157e-05 | -1.6795739e-05 |
| pipe_17 | -6735.1843 | 6741.9608 | 6.7766215 | -0.00012027113 | -1.8078001e-05 |
| pipe_18 | -5388.9947 | 5394.4451 | 5.4505121 | -9.56545e-05 | -1.6642787e-05 |
| pipe_19 | -347.44132 | 347.941 | 0.49980572 | -0.00010136543 | -2.2980514e-05 |
| pipe_20 | 0.61537299 | 0 | 0.61538539 | -1.2407039e-05 | 1.1912005e-08 |
| pipe_21 | 1.5110384 | 0 | 1.5110641 | -2.5851373e-05 | 1.3427005e-07 |
| pipe_22 | 38.115301 | -37.907989 | 0.20731257 | -8.079273e-07 | 4.4921974e-10 |
| pipe_23 | 1551.2677 | -1547.0696 | 4.1971038 | 0.0010459737 | -9.8115709e-05 |
| pipe_24 | 1548.6224 | -1544.6346 | 3.9869323 | 0.0010495037 | -0.00021228979 |
| pipe_25 | 1538.0754 | -1534.3001 | 3.7745461 | 0.0010446446 | -0.0002602648 |
| pipe_26 | 37.907776 | -37.729581 | 0.17819312 | 1.2312385e-06 | -4.4601507e-10 |
| pipe_27 | 1.3198835 | 8.7180054e-15 | 1.3199123 | -2.9015131e-05 | 1.209285e-07 |
| pipe_28 | 0.51126021 | 0 | 0.51127389 | -1.3691371e-05 | 1.0315592e-08 |
| pipe_29 | 346.83333 | -346.39998 | 0.4334509 | -0.00010812631 | 3.4834135e-06 |

Complete [native pressure CSV](sources/pressure/NATIVE_PRESSURE_BUDGETS.csv), with the preceding table as its preview. On vertical pipe_00, gravity nearly balances static pressure; horizontal pipe_06 instead has zero gravity. Their static differences should therefore not be compared as friction losses. The issued [pressure report](sources/pressure/PRESSURE_LOSS_DISTRIBUTIONS.md) retains original provenance and limits.

Pressure formulations and current source-defined coverage: [pressure_current](sources/pressure_current.md) (source S011); historical model assumptions before those comparisons: [master_case_table](sources/master_case_table.md) (source S009). The comparison retains the unresolved P6 name rather than substituting C6 or F6.

## Histories, failures and the retained decision

The original finite searches and their rejected cases remain evidence. A native executable reaching finality can still fail a fluid-temperature-domain gate; an operational wrapper failure is different from a rejected scientific state. Later reports do not erase either category or loosen the original tolerances.

The December14 directional study has its own sixteen executed cases, boundary records and gates, linked before its outcomes below. Its case family changes coefficient directions and is separate from the ten-case retained comparison.

Read [axis_case_table](sources/axis_case_table.md) (source S013) before the directional-study outcome; full results and failure rows are in [axis_study](sources/axis_study.md) (source S012).

The issued directional-study decision retains the original coefficient pair: fourteen of sixteen cases passed the study gates, while two Salt1 states failed the original property-domain gate after accepted native execution. Neither admitted change improved the saved training objective. The six retrospective tests were not reassessed by that directional study. These finite results do not establish a global optimum.

Before interpreting the distinct operational failure, read its [actual full case/model/BC table](sources/failures/CASE_RECORD.md), [executed input](sources/failures/input.i), [runtime configuration](sources/failures/CONFIG_RESOLVED.json), [native command](sources/failures/command.json) and [original completion](sources/failures/completion.json). The source-linked [failure trace](sources/failures/failure_trace.json) preserves exact original identities and review receipts. It is a different Salt1 invocation from the accepted retained case above.

That original operational completion remains NATIVE_PROCESS_REJECTED. The saved diagnosis records a helper thread disappearing during a process snapshot while the main process identity and expected arguments were present. This is consistent with a finalization race, but it does not qualify the missing external post-MPI endpoint or make the original invocation accepted. Later empty-argument diagnostics arose during teardown and are not substituted as the initial cause. Missing native result files remain missing; no retry or result reclassification follows from this report.

The older report preserves held CFD full-frame recoveries, rejected native/calibration states and historical master-model failures. Their actual cases, controls and explanations remain in [report_model_equations](sources/report_model_equations.md) (source S004); no unsupported failed-case values are promoted into this report. The current source inventory is complete, not an active unfinished campaign.

## Remaining evidence and what can continue

Independent branch dimensions and connectivity, conservative core-to-branch transport, and cold-temperature property/phase applicability remain missing for selecting a new thermal architecture. This is a source-specific scientific HOLD. It does not prevent reporting accepted computations, preserving inputs or resolving source documentation. MainSAM retains authority over scientific selection, budgets and release.

The defensible current use is inspection of the declared model’s conditional responses and regional discrepancies. Independent cooler prediction, physically qualified local wall/pressure equivalence, full energy correspondence and uncertainty intervals need separate evidence. Report completion and a successful LaTeX build establish documentation readiness only; they do not resolve those scientific limits.

## Incomplete analysis and coordinated next actions

The all-ten scope is fixed. Existing supported results are published here without claiming that the physical-section analysis is complete. The operational Sol coordinator receives the following missing deliverables; MainSAM alone authorizes scientific runtime and budgets, and the writer alone integrates reviewed material into this checkout.

| Task | Required next deliverable | Current limit in this paper |
|---|---|---|
| PAPER-001 | Source definitions frozen; independent review pending | MainSAM selected three primary terminal lanes and a secondary legacy lane; original18training/18test flow-fluidT rows, no new admission/scoring. |
| PAPER-003 | Source-supported physical-section/path crosswalk and conservative per-case ledger, including explicit NULL/unallocated terms | Issued16-inner/four-cap groups and source-only ledger schemas are received; physical32 mapping and unmatched evaluated quantities remain NULL. Full film/conduction/exterior/storage/branch ledger is incomplete. |
| PAPER-004 | Matched hydraulic metrics and mechanical/pressure decomposition across all ten | Conditional ten-case static-Pa comparison to distinct archived snapshots accepted as a copied diagnostic only. Current-primary CFD equivalence and irreversible loss remain unqualified; task stays open. |
| PAPER-005 | Matched fluid/wall profile and heat-loss-share assessment | One strict saved-wall receiving attempt rejected before CFD endpoint comparison; no accepted wall values. Endpoint equivalence, cause and revised policy remain unestablished; no retry selected. |
| PAPER-006 | Qualified definitions and actual scalar receiving accepted | Source-group flow metrics and individual temperature pairs are copied from the immutable result; no relative/diagnostic/physical-validation promotion. |
| PAPER-007 | Immutable saved-scalar evaluation completed and received | RESULTS/COMPLETION and MainSAM receiving are preserved; writer only transcribes outputs. Remaining non-scalar analysis is separate; no rerun. |

The writer’s exact coordination request, task ACK and publication receipt are retained with the author request bundle. Each incoming analysis must identify its actual case, input/config/CLI/completion, physical support, signs/units, exposure and evidence limits. Unavailable quantities remain explicit rather than receiving plausible values. This working-paper status allows useful source publication while the named assessment work proceeds.

## Sources, reproducibility and publication

The active author-selected source is GitHub Andresfierro231/sam-report. The original main.tex is preserved in Git history and history/initial_main.tex. The earlier blocked Overleaf route and issued local technical report are historical evidence, not current publication dependencies. SOURCE_INDEX.md/JSON preserve exact original paths, compact copies and hashes; TECHNICAL_REPORT.md is the prior issued existing-evidence report, including its historical status statements. MODEL_AND_INPUTS.md and inputs/ preserve the runnable historical standalone decks separately from portable include reconstructions.

Run python3 tools/present_actual_scalars.py to transcribe accepted scalar outputs without evaluating them, and python3 tools/plot_heat_difference.py to reproduce the figure from the issued CSV, python3 tools/render_latex.py to render this Markdown into native LaTeX, and bash build.sh to compile. These operations do not launch SAM/CFD or recompute the original scores. The checked PDF is paper.pdf; build receipts record actual compiler identity. Visual PDF/image inspection requires separate named approval.

## References

[R1] Argonne National Laboratory. [System Analysis Module program description](https://www.anl.gov/nse/system-analysis-module). Accessed December17,2026. Used for SAM’s purpose, framework and component capabilities, not validation of this loop.

[R2] Rui Hu and colleagues. [SAM User’s Guide](https://publications.anl.gov/anlpubs/2025/05/196122.pdf), ANL/NSE-19/18 Rev.2, April2025, Sections4.4.1–4.4.3. Used as documented interface intent, not source-to-binary proof for the January2025 lite package.
