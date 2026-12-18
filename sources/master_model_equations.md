# Master's model forms: equations, thermal paths and evidence limits

December 11, 2026. Owner: Trident SAM–CFD comparison. This is a source comparison of existing definitions and accepted compact records; it introduces no simulation, parameter fit or ranking.

The engineering question is which assumptions change when the global, section-dependent and localized master's models are compared with the native SAM baseline. The evidence supports eleven named master's configurations. It does **not** establish the author's requested “P6” as an alias: C6 names the no-junction reference, while F6 names a hydraulic correction used by several P2/P4 configurations. A separate P6 formula remains a precise source gap pending a candidate identifier or manuscript passage.

## Model and boundary definitions before outcomes

The controlling crosswalk and replay conventions are:

[names](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/master_form_name_check_01/SOURCE_FINDING.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/master_form_name_check_01/SOURCE_FINDING.md`

[replay](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/models/master_replay/README.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/models/master_replay/README.md`

| Item | Global/section-map C/P models | Localized models | Native SAM comparison boundary |
|---|---|---|---|
| Physical status and purpose | Computational steady single-stream natural-circulation reduction; assess closure transfer across heating conditions | Same loop question with separate radial wall/surface heat paths | Separate computational pipe/wall reduction; no assertion of exact historical-form port |
| Unknowns | Circulation mass flow and periodic bulk-fluid temperatures; algebraic thermal-path diagnostics | Same circulation and bulk temperatures plus inner/outer wall and insulation-surface states | Pressure, axial velocity, fluid and cylindrical solid temperatures |
| Balances retained | Constant loop mass flow; buoyancy versus distributed/local pressure loss; periodic energy march | Same plus wall-to-fluid/exterior radial balances | Native steady continuity/momentum/sensible-energy and radial wall equations |
| Geometry and material evidence | Retained source physical sections, diameters, Jin fluid/material laws and scenario settings; original complete historical as-run revision unavailable | Same retained geometry, intact 1.40 in (35.56 mm) insulation; no axial solid conduction in selected configuration | Different transformed source geometry and equivalent wall stacks; comparison is conditional |
| Heating | C5 source heater fraction 0.989703290269; other listed forms unity; actual heater/test magnitudes are case inputs | Selected source at outer wall, not a fluid source; original heater/test inputs retained | Solid annular volumetric generation; not automatically the same source operator |
| Cooling/ambient | Historical lane: setup-driven air-side exchanger and source scenario ambient; known-duty lane: declared cooler removal, heating and ambient supplied | Same two explicitly named lanes | Fixed cooler duty supplied in first native comparison; no imposed target flow/temperature |
| Fixed versus fitted | Geometry/property laws and source declarations fixed; global thickness factor 0.08 or declared section map empirical; hydraulic multipliers fixed replay settings with historical development exposure | Fixed setup-junction conductances; empirical total bridge 2.5 W/K; hydraulic factor 0.60 or 1.10 distinct from bridge | Shared fitted beta and eta belong to separate native training; no new coefficients estimated here |
| Discretization/time | Refined axial sections and sensor splits; current corrected-grid replay is not identical historical discretization | Representative case maximum spacing 0.01875 m; numerical cells do not add new physical streams | Finite-element mesh differs; entry reset conventions cannot be assumed identical |
| Initial/boundary interpretation | 0.015 kg/s and 459 K are neutral numerical guesses, not prescribed flow or temperature boundaries | Same guesses | Native case controls remain separately owned |
| Numerical gates | Bracketed pressure/temperature roots; strict periodicity ≤1e−6 K, global heat residual ≤0.01 W, source closure and owned process/cleanup | Same plus radial wall residual ≤0.01 W | Distinct native convergence and receiving gates; no blanket cross-solver acceptance |
| Evidence limit | Replayed configuration is fixed, not newly fitted or blindly validated | Junction allocation/code-versus-manuscript discrepancy below | Native film source body and complete enthalpy/internal-energy parity are not established here |

Exact representative executed case, configuration, sources, numerical controls and limits (before any cost statement):

[case](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/master_two_fixed_studies_03/Localized-0.60__historical-source__salt_3/worker/result/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/master_two_fixed_studies_03/Localized-0.60__historical-source__salt_3/worker/result/CASE_RECORD.md`

[configuration](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/master_two_fixed_studies_03/Localized-0.60__historical-source__salt_3/worker/result/CONFIGURATION.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/master_two_fixed_studies_03/Localized-0.60__historical-source__salt_3/worker/result/CONFIGURATION.json`

[executed_manifest](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/models/master_replay/2026-12-09_pilot_export_assessment_01/grid_correction_01/VENDORED_SOURCE_MANIFEST.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/models/master_replay/2026-12-09_pilot_export_assessment_01/grid_correction_01/VENDORED_SOURCE_MANIFEST.json`

The case record links actual source declarations, configuration and completion evidence. Its saved root controls distinguish the core 0.25 K periodicity bound from the stricter original postcondition 1e−6 K; both bisection iteration limits are 25. The representative historical Salt3 inputs are heater 297.5 W, test section 37 W, air inlet 299.79 K and air flow 37 L/min, with scenario ambient 300 K. Its declared −150.76963867346163 W known-duty cooler value is **not used as an imposed duty in this historical lane**. No physical timestep or transient horizon exists for this steady root solve; elapsed seconds below are computational wall time.

## Eleven configurations and the unresolved P6 name

| Label | Exact candidate | Distributed closure and multiplier alpha_R | Thermal change |
|---|---|---|---|
| C5 | `C5_f3_eta_with_junction` | Hagenbach; 0.60 | Global thickness factor 0.08; heater fraction 0.989703290269; case-specific junction inputs |
| C6 | `C6_f3_no_junction_eta1` | Hagenbach; 0.60 | Global 0.08; unit heater fraction; no junction term |
| P1 | `P1_shah_global008` | Shah apparent; 0.60 | C6 thermal treatment |
| P2-0.60 | `P2_f6_global008` | F6 over Shah; 0.60 | C6 thermal treatment |
| P2-CFD | `P2_f6_major080` | F6 over Shah; 0.80 | Same; resistance selected using nominal CFD flow |
| P2-unity | `P2_f6_major100` | F6 over Shah; 1.00 | Same |
| P2-highR | `P2_f6_major120` | F6 over Shah; 1.20 | Same |
| P3 | `P3_shah_segment_map` | Shah apparent; 0.60 | Section thickness map |
| P4 | `P4_f6_segment_map` | F6 over Shah; 0.60 | Same section map |
| Localized-0.60 | `RW_outer_bridge2p500_r0p600__rad` | Shah apparent; 0.60 | Full insulation, coupled radial states, fixed junctions and bridge |
| Localized-1.10 | `RW_outer_bridge2p500_r1p100__rad` | Shah apparent; 1.10 | Same thermal form; resistance selected using nominal CFD flow |

P3/P4's declared parent-section map is heated incline 0.85, left lower/upper vertical 0.90, test section 0.95, right vertical 1.40 and cooler incline before/after exchanger 1.50. These are declared dimensionless thickness multipliers, not fitted values produced by this report. “Localized” means additional located heat paths and radial states; it does not mean a locally fitted F6 friction law. An unsupported P6-to-C6 or P6-to-F6 substitution stops here without renaming any model.

## Mass flow, pressure loss and developing friction

Let axial position s and elevation z be in m; mass flow mdot in kg/s; density rho in kg/m³; speed u in m/s; dynamic viscosity mu in Pa s; hydraulic diameter D and numerical cell length L in m. Define Re=rho|u|D/mu and dynamic pressure q=rho u²/2 in Pa. The steady circulation satisfies

$$
\frac{d\dot m}{ds}=0,\qquad
\Delta p_b=-\sum_i\rho_i g\Delta z_i
=\alpha_R\sum_i\Delta p_{\mathrm{closure},i}+\sum_j K_jq_{\mathrm{ref},j}.
$$

The equations describe the selected positive-circulation branch; they do not qualify a reversal or zero-flow limit. The last expression describes the selected distributed and explicit local-loss separation; optional profile/reset terms are not silently activated. Gravity supplies the loop head. Static pressure at two ports includes gravity and acceleration and is therefore not an irreversible friction-loss observation.

With entry indicator I=1 only on the first numerical cell of a physical section, the implemented Hagenbach law is

$$
\Delta p_H=\left[\frac{64}{Re}\frac{L}{D}+1.33I\right]q.
$$

The 1.33 entry increment is applied once per physical section, not once per arbitrary refined cell. The Shah-labeled implementation instead defines x⁺=L/(D Re), then

$$
\mathcal S(x^+)=\frac{3.44}{\sqrt{x^+}}+
\frac{16+0.244}{1+0.000212/(x^+)^2},\qquad
f_{D,app}=\frac{4\mathcal S(x^+)}{Re},
$$

$$
\Delta p_{Shah}=
\begin{cases}
\max\left(\frac{64}{Re}\frac LDq,\ f_{D,app}\frac LDq\right),&I=1,\ x^+>10^{-10},\\
\frac{64}{Re}\frac LDq,&\text{otherwise}.
\end{cases}
$$

This equation preserves the code's nonnegative developing-excess guard and branch; small positive denominator guards also remain in source. Darcy is four times Fanning. The first-cell length changes x⁺, so identical physical geometry alone does not establish mesh-independent entry loss. The literal apparent coefficient approaches 64.976/Re at large x⁺. This audit establishes correspondence to retained code, not a new verification of the original Shah publication.

F6 is an additional dimensionless leg multiplier phi applied to this complete Shah contribution:

$$
\Delta p_{F6}=\phi_\ell(Re)\Delta p_{Shah},\qquad
\phi_h=\max(1,2.0505Re^{-0.0272}),\quad
\phi_c=\max(1,1.9177Re^{-0.0502}),\quad
\phi_d=1.8112,\quad\phi_{up}=1.
$$

The heater/cooler laws used three CFD-derived ordinary-leg ratios per class, roughly Re 60–135; extrapolation above 200 is unsupported by the source assessment. Unity in the upcomer is not evidence that recirculation is resolved. Alpha_R multiplies the selected distributed/developing contribution separately from phi; it does not multiply every explicit minor loss. Four 90-degree bends with K=1, four 20-degree bends with K=0.10 and test-section contraction/expansion remain separate. Native eta·64/Re with extra K=0 is a different model, not F6 under another name.

Exact retained implementations:

[friction](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/models/master_replay/vendor/tamu_loop_model_v2/friction_closures.py)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/models/master_replay/vendor/tamu_loop_model_v2/friction_closures.py`

[solver](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/models/master_replay/vendor/tamu_loop_model_v2/solver.py)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/models/master_replay/vendor/tamu_loop_model_v2/solver.py`

## Thermal resistances and the localized wall balance

Let layer conductivity k be in W/(m K), film coefficient h in W/(m² K), layer radii r in m and resistance R in K/W for a cell of length L. Cylindrical layer and inner film resistances are

$$
R_j=\frac{\ln(r_{j+1}/r_j)}{2\pi L k_j},\qquad
R_i=\frac{1}{h_i\pi D_iL}.
$$

The retained fluid film uses Pr=cp·mu/k and physical-parent length Lp, with cp in J/(kg K):

$$
Nu=\begin{cases}\max\left(4.36,\ 1.86(Re\,Pr\,D/L_p)^{1/3}\right),&Re<2300,\\
0.023Re^{0.8}Pr^{0.4},&Re\ge2300,
\end{cases}\qquad h_i=Nu\,k/D.
$$

This is the retained master's fluid-film implementation. It must not be substituted for SAM's installed Default/Pipe film without source qualification. The ordinary exterior resistance network supplies diagnostic surface temperatures and the fallback ambient path. In the executed P1/P3 configurations, four matched parent sections instead use the exterior-row operator below. The row heat replaces the ordinary ambient heat on those sections; it is not an extra term added to it.

The common global/section builder selects a one-inch insulation base. Actual P1 inputs apply the factor 0.08, giving 2.032 mm on insulated parents; P3 applies its section map to that one-inch base. The bare test section remains uninsulated. The localized constructor selects 1.4 in = 35.56 mm and clears these role rows. These different reductions are model assumptions, not certified installed insulation dimensions.

Define diagnostic surface temperature $T_d$, row ambient $T_a$ and row surroundings $T_s$ in K; row conductance $H$ in W/K; row area $A$ in m²; emissivity $\epsilon$, coverage $c$ and child-to-parent fraction $f$ dimensionless; and Stefan–Boltzmann constant $\sigma$ in W/(m² K⁴). On a matched P1/P3 section the row heat is

$$
Q_{\mathrm{row}}=fc\left[H\max(T_d-T_a,0)+\epsilon\sigma A\max(T_d^4-T_s^4,0)\right].
$$

Here $T_d$ is still the ordinary-network diagnostic, while the row supplies its own conductance, area and ambient. Salt2- and Salt4-derived cases use different literal row values and ambients, detailed in the actual-input companion. This hybrid operator must not be summarized as ordinary natural convection through reduced insulation alone.

The recovered original common builder has the exact hash declared by the published candidate manifest and already selected the one-inch scenario and installed operator rows. Full historical engine, helper and configuration revisions remain unqualified. The literal train-row label does not establish whether upstream coefficients were physical inputs or fitted responses; no facility or data-independence claim follows from that label.

For the selected localized outer-wall source, define outer/inner wall and bulk temperatures Two, Twi and Tb in K; ambient T∞ in K; source Qs, wall-to-fluid transfer Qwf and outward exterior transfer Qext in W. The selected configuration omits axial solid conduction. Its terminal cell balance is

$$
Q_s=Q_{wf}+Q_{ext},\qquad
Q_{wf}=\frac{T_{wo}-T_b}{R_i+R_{wall}},\qquad
T_{wi}=T_b+Q_{wf}R_i.
$$

The intact insulation/surface path is solved with temperature-dependent conductivity, convection and radiation. At a declared junction host c, the **retained runtime law** adds

$$
Q_{J+B,c}=\left(G_{J,c}+G_B/4\right)(T_{wo}-T_\infty),\qquad G_B=2.5\ \mathrm{W/K}.
$$

Non-host cells receive no bridge term. GJ,c is a corner-specific conductance in W/K, reduced from 18 setup patches at 447 K using planar layer t/k resistance and combined exterior convection/linearized radiation. Only GB is quartered. The manuscript's equal-quarter aggregate junction presentation is not this corner allocation, and C5's case-specific junction input is another quantity.

A further source discrepancy needs a scoped report correction: the existing report writes the added path with max(Two−T∞,0). The executed retained source has **no positive-part clipping** and explicitly permits signed ambient heat gain during colder root-search states. This does not establish that any accepted terminal wall was below ambient, change any score, or authorize a code edit. Above ambient the two expressions agree; outside that restriction they differ. Exact original prose, runtime lines and executed-source provenance are preserved in `SOURCE_DISCREPANCIES.json` beside this report. Recommended main-report correction: state the signed corner-specific equation above, then describe any final-state temperature restriction only when independently evidenced.

## Predicted versus supplied cooling

Let hot/cold capacity rates Cf=mdot·cp,f and Ca=mdot_air·cp,a be in W/K; Cmin=min(Cf,Ca), Cr=Cmin/Cmax, exchanger conductance UA in W/K and NTU=UA/Cmin. The historical setup-driven exchanger calculates

$$
\epsilon=\frac{1-e^{-NTU(1-C_r)}}{1-C_re^{-NTU(1-C_r)}},\qquad
Q_{HX}=\epsilon C_{min}\max(T_{f,in}-T_{a,in},0).
$$

At Cr≈1 it uses epsilon=NTU/(1+NTU). UA combines inner film, cylindrical wall and air-film resistance; air flow and inlet temperature are supplied. Cooler duty is predicted under those assumptions. In the known-duty adaptation the declared removal is supplied, so response temperatures and circulation are conditional predictions. Partial source/cooling/ambient harmonization does not establish identical geometry, wall/source operators or observation supports. Prescribed heating minus prescribed removal constrains total steady ambient rejection; matching that total is not an independent cooler or heat-loss prediction.

## Available execution and cost evidence, without invented scores

Before the status counts, the canonical original-matrix receipt supplies full case records, requests, as-run scripts/manifests, configurations and gate commitments for its recorded cases. The recovery receipt separately supplies exact original-request, worker and owned-phase references. These are distinct ledgers; they are not added together as a completed matrix:

[matrix](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_master_current_matrix_01/actual_held_lanes_01/matrix_terminal_12078_01/RECEIPT.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_master_current_matrix_01/actual_held_lanes_01/matrix_terminal_12078_01/RECEIPT.json`

[recovery](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/coordination/master_localized_interruption_recovery_03_actual_01/RECEIPT.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/coordination/master_localized_interruption_recovery_03_actual_01/RECEIPT.json`

| Evidence record | Supported statement | Unsupported inference |
|---|---|---|
| Original 220-task matrix terminal | 174 recorded: 168 producer PASS, six holds; 46 unrecorded after declared lane stops | All 220 passed, or missing cases have numerical error scores |
| Original six holds | Four 1800 s cost caps; two non-timeout signal-11 process failures, cause unknown | Timeout means divergence; signal 11 identifies a physical model failure |
| Separate ten-worker localized recovery | Seven declared strict passes, two owned minus-11 nulls and one global-heat-gate rejection; all ten owned cleanup records qualified | Universal localized success or automatic adoption into comparison scores |
| Representative Localized-0.60 historical Salt3 timing in the existing report/case above | Worker 5297.248 s; solve timer 5269.567 s; 48 pressure/periodic-temperature trials and 2297 loop marches | 2297 independent jobs, exclusive cost attribution, or 88 minutes simulated time |

The function timers are nested and must not be summed. The source permits 10 outlet-temperature, 20 radial-wall and four insulation/surface updates; the representative old progress record lacks actual cap-hit histories. Final root/heat gates do not prove that every inner iteration met its stopping tolerance. The recovered failure counts remain missing scientific values, not zeros or worst-case scores. No new numerical ranking is defensible from these source/status records alone.

The supported comparison is therefore structural: developing friction differs from a global resistance multiplier; localized intact-wall losses differ from empirical thickness reduction; predicted cooler duty differs from supplied removal. Exact historical revisions, the P6 alias, matched local observations, numerical completeness and physical applicability remain separate questions. This report changes none of their acceptance gates.


**Current actual-input explanation and source continuity:** [Seventeen actual case definitions and inputs](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/master_form_equation_comparison_01/MODEL_AND_INPUTS_FIXED17.md). The [source finding](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/review/master_fixed11_balances_01/ambient_geometry_source_01/SOURCE_FINDING.json) corrects the earlier ambient-law generalization; the [bounded historical locator](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/coordination/master_historical_source_locator_01/RECOVERY_NOTE.json) distinguishes recovered builder intent from unqualified full historical dependencies. No solver, gate, response or score was changed.

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/master_form_equation_comparison_01/MODEL_AND_INPUTS_FIXED17.md`

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/review/master_fixed11_balances_01/ambient_geometry_source_01/SOURCE_FINDING.json`

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/coordination/master_historical_source_locator_01/RECOVERY_NOTE.json`
