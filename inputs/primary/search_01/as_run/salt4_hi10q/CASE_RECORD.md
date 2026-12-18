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
