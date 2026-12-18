# Ten-case thermal–hydraulic model comparison

Created December8,2026; expanded December9–10,2026. Owner Trident modeling. **Living report: source preparation and execution are in progress.** This report separates prescribed inputs, model equations, fitted coefficients, numerical acceptance and CFD comparison. A submitted job is not an accepted prediction.

Runtime statements below are dated checkpoints. The primary finite-search selection and its actual cases are documented below. The earlier receipt-driven pages retain their source-version scope and do not automatically represent resource06:

[Historical native receiving publication](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/08/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/REPORT_RESULTS.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/08/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/REPORT_RESULTS.md`

[Earlier CFD coverage and receiving publication](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/08/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/CFD_POSTPROCESS_RESULTS.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/08/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/CFD_POSTPROCESS_RESULTS.md`

[Requirement-by-requirement completion audit and current execution limits](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/coordination/WORK_COMPLETION_AUDIT.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/coordination/WORK_COMPLETION_AUDIT.md`

## Engineering question and actual model/case definitions

Can one shared native SAM model and one globally trained coefficient set reproduce the response to declared heating and cooling changes, and how does that response compare with the master's global and localized models? The first comparison is conditional on the source-declared cooler boundary. Cooler-duty prediction is a separate model problem. All cases are computational CFD references, not newly assessed experimental measurements.

### What the heat balance predicts

The supplied heating and cooler duty constrain total steady ambient heat rejection. Let $P$ be prescribed solid heating, $C=-Q_c>0$ prescribed cooler removal, $Q_w$ outward radial wall-to-ambient heat, $Q_{wf}$ wall-to-fluid heat, and $Q_{cap}$ outward direct-cap heat, all in watts. The reduced steady checks are

$$P-Q_w-Q_{wf}=0,\qquad Q_{wf}-C-Q_{cap}=0,$$
$$R=P-C-Q_w-Q_{cap},\qquad Q_w+Q_{cap}=P-C-R.$$

Here $R$ is the separately reconstructed reduced energy residual, not a correction applied to the outputs. A successful balance therefore constrains **total wall-plus-cap ambient rejection** to heating minus cooler removal within the numerical residual. It is not an independent prediction of that total. SAM still solves circulation, fluid and wall temperatures, the wall-versus-cap split and local heat distribution using the declared closures. Radial wall loss alone is $Q_w=P-C-Q_{cap}-R$.

The shared $\beta$ multiplies unresolved branch/cap heat transport only; $\eta$ multiplies distributed hydraulic resistance. Each cap sink uses the current solved SAM fluid temperature through $Q_{cap}=\beta UA(T_f-T_\infty)$, integrated over its attached section. No CFD fluid-temperature response is inserted into this term. Its source $UA$ and ambient are fixed inputs, while branch fluid temperatures and dynamics are not separately resolved.

Cooler constants are copied from the staged CFD source boundary dictionaries (`0/T` fixed-Q cooler declarations), not inferred here from realized wall heat. The independently reviewed all-ten input audit confirms this match to the configured CFD boundaries. It does not certify terminal boundary constancy or steady thermal storage. Their upstream independence as physical boundary data has not been established. The result is a response conditional on supplied heating and cooler duty; it does not establish independent cooler-duty or total-heat-loss prediction. These reduced sensible balances also do not prove full native enthalpy/internal-energy equivalence with CFD.

The diagram below shows the reduced heat paths. Heating and cooler duty are specified inputs; temperatures and the individual exchange rates are solved quantities. The cap path represents unresolved branch transport and does not add a separately solved branch-fluid channel. The schematic contains no result values or CFD-temperature forcing.

```mermaid
flowchart LR
    P["Specified solid heating P [W]"] --> W["Native cylindrical wall nodes: steel and insulation"]
    W -->|"Solved wall-to-fluid exchange Qwf [W]"| F["Closed-loop fluid pressure, velocity and temperature"]
    W -->|"Solved exterior wall exchange Qw [W]"| A["Specified ambient temperature"]
    F -->|"Specified cooler removal C [W]"| C["Cooler boundary"]
    F -->|"Solved cap exchange: beta UA times fluid-to-ambient temperature difference"| A
    H["Shared eta: distributed hydraulic resistance"] -.-> F
```

*Reduced native SAM heat-path schematic, based on the prepared/executed input definitions linked in this report. Arrows define the positive heat-transfer convention, rather than a guarantee of positive values in every trial. The steady balances constrain total ambient rejection to prescribed heating minus cooler duty; the schematic must not be read as an independent prediction of that total.*

| Native model aspect | Actual assumption |
|---|---|
| Unknowns and equations | Steady single-phase pressure, axial velocity, fluid temperature and native cylindrical wall temperatures; continuity, gravity/acceleration/distributed friction, sensible-energy transport, radial wall/film/exterior exchange |
| Topology | Closed main-fluid path,32sections/28cylindrical walls; no pump, open inlet/outlet, added Melter or artificial reservoir |
| Dimensions | Ordinary bore22.098mm; radial steel1.651mm; radial insulation35.56mm. Quartz bore21mm/radial2.2mm; explicit fitting/heater stacks in prepared case records |
| Frame | CFD(x,y,z)→SAM(z,x,y) rigid permutation; gravity(0,0,−9.81)m/s² |
| Material inputs | Shared Jin declared-setup rho/Cp and102mu/k table assumption. Per-case archived setup dictionaries passed the declared property/thermal-boundary semantic checks on December9. This does not establish original executable property evaluation or all native energy equivalences |
| Wall reduction | Source temperature laws multiplied by geometry-derived equivalent-conductivity factors, not unmodified intrinsic k; common geometry/areas/layer membership verified before changing BCs |
| Heating/cooling | Native annular solid source integrates to declared heater+testpower; cooler source is prescribed negativeQ. No target flow, targetT or realized wallHeatFlux input |
| External exchange | Case original hA/ambient/emissivity/area, nonlinearT⁴ radiation; finite cap sink betaUA(Tcore−Tamb); extensions thermally lumped, separate branch fluid unresolved |
| Parameters | Shared beta[0,1] and eta[1,4] candidates; eta64/Re distributed friction, native extraK=0. No case-specific coefficient and no geometry/material fit |
| Mesh/numerics |112axial linearFE,8radial insulation/2other layers; FDJacobian/fullSMP/directLU/SuperLU_DIST; TRAP FIRST, nlrelative/absolute1e−8,max30; linear1e−6,max200 |
| Conditions | One101000Pa pressure datum, no external pressure drive; declared initialization in eachmask/CASE_RECORD; seeds are not finaltargetBCs |
| Time | Steady problem has no simulated elapsed time/timestep. Event1 is not1second; wallclock compute time is recorded separately |
| Numerical acceptance | Relative mass spread≤1e−6; reduced globalheat and eachsection solid residual absolute≤.01W; property/positivepressure/laminar gates unchanged |
| Limits | No axial fluid/solid conduction or transient storage; no fullnativeh/e/pressurework equivalence,3Djunction velocity distribution or physicalvalidation claim |

### Property-table admission and physical applicability

The current receiving check requires finite fluid temperatures between 420 and 695 K. This is the selected unpadded-table admission interval. It has not been established as a physical liquid-phase boundary or as an independently verified correlation-validity range. The transport input contains 100 interior knots over that interval and two constant-endpoint padding knots at 220 and 895 K; the copied equation-of-state input permits linear interpolation over the padded range. Existing source documentation explicitly warns that this padding does not establish liquid-phase validity.

A trial below 420 K therefore fails the selected property-table admission rule. That finding alone does not demonstrate freezing, solver divergence or physically impossible coefficients. The current campaign retains the interval, tables and all other acceptance checks. The reviewed search-policy amendment keeps such trials charged and unscored; it does not accept their states or widen the table-admission interval.

Using the padded law for a documentary CFD-law comparison would require a separate, explicit model/admission decision. Physical application additionally needs the original property-correlation or table-generation source, salt composition, applicability and uncertainty, and phase/stability evidence. Those qualifications are unresolved. No property evaluation, table edit or interval extension was performed for this clarification.

[Independent source check and exact implementation references](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_nominal_constrained_poll_03/numerical_mass_rejection_04/request25_actual_01/PROPERTY_DOMAIN_SOURCE_ADDENDUM.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_nominal_constrained_poll_03/numerical_mass_rejection_04/request25_actual_01/PROPERTY_DOMAIN_SOURCE_ADDENDUM.json`

Every prepared case has its own full CASE_RECORD, resolved numeric input, original source dictionary/configuration and source checks. Actual commands/process/receiving receipts are added only when executed. Exact files are linked below; their presence alone does not establish native acceptance.

## Ten cases, fixed split and prescribed boundaries

The current thesis identifies four nominal training cases and six power-perturbation tests. The archived definitions scale both main-heater power and prescribed cooler removal together in these six cases, while test-section heating stays 37 W. Its outcomes were already exposed during prior research: the six are **retrospective testing**, not a fresh blind validation set. The fixed source duties below are boundary inputs; they must not be scored as predicted cooler performance.

| Case | Split | Main heating [W] | Test heating [W] | Cooler source [W] | Ambient [K] |
|---|---|---:|---:|---:|---:|
| salt_1 | training | 232.3 | 37 | -135.6031778 | 299.11 |
| salt_2 | training | 265.7 | 37 | -136.3507399 | 299.19 |
| salt_3 | training | 297.5 | 37 | -150.7696387 | 299.79 |
| salt_4 | training | 337.6 | 37 | -169.226815 | 299.97 |
| salt2_lo5q | testing | 252.415 | 37 | -129.5332029 | 299.19 |
| salt2_hi5q | testing | 278.985 | 37 | -143.1682769 | 299.19 |
| salt2_lo10q | testing | 239.13 | 37 | -122.7156659 | 299.19 |
| salt2_hi10q | testing | 292.27 | 37 | -149.9858139 | 299.19 |
| salt4_lo10q | testing | 303.84 | 37 | -152.3041335 | 299.97 |
| salt4_hi10q | testing | 371.36 | 37 | -186.1494965 | 299.97 |

The exact original0/T dictionaries, fragment-wise h/areas/layers and source configuration identities are in the reference registry. When older cooling metadata disagrees with the retained source boundary dictionary, the conflict is recorded; metadata is not used as an undeclared replacement. Shared geometry/material declarations are an explicit reduction assumption where runtime-native files are absent.

### Reference observations and train/test isolation

Training currently admits four flow values and14temperature observations; testing admits six flow values and12supported TP4/TP5 observations. Salt2–4 training uses four source-centroid flux-temperature observations; Salt1 and the test points use bounded retained probe/window evidence. Point, uniform1D, signed-flux and instant/window-mean operators are distinguished. Printed probe-coordinate precision is recorded; unsupported probes are not assigned by nearest projection.

At this stage, matched native wall-temperature, irreversible-pressure and local-heat target families are unavailable in the frozen scorer. This is a major assessment limit. The optimizer must expose partial coverage and cannot count absent quantities as zero errors or declare complete balanced validation. Existing historical TP/TW aggregate scores have their own sensor inclusion and are not interchangeable with this native target set.

The solver/preparer does not read response targets. The optimization controller reads only nominal response targets. Test response files are read after model/parameter freeze and completed test predictions. Historical published score tables and new comparisons remain separate lanes.

## Model equations and source correspondence

The detailed source audit below is part of this report. Historical forms retain original controls, including0.08insulation scaling, developing/F6 friction, explicit minorlosses and setup-driven cooling. The native known-duty model uses a different boundary problem. A comparison cannot attribute that difference to solver quality alone. Common-boundary adaptations must be separately named.

### Equation and implementation comparison: native SAM and the master’s models

Created December8,2026; owner Trident modeling, model/source lane. This is an equation/source audit, not a new simulation result. The question is whether a source-controlled native SAM pipe model and the historical master’s reduced models can transfer one fixed coefficient set across four nominal and six heater-power conditions. No comparison here certifies physical validity.

### Source identity and comparison lanes

The inspected current master’s manuscript calls its no-junction reference **C6**. The author’s requested **P6** correspondence remains unresolved; a bounded check of the named manuscript and frozen contract did not establish an alias. **F6** is a leg-dependent friction correction, not a full thermal model. The eleven source-defined runtime candidates, exact identifiers, controls and source hashes are in `MASTER_MODEL_MATRIX.json`. Their original labels remain intact while the author clarifies the P6 request.

[Exact C6/F6 names, eleven-form crosswalk and source locators](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/master_form_name_check_01/SOURCE_FINDING.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/master_form_name_check_01/SOURCE_FINDING.md`

The model-name evidence comes from the August2026 reduced-model thesis source and its frozen C/P contract. The separately routed Ethan Rozak CFD thesis is a different source and does not establish this naming correspondence. This documentation check changes no running input, friction coefficient, physical boundary or result.

The current default `tamu_loop_model_v2/solver.py` has evolved. Its default is not assumed to reproduce archived C/P or localized results. The frozen C/P contract identifies nine model parameter sets. Localized execution uses `build_localized_two_coordinate_predictive_model.py` and its radial-wall/common-campaign adapter, not merely a change of the present generic solver defaults. The README mentions three localized selection JSONs which are not present at the named current paths; their absence is retained as a provenance gap rather than silently reconstructing their contents.

Three lanes must remain visible: original historical equations/BCs and coefficients; new common-BC adaptations; and new train-only calibration. In particular, the original master’s cooler is setup-driven and predicts duty, whereas the first native SAM milestone takes a source-declared fixed cooler duty. Those are different physical boundary problems.

### Complete model matrix

All original C/P cases use a single upcomer stream; the separate two-stream diagnostic is not silently folded into any row. alpha_R multiplies the distributed/developing pressure contribution; explicit minor K losses remain separately accounted in the master’s solver.

| Label | Exact original candidate identifier | Hydraulic form / alpha_R | Thermal treatment |
|---|---|---|---|
| C5 | C5_f3_eta_with_junction | F3_hagenbach /0.60 | Global0.08 insulation thickness; source heater efficiency0.989703290269; available case-specific junction BCs |
| C6 | C6_f3_no_junction_eta1 | F3_hagenbach /0.60 | Same0.08 thickness; unit heater efficiency; no junction term |
| P1 | P1_shah_global008 | F3_shah_apparent /0.60 | C6 thermal treatment |
| P2-0.60 | P2_f6_global008 | F6_phi_re /0.60 | C6 thermal treatment |
| P2-CFD | P2_f6_major080 | F6_phi_re /0.80 | C6 thermal treatment; multiplier selected using nominal CFD flow |
| P2-unity | P2_f6_major100 | F6_phi_re /1.00 | C6 thermal treatment |
| P2-highR | P2_f6_major120 | F6_phi_re /1.20 | C6 thermal treatment |
| P3 | P3_shah_segment_map | F3_shah_apparent /0.60 | Source-declared section insulation map replaces0.08 global thickness |
| P4 | P4_f6_segment_map | F6_phi_re /0.60 | Same section map as P3 |
| Localized-0.60 | RW_outer_bridge2p500_r0p600__rad | F3_shah_apparent /0.60 | Full1.40in insulation, coupled wall/surface states; fixed G_J plus empirical G_B |
| Localized-1.10 | RW_outer_bridge2p500_r1p100__rad | F3_shah_apparent /1.10 | Same localized thermal form; resistance selected with nominal CFD flow |

The new native SAM baseline is a twelfth, distinct model: 32 physical sections,28 cylindrical wall sections,112 axial FE elements, eight insulation radial elements and two in other layers, full source thermal coverage, no added reservoir/pump/open boundary. Its f_D=eta*64/Re differs from the historical developing and F6 laws; all native added junction K are currently zero. `prepare_case.py` does not claim to port the eleven historical forms by relabeling this baseline.

### Fluid mass, pressure and observations

Define axial velocity u [m/s], density rho [kg/m³], area A [m²], pressure p [Pa], elevation z [m], local temperature T [K], heat capacity c_p [J/(kg K)] and mass flow m_dot=rho A u [kg/s]. The steady single-stream mass equation is

$$\frac{d\dot m}{ds}=0.$$

The momentum comparison separates buoyancy, convective acceleration, distributed resistance and local losses. A loop form is

$$\Delta p_b=\sum_i-\rho_i g\Delta z_i
=\sum_i\Delta p_{f,i}+\sum_j\Delta p_{K,j}+\Delta p_{other},$$

with sign and reference velocity specified for every term. A large static-pressure difference dominated by gravity is not a measurement of irreversible friction. Native pressure is fixed at one reference location101000Pa; no pressure-driven inlet is introduced. Relative pressure observations remove that arbitrary datum.

The native transformed coordinates use the rigid permutation CFD(x,y,z)→SAM(z,x,y). Observation joins use source physical positions and orientation, not visual unrolled wall positions. A point, mean cross section, centerline temperature and signed flux-weighted temperature are not identical operators. Unknown support/operator matches remain unavailable rather than using nearest-node fits or area rescaling.

### Hydraulic forms and implementation details

For diameter D [m], segment length L [m], dynamic pressure q_d=rho u²/2 [Pa] and Reynolds number Re=rho|u|D/mu,

$$f_{D,FD}=\frac{64}{Re},\qquad\Delta p_{FD}=f_{D,FD}\frac{L}{D}q_d.$$

Native SAM uses this distributed law multiplied by trainable eta. The original Hagenbach implementation adds a one-time entry pressure defect on the first computational subsegment of each physical section:

$$\Delta p_H=\left[\frac{64}{Re}\frac{L}{D}+I_{entry}K_\infty\right]q_d,
\qquad K_\infty=1.33.$$

This is an additive pressure increment, not an extra Darcy factor to be applied repeatedly after every mesh refinement. Historical `dp_F3_hagenbach` and `is_segment_entry` implement this convention.

The implemented Shah-labeled apparent form defines x⁺=L/(D Re) on the entry computational cell and

$$\mathcal S(x^+)=\frac{3.44}{\sqrt{x^+}}+
\frac{16+0.244}{1+0.000212/(x^+)^2},$$

$$f_{D,app}=\begin{cases}4\mathcal S(x^+)/Re,&I_{entry}=1,\\64/Re,&I_{entry}=0.\end{cases}$$

Darcy is four times Fanning. The current implementation’s use of the actual first cell length means mesh changes can change the apparent entry correction; that behavior must be checked, not advertised as refinement-invariant. The formula’s large-x⁺ coefficient approaches64.976 rather than exactly64. The thesis/source attribution is recorded, but original published-equation equivalence was not newly established by this source-text audit. Conflicting source comments about the physical interpretation of the developing correction must not replace checks of the actual formula.

F6 multiplies the implemented Shah pressure contribution:

$$\Delta p_{F6}=\phi(Re,\ell)\Delta p_{Shah},$$

$$\phi_h=\max(1,2.0505Re^{-0.0272}),\quad
\phi_c=\max(1,1.9177Re^{-0.0502}),\quad
\phi_d=1.8112,\quad\phi_{up}=1.$$

Heater/cooler fits used three CFD-derived ordinary-leg ratios at Salt2–4. The downcomer uses a constant rather than its confounded Re trend; the recirculating upcomer is not fitted. The documented calibration range is roughlyRe60–135; extrapolation aboveRe200 is unsupported. Re-fitting a current four-case form is a new version, not reproduction of those historical coefficients.

The original master’s model also retains four90° bends K=1, four20° bends K=0.10 and diameter-change contraction/expansion terms. Those are separate local losses. A common-boundary adapter must never multiply, omit or double count them merely to reproduce a total head.

Code locations: `friction_closures.py` functions `dp_F1`, `dp_F3_hagenbach`, `dp_F3_shah_apparent`, `_f6_phi`, `dp_F6_phi_re`; `solver.py` functions `_friction_closure_kwargs_for_segment` and the pressure-budget routines. The archived campaign source is needed to establish the historical exact dispatcher and configuration, not just current defaults.

The [local mechanical-work source definition and limits](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/08/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/CFD_LOCAL_BUDGETS.md) separates face traction, stress-work power and pressure loss. Current native friction is a globally scaled64/Re law with extra junctionK=0; the reconstructed friction term is not a recovered installed finite-element power residual. The proposed signed discrete stress-work observable needs qualified face traces and new output products before comparison. Bulk-flow agreement does not establish local bend/junction loss fidelity.

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/08/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/CFD_LOCAL_BUDGETS.md`

### Prepared local transport and viscous-power observations

The local comparison must distinguish transported temperature, static pressure and irreversible mechanical power. These definitions are prepared source, not received CFD targets or proof of complete mechanical closure. They use the unchanged Salt3 saved-state case and declared SAM geometry linked in the current case-first reader report. Field identities, schemes, regions, units and runtime provenance must be requalified when the observer runs.

For a CFD cell $c$, let $V_c$ be volume in m³, $\mathbf G_c=\nabla\mathbf U_c$ the reconstructed velocity gradient in s⁻¹, $\rho_c$ density in kg/m³ and $\nu_{\mathrm{eff},c}$ kinematic viscosity in m²/s. Dynamic viscosity is $\mu_{\mathrm{eff},c}=\rho_c\nu_{\mathrm{eff},c}$ in Pa·s. Define the deviatoric strain rate and regional reconstructed viscous power by

$$
\mathbf D'_c=\frac{\mathbf G_c+\mathbf G_c^T}{2}
-\frac{\operatorname{tr}(\mathbf G_c)}{3}\mathbf I,
\qquad
P_{\mu,i}^{\mathrm{CFD}}=
\sum_{c\in\Omega_i}
2\mu_{\mathrm{eff},c}(\mathbf D'_c:\mathbf D'_c)V_c
\quad[\mathrm W].
$$

Each term is nonnegative for finite nonnegative viscosity and positive volume. The selected single-phase Stokes model supplies laminar viscosity; no turbulent or bulk-viscosity term is added. The accepted active gradient dictionary declares Gauss linear; its exact dispatch and tensor convention have been checked. This cell-gradient quadratic is a reconstruction. It is not automatically identical to work removed by the installed finite-volume momentum matrix, a signed face-traction work difference, or a complete mechanical-energy balance. Discrete operators, boundary traces, storage and uncovered regions still matter.

For SAM, let $s$ be axial distance in m, $A(s)$ fluid area in m², $D(s)$ hydraulic diameter in m, $U(s)$ signed axial velocity in m/s and $\mu(s)$ dynamic viscosity in Pa·s. With the retained Darcy relation $f_D=64\eta/Re$, distributed-friction power reconstructed from the model is

$$
P_f^{\mathrm{SAM}}
=
\int\frac{32\eta\mu(s)A(s)U(s)^2}{D(s)^2}\,ds
\quad[\mathrm W].
$$

This compares the work represented by a one-dimensional closure with a declared three-dimensional viscous reconstruction. It does not recover a native assembled momentum residual. The current extra junction coefficient is zero; no unreported minor-loss term is introduced. Boundaries and omitted junction, branch and cap contributions must be recorded before local or total differences are interpreted.

For a CFD port, $\Phi_f$ denotes signed native mass flux in kg/s and $F_{T,f}$ its configured temperature-transport flux in kg·K/s. The proposed observer uses the native flux operation on temperature with the explicit convection-scheme key div(phi,h). The key selects the existing scheme; the transported quantity remains temperature, not enthalpy or heat. Define

$$
T_{\mathrm{adv}}=\frac{\sum_f F_{T,f}}{\sum_f\Phi_f}
\quad[\mathrm K].
$$

Incoming and outgoing channels are retained separately using the sign of $\Phi_f$. Zero or insufficient denominators remain undefined; reverse flow and near cancellation are reported. No constant-heat-capacity conversion is used. Native bulk temperature has the uniform-cross-section model meaning. Area-weighted CFD temperature is a different diagnostic and cannot silently replace this transport definition.

Static pressure uses native thermodynamic pressure in Pa, not reduced hydrostatic pressure or kinematic pressure. With $|\mathbf S_f|$ the face area in m², define

$$
\bar p_A=\frac{\sum_f p_f|\mathbf S_f|}{\sum_f|\mathbf S_f|}
\quad[\mathrm{Pa}],
\qquad
\Delta p_A=\bar p_{A,\mathrm{in}}-\bar p_{A,\mathrm{out}}.
$$

Every division must produce a finite result or the observation is rejected. No pressure datum is fitted; pressure differences can be compared when the datums differ. Gravity and momentum-flux changes remain in this static-pressure difference, so it is not labelled Darcy loss.

The first source-supported spatial comparison is the complete named CFD right-middle fluid zone against the contained interval of native pipe_17 defined by its two actual interface planes. The two native tails, other CFD zones and unresolved junction/cap roles remain explicit residual coverage. Unequal areas and volumes are reported without rescaling. Thermal source allocation, material layers and wall-temperature correspondence remain outside this first comparison.

[Current complete cases and results](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/REPORT_RESULTS.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/REPORT_RESULTS.md`

[Positive-power source and reviewed explicit includes](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/coordination/reviews/positive_viscous_power_source_02/REVIEW_DISPOSITION.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/coordination/reviews/positive_viscous_power_source_02/REVIEW_DISPOSITION.json`

[Finite port consumer and source-method review](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/coordination/reviews/right_middle_port_source_02/REVIEW_DISPOSITION.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/coordination/reviews/right_middle_port_source_02/REVIEW_DISPOSITION.json`

[Exact source-defined interval and comparison limits](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/coordination/reviews/right_middle_reduced_operator_01/REVIEW_DISPOSITION.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/coordination/reviews/right_middle_reduced_operator_01/REVIEW_DISPOSITION.json`

### Thermal paths, states and source placement

For each radial cylindrical layer with conductivity k_j [W/(m K)], inner/outer radii r_j,r_(j+1) [m], and section length L [m],

$$R_j=\frac{\ln(r_{j+1}/r_j)}{2\pi L k_j},\quad
R_{film}=\frac{1}{h_i\pi D_i L}.$$

A generic resistance model computes heat from solved fluid/surface temperature to ambient through film, steel/quartz, insulation and exterior convection/radiation. It does not prescribe the realized CFD wall heat. C5/C6/P1/P2 use an empirical insulation thickness multiplier0.08; P3/P4 use a section map. Those thickness treatments are model choices, not physical measurements.

The localized model retains full35.56mm insulation and solves separate bulk, wall and insulation-surface temperatures. For wall source Q_s [W], positive wall-to-fluid heat Q_wf [W], and ambient loss Q_amb [W], the selected outer-wall-source balance is

$$Q_s=Q_{amb}(T_{wo})+Q_{wf},\qquad
Q_{wf}=\frac{T_{wo}-T_b}{R_{film}+R_{wall}},$$

$$Q_{amb}=Q_{ins}(T_{wo})+
(G_{J,i}+b_iG_B/4)(T_{wo}-T_\infty).$$

For the cell indexed by $i$, $G_{J,i}$ [W/K] is the corner-specific setup conductance returned by the retained implementation; it is zero away from junction hosts. The indicator $b_i$ is one when $G_{J,i}>0$ and zero otherwise. Only the empirical total bridge conductance $G_B$ [W/K] is divided into four equal parts. The added path is signed: a wall below ambient receives heat through this term. The earlier positive-part expression agreed above ambient but omitted this behavior during colder trial states. This source correction does not establish that an accepted terminal state was below ambient and changes no solver, result or score.

The selected formulation has no axial solid conduction. The manuscript describes equal1/4 weights at four declared junction hosts. **The retained localized code differs:** `junction_hA_for_segment` selects a corner-specific G_J from18 setup junction patches; only the empirical added G_B is divided into equal quarters. This current-source replay preserves that code and reports the discrepancy. The aggregate fixed G_J is about0.2881325325W/K; the exact original as-run revision remains unavailable. Empirical G_B=2.5W/K was selected using nominal thermal observations, with nearby2.25/3.0W/K alternatives. Hydraulic alpha_R0.60 or1.10 is a distinct coordinate and does not change G_B. C5’s case-specific junction record is not the same quantity as localized G_J.

The retained localized fixed-junction reduction has another specific convention: `junction_setup_hA_by_corner` evaluates each layer at447K and sums planar area resistance t/k, then combines the outside h and a linearized radiation coefficient before multiplying source area. It is not the native logarithmic cylindrical resistance calculation. This distinction belongs to the historical/source comparison; it is not silently corrected in replay or called exact native wall equivalence.

Native SAM instead deposits source power uniformly in real solid annuli, Q_s=q‴π(r_o²−r_i²)L, solves cylindrical layer temperatures, and combines several source patches into equivalent primary wall stacks. Effective k_j=g(T)k_source,j(T) matches common-temperature source parallel resistance. g spans about0.000282 to7.487 in the current native reduction, so these are not raw physical material conductivities. Native local-layer k differs from the source common-mean k evaluation. Neither matching resistance algebra nor solving a wall state establishes exact CFD source placement or transient equivalence.

Native cap cooling uses Q_cap=beta*UA(T_core−T_amb), beta∈[0,1], representing finite unresolved branch transport; it is not an imposed cap duty or fixed temperature. Core branch fluid is not separately resolved. Changing beta changes this heat path only; changing eta changes distributed hydraulic resistance only. All masks share one pair, with no per-case fit.

The reduced native independent budgets are

$$P-Q_w-Q_{wf}=0,\quad Q_{wf}+Q_c-Q_{cap}=0,\quad
P+Q_c-Q_w-Q_{cap}=0.$$

P is solid generation, Q_w outward solid exterior heat, Q_c signed cooler source and Q_cap outward exposed-cap heat, all in watts. These checks do not prove full enthalpy/internal-energy parity with CFD. Local heat-path errors must be evaluated even when the total balance is small.

### Native fluid–wall film closure: qualified default, unresolved body

The saved installed native registry lists PBPipeParameters and PBPipe with HTC_geometry_type=Pipe, HTC_user_option=Default, SC_HTC=1, no default D_heated, and a zero user-HTC parameter vector. The actual input does not override these heat-transfer settings. Its WF_user_option=User and64/Re parameters select **friction**, not the thermal correlation.

NATIVE_HTC_SCOPE.json records exact registry lines/hashes and producer script. The native field heat_transfer_coefficient is present and is used in the separate wall-to-fluid balance reconstruction. However the registry exposes input defaults, not the installed implementation body. The exact Nu/Re/Pr/Pe formula, characteristic-length fallback, regime selection, validity limits and physical-section-versus-FE entry reset are **not source-qualified here**. Low Reynolds number does not justify assuming Nu=4.36, and the output coefficient range cannot uniquely identify a law. Current comparisons must describe this as the installed native Default/Pipe film model with unresolved source-body qualification, not a fully audited literature heat-transfer correlation. No new native query, binary extraction or field read was performed for this note.

The [April2025 SAM guide, §4.4.1, printedpp42–44](https://publications.anl.gov/anlpubs/2025/05/196122.pdf#page=54) documents a pipe-flow default using the largest of Dittus–Boelter, Churchill–Chu and forced-laminar Sellars heat-transfer coefficients for non-liquid-metal fluids. It lists a separate low-Prandtl liquid-metal branch and a hydraulic-diameter characteristic-length fallback. This documents intended behavior; the installed build’s formula details and entry handling remain unverified. No correlation or input has changed.

### Cooler modes and transparent predictions

The original master’s setup-driven cooler uses UA from salt film, wall and air film resistances. With capacity rates C_f=m_dot c_pf and C_a=m_dot_air c_pa [W/K], C_min the minimum, C_r=C_min/C_max and NTU=UA/C_min,

$$\epsilon=\frac{1-e^{-NTU(1-C_r)}}{1-C_re^{-NTU(1-C_r)}},\quad
Q_{HX}=\epsilon C_{min}\max(T_{f,in}-T_{a,in},0),$$

with the limit epsilon=NTU/(1+NTU) when C_r≈1. Cooler duty is an output there. The first native SAM campaign instead accepts the declared fixed-Q source in each case’s original0/T dictionary. It predicts thermal/hydraulic response conditional on that input; it does not predict the duty itself. Observed wallHeatFlux or realized cooler removal is forbidden as an undeclared replacement.

The example jsalt1.i mask uses a high cooler coefficient and target cooler temperature. We adopt its **include/override structure only**, not that temperature pin. New native masks never prescribe target CFD mass flow or target temperatures.

## Training, numerical checks and reporting policy

The native shared coefficients are beta and eta only. Temperature residual scales are the frozen complete historical six-TP ranges (10.0829,8.9705,8.1330,6.6278K for Salt1–4), explicitly engineering weights derived from older snapshots and ray reconstructions. They are not uncertainty estimates, accepted errors, or the thermal span of the current reference state. Test cases retain the fixed nominal-parent scale. This avoids overweighting Salt1 solely because fewer nearby points are admitted. Geometry-derived wall factors and physical case inputs remain fixed. Deterministic bounded training, declared normalization scales, separate raw-unit metrics and leave-one-nominal-out robustness checks are implemented in the source-pinned controller. The same six tests are not reused to select or refit a model. Any later test-informed model version is explicitly development.

Historical localized results must retain their own residual definitions: the localized-CFD Salt4+10Q record has a reduced residual just above the strict0.01W threshold while its separately recorded0.0101W audit passes. That is not a reason to loosen the current native gate or state that every historical result passes it.

Numerical acceptance, equation implementation, CFD fit, transfer to other cases, and physical validation are reported separately. Local corner heat and pressure-loss distributions must be examined even when net heat and hydrostatic pressure look close. No final ten-case agreement claim is made while durable work remains pending.

### Discrepancy, training sensitivity and uncertainty

The deterministic study measures discrepancies on declared observation supports. For observation $j$, case $c$ and response family $f$, let $\widehat y_{cfj}$ be the SAM prediction, $y_{cfj}$ the reference and $s_{cfj}>0$ an engineering scale in the same units. Define signed error $e_{cfj}$ and dimensionless scaled error $r_{cfj}$ by

$$
e_{cfj}=\widehat y_{cfj}-y_{cfj},\qquad r_{cfj}=e_{cfj}/s_{cfj}.
$$

The frozen objective averages squared scaled errors within a case/family, then balances cases within each available family and finally the available families:

$$
M_{cf}=\frac{1}{n_{cf}}\sum_j r_{cfj}^{2},\qquad
J=\frac{1}{|F|}\sum_{f\in F}\frac{1}{|C_f|}\sum_{c\in C_f}M_{cf}.
$$

Here $n_{cf}$ is the admitted observation count, $F$ the available family set and $C_f$ the admitted cases in that family. A missing family or rejected prediction is unavailable evidence, never zero error. Model comparisons require common case/family/observation support. Raw errors in kelvin or mass-flow units, row-pooled root-mean-square error, maximum absolute error and coverage accompany the case-balanced objective; their weightings differ. Historical six-point temperature ranges are deterministic engineering weights, not measurement standard deviations. Preserve the producer's committed score and accumulation order rather than replacing it with a numerically reordered reconstruction.

Each leave-one-nominal-out fit uses three cases and assesses the excluded case afterward. The model family and initialization retain earlier CFD development exposure, including the Salt3-based resistance seed; these are conditional robustness checks. The four held-case errors describe transfer across different cases. Their range is not a prediction interval for one new input. Fold-to-fold coefficient variation describes sensitivity to training membership, not parameter confidence or identifiability. The folds overlap and are not independent samples. Missing or failed folds must remain visible rather than disappearing from an average.

The fixed-case coarse, doubled axial, doubled radial and jointly doubled discretizations describe mesh sensitivity at matching physical supports. They do not establish asymptotic convergence, an extrapolated exact solution or a probability-based grid uncertainty band. Mesh changes, fold variation and reference errors must not be combined in a root-sum-square uncertainty budget without a justified statistical model. The finite search selects an accepted evaluated incumbent; exhaustion of its budget does not establish optimizer convergence or a unique optimum.

No measurement-noise distribution, input covariance or calibrated model-discrepancy distribution has been supplied. Confidence/credible intervals, coverage probabilities and extrapolation guarantees are therefore unsupported by the current study. The six test cases remain retrospective and conditional on supplied cooler duty. Numerical conservation and matching one computational reference do not establish physical validation.

[Source-linked methods assessment and exact reporting keys](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_nominal_constrained_poll_03/known_constraint_poll_05/request28_actual_01/primary_resource_recovery_06/execution_integration_01/primary_fit_loo_boundary_01/METHODS_UNCERTAINTY.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_nominal_constrained_poll_03/known_constraint_poll_05/request28_actual_01/primary_resource_recovery_06/execution_integration_01/primary_fit_loo_boundary_01/METHODS_UNCERTAINTY.md`

### Declared continuation across inadmissible training trials

After the nominal training search stopped at three consecutive rejected trials, its stopping policy was amended explicitly. This is a post-hoc development change made from nominal-case evidence before evaluating another parameter pair. Protected test responses were not used. The original stop, all 25 charged evaluations and the previously accepted best pair remain preserved; the primary limit is still 40 evaluations, leaving at most 15 further evaluations at this boundary.

During an ordinary objective poll, a verified property-table or numerical mass-check rejection remains inadmissible, charged and unscored. It can now advance to the next of the original four search directions and the original step halving after an unsuccessful poll. The rejection counter is retained rather than reset. Unknown failures, unsafe or inconsistent evidence, cache/anchor failures and the predeclared feasibility-seed stops keep their original stopping rules. Model equations, boundaries, property-table admission, conservation thresholds, solver controls, parameter bounds, objective weights and the independent robustness/test guards are unchanged.

This change permits the finite search to explore beyond known inadmissible points; it does not turn a failed state into an accepted prediction. Reaching the evaluation budget or step resolution identifies a finite accepted incumbent, not a proof of local/global optimality, optimizer convergence or physical validity. The policy and its limitations must accompany the final calibration report.

[Readable policy and unchanged assumptions](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/models/nominal_constrained_poll_03/known_constraint_poll_05/README.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/models/nominal_constrained_poll_03/known_constraint_poll_05/README.md`

[Independently checked saved-state transition and exact preserved evidence](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_nominal_constrained_poll_03/known_constraint_poll_05/execution_integration_01/actual_transition25_01/RECEIPT.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_nominal_constrained_poll_03/known_constraint_poll_05/execution_integration_01/actual_transition25_01/RECEIPT.json`

## Execution and source-audit findings

### Primary nominal search: finite selection — December10 local

The model and nominal boundary tables above define this known-cooler-duty study. The four records below add each selected case's complete assumptions, material/source translation and actual executed inputs. Their historical headers were written before execution and retain prepared-case boilerplate; the independent receipt joins the subsequent normal native execution, cleanup, source identities and original six reduced-model gates. These are accepted prior cases reused with matching inputs, not four newly rerun solves.

[salt_1: Actual model/assumptions/boundaries](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/0338f423cd5b870cf0b627ec/actual/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/0338f423cd5b870cf0b627ec/actual/CASE_RECORD.md`

[salt_1: Executed flat input](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/0338f423cd5b870cf0b627ec/actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/0338f423cd5b870cf0b627ec/actual/input.i`

[salt_1: Executed command](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/0338f423cd5b870cf0b627ec/actual/EXACT_NATIVE_COMMAND.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/0338f423cd5b870cf0b627ec/actual/EXACT_NATIVE_COMMAND.json`

[salt_2: Actual model/assumptions/boundaries](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/83d50f223d0efbe25c9447ed/actual/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/83d50f223d0efbe25c9447ed/actual/CASE_RECORD.md`

[salt_2: Executed flat input](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/83d50f223d0efbe25c9447ed/actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/83d50f223d0efbe25c9447ed/actual/input.i`

[salt_2: Executed command](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/83d50f223d0efbe25c9447ed/actual/EXACT_NATIVE_COMMAND.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/83d50f223d0efbe25c9447ed/actual/EXACT_NATIVE_COMMAND.json`

[salt_3: Actual model/assumptions/boundaries](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/97ac6bcb6f233ee499bb88e1/actual/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/97ac6bcb6f233ee499bb88e1/actual/CASE_RECORD.md`

[salt_3: Executed flat input](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/97ac6bcb6f233ee499bb88e1/actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/97ac6bcb6f233ee499bb88e1/actual/input.i`

[salt_3: Executed command](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/97ac6bcb6f233ee499bb88e1/actual/EXACT_NATIVE_COMMAND.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/97ac6bcb6f233ee499bb88e1/actual/EXACT_NATIVE_COMMAND.json`

[salt_4: Actual model/assumptions/boundaries](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/ccb3a126b43f8e005ecfb3a5/actual/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/ccb3a126b43f8e005ecfb3a5/actual/CASE_RECORD.md`

[salt_4: Executed flat input](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/ccb3a126b43f8e005ecfb3a5/actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/ccb3a126b43f8e005ecfb3a5/actual/input.i`

[salt_4: Executed command](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/ccb3a126b43f8e005ecfb3a5/actual/EXACT_NATIVE_COMMAND.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/ccb3a126b43f8e005ecfb3a5/actual/EXACT_NATIVE_COMMAND.json`

[Independent primary-fit boundary and exact execution/receiving commitments](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_nominal_constrained_poll_03/known_constraint_poll_05/request28_actual_01/primary_resource_recovery_06/execution_integration_01/primary_fit_loo_boundary_01/RECEIPT.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_nominal_constrained_poll_03/known_constraint_poll_05/request28_actual_01/primary_resource_recovery_06/execution_integration_01/primary_fit_loo_boundary_01/RECEIPT.json`

The predeclared primary search finished after40 counted requests:17 prior charges and23 records18–40. Cached and rejected requests remain counted; the original held28 and authorized charged29 remain in history. The stopping rule was budget exhaustion. Optimizer convergence and global optimality are unproven.

| Selected quantity | Producer value | Meaning |
|---|---:|---|
| Branch-transport multiplier beta | 0.4214328637393796 | Shared fitted source parameter, dimensionless |
| Distributed-friction multiplier eta | 1.774810169339359 | Shared source parameter; retains earlier CFD-conditioned initialization, dimensionless |
| Joint nominal objective | 0.1570943389341795 | Copied producer-order normalized aggregate; not a percentage or raw physical error |

The final selection is the previously accepted four-case cache point re-admitted as request18. The continuation retained that incumbent. Its four original native runs used the450s profile recorded in their own evidence; the later600s operational profile and separate completion diagnostic were not substituted into those records. The selected values above are copied from the independently joined result and were not recomputed by this report. Prescribed cooler duties constrain total ambient rejection; flow, temperature and local heat responses remain conditional solved quantities.

#### Development provenance and interpretation of leave-one-out checks

[Earlier native PBPipe development and friction conditioning](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/README.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-PAR-010_native_pbpipe_baseline/README.md`

The eta initializer was identified earlier from a nominalSalt3 regional CFD viscous observation. The current feasibility operation does not score response agreement, but that does not make its coefficient provenance target-free. Beta0.25 is the predeclared feasibility seed; it is distinct from the selected beta above. Each leave-one-nominal-out fold creates a fresh three-case search state without using the current primary incumbent. The fixed model and seed family nevertheless retain prior development conditioning, particularly in the Salt3-held fold. These are conditional refitting/robustness checks, not statistically independent model selection or blind validation. Historical TARGET_FREE_SUBSET_FEASIBILITY labels describe the unscored gate operation only.

Leave-one-nominal-out processing has started. The final MODEL_FREEZE and six-case test predictions were absent at the source handoff; their later acceptance must be established separately. No fit, charge, initialization rule, gate or running input was changed for this disclosure.

### December9 completion diagnostics: native execution and receiving are separate

These are computational workflow diagnostics, not new experimental cases or optimizer evaluations. The following case/input records define the models before the outcomes. Their copied preparation headers remain historical source text; the actual execution status is stated separately below.

| Diagnostic | Model, fixed inputs and requested execution |
|---|---|
| SAM Salt1 completion | Exact unresolved request28 input, beta0.3901828637393796 and eta1.7748101693393585. Same native fluid/steel/insulation model, material laws, prescribed cooler duty, mesh, solver and six scientific gates as its full case record. Native allowance600s plus60s cleanup; no new simulated time. The corrected surrounding job allows1800s and does not extend the native600s allowance. |
| Retained CFD14513 | Salt2 minus10% power case, literal archived wallHeatFlux/wallShearStress at retained time14513s, native64MPI and canonical32-region mesh partition. No new CFD time evolution, fluid-state restoration, material evaluation or source change. Native1800s plus120s cleanup; sums of stored wall fields are not full physical-validation or irreversible-pressure-loss results. |

[SAM full scientific case and boundary/input table](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/native28_completion600_headroom02_actual/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/native28_completion600_headroom02_actual/CASE_RECORD.md`

[Diagnostic assumptions and all seven exact source copies](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/models/nominal_constrained_poll_03/request28_completion_diagnostic_01/DIAGNOSTIC_CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/models/nominal_constrained_poll_03/request28_completion_diagnostic_01/DIAGNOSTIC_CASE_RECORD.md`

[Executed SAM deck](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/native28_completion600_headroom02_actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/native28_completion600_headroom02_actual/input.i`

[Actual native command](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/native28_completion600_headroom02_actual/EXACT_NATIVE_COMMAND.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/native28_completion600_headroom02_actual/EXACT_NATIVE_COMMAND.json`

[Resolved execution configuration](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/native28_completion600_headroom02_actual/CONFIG_RESOLVED.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/native28_completion600_headroom02_actual/CONFIG_RESOLVED.json`

[CFD full observation case and source-restoration route](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/stored_wall_cold_time14513_01/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/stored_wall_cold_time14513_01/CASE_RECORD.md`

[Executed private stored-wall dictionary](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/stored_wall_cold_time14513_01/reader/system/StoredWallDict)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/stored_wall_cold_time14513_01/reader/system/StoredWallDict`

[CFD source/caller and exact saved command](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/releases/stored_wall_cold14513_current_01/COMMAND_TEMPLATE.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/releases/stored_wall_cold14513_current_01/COMMAND_TEMPLATE.json`

**SAM:** the native process completed normally in433.752s, with genuine endpoint proofs, cleanup and unchanged source identity. Receiving then stopped because the caller held the same analysis-CPU lock that the original inspector attempted to acquire. The inspector was invoked once; the balance checker was never invoked. No scientific gate, property-domain or schema verdict follows from that receiving failure. It is an integration error, not evidence of solver divergence. The earlier surrounding-job setup rejection consumed zero native solves; this subsequent method diagnostic consumed one. Original request28 remains held and charged; the primary ledger remains28of40, with12 unused.

The failed receiving witness did not commit the Exodus/CSV producer hashes. Any saved-output recovery must preserve that gap and use explicit first-authorized-post-native hashes plus late identity checks. Source preparation for a fresh, zero-native receiving-only case is selected; no additional SAM solve, calibration, score, cache admission or request29 is authorized by this diagnostic.

[Independent SAM diagnostic receiving record](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_nominal_constrained_poll_03/known_constraint_poll_05/request28_actual_01/completion_diagnostic_caller_01/headroom02/actual_01/RECEIPT.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_nominal_constrained_poll_03/known_constraint_poll_05/request28_actual_01/completion_diagnostic_caller_01/headroom02/actual_01/RECEIPT.json`

**Subsequent saved-output recovery:** one receiving-only invocation used fresh copies of the same two saved artifacts and ran the unchanged inspector and balance checker once each. Independent compact receiving accepted all six original scientific gates, the before/after IO-source checks, and source/copy first/late identities. It performed no additional native solve. The first saved-artifact hashes were bound after native completion, not by the original native producer; that provenance gap remains explicit. The old receiving failure and original request28 HOLD remain unchanged. This is acceptance of one diagnostic case, not a final fit, coefficient freeze, optimizer score or six-case test result.

[Canonical saved-output receiving record](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_nominal_constrained_poll_03/known_constraint_poll_05/request28_actual_01/saved_receiving_source_01/actual_01/RECEIPT.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_nominal_constrained_poll_03/known_constraint_poll_05/request28_actual_01/saved_receiving_source_01/actual_01/RECEIPT.json`

The reviewed finite next step is a fixed prospective600s native allowance and one freshly charged request29 at the unresolved request28 point and direction. The one-use repeat prevents the ordinary duplicate-point guard from silently skipping the unresolved direction. Original request28, its charge, history, rejection count and search position remain; the primary limit stays40 and12 future charges remain before29 is issued. No diagnostic score or cache entry is adopted. Native acceptance must be checked before requiring a receiving witness; an accepted native with a missing witness still causes HOLD. Scoring, parameter bounds, search directions, physical gates and test-data isolation remain unchanged.

The600s diagnostic completed in433.752s, below the earlier450s limit. This does not show that the larger allowance caused success, explain the original watchdog's rejected snapshot, or demonstrate speedup. The resource choice is a disclosed operational margin. Execution-source integration, an independently received metadata-only state transition, current resources and a separate runtime release are still required; they have not yet occurred.

[Finite method assessment](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_nominal_constrained_poll_03/known_constraint_poll_05/request28_actual_01/PROSPECTIVE_RESOURCE_RECOVERY_METHOD.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_nominal_constrained_poll_03/known_constraint_poll_05/request28_actual_01/PROSPECTIVE_RESOURCE_RECOVERY_METHOD.json`

[Selected source integration and preserved accounting](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/coordination/CURRENT_PRIMARY_RESOURCE_RECOVERY06_SELECTION.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/coordination/CURRENT_PRIMARY_RESOURCE_RECOVERY06_SELECTION.json`

### Resource06 live calibration checkpoint — December9 local

The next records explain the actual four nominal cases before the acceptance statement. They use the same source-defined fluid/steel/insulation model and case boundaries tabulated above, with one shared candidate beta0.3901828637393796/eta1.7748101693393585. The source preparation headers are preserved; adjacent actual commands and receiving records supply execution status.

[salt_1 full case/model/BC record](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_06_resource_recovery_01/study/source_72e2f9a631d4ef47/evaluations/7a1e6441bc9856e835fc15e4/actual/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_06_resource_recovery_01/study/source_72e2f9a631d4ef47/evaluations/7a1e6441bc9856e835fc15e4/actual/CASE_RECORD.md`

[salt_1 executed deck](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_06_resource_recovery_01/study/source_72e2f9a631d4ef47/evaluations/7a1e6441bc9856e835fc15e4/actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_06_resource_recovery_01/study/source_72e2f9a631d4ef47/evaluations/7a1e6441bc9856e835fc15e4/actual/input.i`

[salt_1 actual native CLI](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_06_resource_recovery_01/study/source_72e2f9a631d4ef47/evaluations/7a1e6441bc9856e835fc15e4/actual/EXACT_NATIVE_COMMAND.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_06_resource_recovery_01/study/source_72e2f9a631d4ef47/evaluations/7a1e6441bc9856e835fc15e4/actual/EXACT_NATIVE_COMMAND.json`

[salt_2 full case/model/BC record](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_06_resource_recovery_01/study/source_72e2f9a631d4ef47/evaluations/7d6583853f50b07628c2ec3f/actual/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_06_resource_recovery_01/study/source_72e2f9a631d4ef47/evaluations/7d6583853f50b07628c2ec3f/actual/CASE_RECORD.md`

[salt_2 executed deck](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_06_resource_recovery_01/study/source_72e2f9a631d4ef47/evaluations/7d6583853f50b07628c2ec3f/actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_06_resource_recovery_01/study/source_72e2f9a631d4ef47/evaluations/7d6583853f50b07628c2ec3f/actual/input.i`

[salt_2 actual native CLI](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_06_resource_recovery_01/study/source_72e2f9a631d4ef47/evaluations/7d6583853f50b07628c2ec3f/actual/EXACT_NATIVE_COMMAND.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_06_resource_recovery_01/study/source_72e2f9a631d4ef47/evaluations/7d6583853f50b07628c2ec3f/actual/EXACT_NATIVE_COMMAND.json`

[salt_3 full case/model/BC record](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_06_resource_recovery_01/study/source_72e2f9a631d4ef47/evaluations/fe1e5a2f4f7a18dec3589be7/actual/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_06_resource_recovery_01/study/source_72e2f9a631d4ef47/evaluations/fe1e5a2f4f7a18dec3589be7/actual/CASE_RECORD.md`

[salt_3 executed deck](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_06_resource_recovery_01/study/source_72e2f9a631d4ef47/evaluations/fe1e5a2f4f7a18dec3589be7/actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_06_resource_recovery_01/study/source_72e2f9a631d4ef47/evaluations/fe1e5a2f4f7a18dec3589be7/actual/input.i`

[salt_3 actual native CLI](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_06_resource_recovery_01/study/source_72e2f9a631d4ef47/evaluations/fe1e5a2f4f7a18dec3589be7/actual/EXACT_NATIVE_COMMAND.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_06_resource_recovery_01/study/source_72e2f9a631d4ef47/evaluations/fe1e5a2f4f7a18dec3589be7/actual/EXACT_NATIVE_COMMAND.json`

[salt_4 full case/model/BC record](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_06_resource_recovery_01/study/source_72e2f9a631d4ef47/evaluations/70641076fc44bb1ed014ad98/actual/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_06_resource_recovery_01/study/source_72e2f9a631d4ef47/evaluations/70641076fc44bb1ed014ad98/actual/CASE_RECORD.md`

[salt_4 executed deck](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_06_resource_recovery_01/study/source_72e2f9a631d4ef47/evaluations/70641076fc44bb1ed014ad98/actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_06_resource_recovery_01/study/source_72e2f9a631d4ef47/evaluations/70641076fc44bb1ed014ad98/actual/input.i`

[salt_4 actual native CLI](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_06_resource_recovery_01/study/source_72e2f9a631d4ef47/evaluations/70641076fc44bb1ed014ad98/actual/EXACT_NATIVE_COMMAND.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_06_resource_recovery_01/study/source_72e2f9a631d4ef47/evaluations/70641076fc44bb1ed014ad98/actual/EXACT_NATIVE_COMMAND.json`

The corrected workflow passed fresh current-allocation, executable/library/calibration, CPU/RAM and owned-step admission. Its requested40h step is a resource ceiling inside the existing interactive allocation, not a completion or durability guarantee. Actual parent/step deadlines and complete-wave reserves govern dispatch; no new wave may start without enough time to finish and receive it.

Independent compact receiving accepted request29 as the explicitly charged repeat of unresolved28. All four cases were NEW_EVALUATION with genuine normal native completion, cleanup, original IO/source/prefix checks and all six original numerical gates. No diagnostic result was adopted as its score or cache. At the immutable boundary snapshot, request30 was charged and pending, with30 primary charges and10 unused. The retained best candidate was still18. Acceptance of29 does not establish an improved fit, completed optimization, physical validity or test-case prediction.

[Independent first-live boundary record](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_nominal_constrained_poll_03/known_constraint_poll_05/request28_actual_01/primary_resource_recovery_06/execution_integration_01/live_boundary29_30_01/RECEIPT.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_nominal_constrained_poll_03/known_constraint_poll_05/request28_actual_01/primary_resource_recovery_06/execution_integration_01/live_boundary29_30_01/RECEIPT.json`

[Current runtime authority and complete fixed limits](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/coordination/CURRENT_NATIVE_PRIMARY_RESOURCE06_RELEASE.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/coordination/CURRENT_NATIVE_PRIMARY_RESOURCE06_RELEASE.json`

**CFD:** the native utility exited0 after814.561s and cleanup completed without a timeout action. The observation nevertheless remains unaccepted: its required original scheduler query timed out and returned no running64-task step record. The captured query began42.189s after phase start and finished766.484s before native exit. This separates the query failure from the earlier batch's native time cap; it does not supply the missing scheduler response or make the old process flag pass.

All64 timing records retained their endpoints. The median phase-start-to-observer-entry interval was470.587s; it mixes bootstrap, mesh/field loading, dynamic compilation/loading and scheduling. The median zone-to-wall-completion interval was338.559s; it includes wall work, parallel reductions and row writing. These intervals are not pure compilation, file-read or compute measurements, and they are not a validated linear forecast for all963 remaining samples. The source performs128 individual reductions per physical wall patch/time. A private bulk-sum prototype is in source review and still needs numerical equivalence and actual runtime qualification. The full old-observation offline adapter stopped on a specific generated-code/library-use provenance gap and is preserved unused. The old summary may instead serve only as an explicitly unqualified software regression fixture; a new bulk observation must independently pass every current gate. Fixture agreement is not a qualified scientific baseline, accuracy target or controlled speedup measurement. No bulk rollout, output acceptance or native retry follows from these timing records.

[Independent CFD timing/failed-query record](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_stored_wall_reader_01/cold_time_14513_01/actual_01/RECEIPT.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_stored_wall_reader_01/cold_time_14513_01/actual_01/RECEIPT.json`

#### First generated-use bulk verification: rejected before acceptance

[Actual retained-field observer case and source/input definitions](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/stored_wall_bulk14513_generated02_01/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/stored_wall_bulk14513_generated02_01/CASE_RECORD.md`

[Producer-bound technical error context](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/BULK14513_TECHNICAL_ERROR_CONTEXT.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/BULK14513_TECHNICAL_ERROR_CONTEXT.json`

The first verification exited1 with cleanup and reached neither generated-code qualification nor the old-fixture branch. The technical error was `Make/options:8: missing separator`. Exact generated inputs showed missing Make continuation characters around the added compiler/linker flags. A source-only successor repairs two continuation characters and aligns its strict generated-name checks with the actual dictionary key, `x1_native_right_leg`. That historical program identifier does not restrict the operator to one leg: the unchanged mathematical code covers the canonical32 regions and selected physical wall patches.

The generated-use proof still requires the actual operator library on all64 ranks and exact named generated source/Make/library commitments. Synthetic GNU Make parse-only controls reproduce the predecessor error and parse the correction. Scientific sums, query10s, native1800s/cleanup120s and all original observation gates remain unchanged. This is source/API acceptance, not compilation, new observation acceptance, regression success or production rollout.

[Exact minimal Make/name source review](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_stored_wall_reader_01/bulk_reduction_01/codegen_name_03/REVIEW_DISPOSITION.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_stored_wall_reader_01/bulk_reduction_01/codegen_name_03/REVIEW_DISPOSITION.json`

[Fixture-only comparison-policy amendment](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/coordination/BULK14513_COMPARISON_POLICY_ADDENDUM.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/coordination/BULK14513_COMPARISON_POLICY_ADDENDUM.json`

#### Corrected single-time bulk observer: accepted

[Actual model, assumptions, stored-field inputs and observation limits](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/stored_wall_bulk14513_codegen03_01/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/stored_wall_bulk14513_codegen03_01/CASE_RECORD.md`

[Independent receiving receipt](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_stored_wall_reader_01/bulk_reduction_01/codegen_name_03/execution_caller_01/actual_01/RECEIPT.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_stored_wall_reader_01/bulk_reduction_01/codegen_name_03/execution_caller_01/actual_01/RECEIPT.json`

The corrected observer compiled and completed normally. The native phase took58.126s and the complete caller took94.898s. All64 ranks, the required current scheduler proof, copied source identities, constant-mesh and wall-support checks, units, cleanup and actual generated-operator use passed. This accepts one stored-wall-only observation at salt2_lo10q time14513; it does not certify the original CFD solution or its wall model.

Only after that new observation passed did the software-regression comparison read the old unqualified summary. All419 numeric entries and the complete keys, counts, units and footer agreed within the existing tolerances. The old summary remains unqualified. These runs do not establish a controlled speedup or an accuracy comparison.

The subsequent four-time check below tests multi-time receiving while preserving the native1800s/cleanup120s limits. The single-time result alone did not authorize further execution.

#### Four-time stored-wall check: accepted

[Four-time model, retained inputs and observation definitions](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/stored_wall_bulk_fourtime04_01/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/stored_wall_bulk_fourtime04_01/CASE_RECORD.md`

[Independent receiving receipt](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_stored_wall_reader_01/bulk_reduction_01/four_time_04/revision_02_final/execution_caller_01/actual_01/RECEIPT.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_stored_wall_reader_01/bulk_reduction_01/four_time_04/revision_02_final/execution_caller_01/actual_01/RECEIPT.json`

All four retained times14508,14509,14511 and14512 passed the stored-wall-only observation checks. The native phase exited normally in47.890s; the complete caller took105.795s. Each time has64 genuine rank records, source and mesh/support checks, plus distinct generated-use record identities. All256 records and the shared actual generated library/source commitments passed receiving. No old fixture was read and no partial-prefix acceptance was used.

Together with previously accepted14507 and14513, this leaves958 of the original964 partial-field samples. The full-field159-frame collection remains separate. The next preparation enumerates the remaining partial samples in bounded chunks; no full-window mean, stationarity, physical wall fidelity or controlled speedup is established by this four-time check.

#### Remaining-window rollout: three windows received, fourth held

[First16-time chunk: actual model, retained inputs and observation limits](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/stored_wall_partial958_rollout16_01/chunks/salt2_lo10q__001/actual/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/stored_wall_partial958_rollout16_01/chunks/salt2_lo10q__001/actual/CASE_RECORD.md`

[Independent first-chunk receiving](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_stored_wall_reader_01/bulk_reduction_01/declared_chunk16_05/revision_03_final/execution_rollout16_01/first_chunk_actual_01/RECEIPT.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_stored_wall_reader_01/bulk_reduction_01/declared_chunk16_05/revision_03_final/execution_rollout16_01/first_chunk_actual_01/RECEIPT.json`

The first16-time chunk passed the stored-wall-only checks, including64 ranks for each time and1024 distinct generated-use record identities. Its native phase exited normally with cleanup and unchanged source/copy commitments. This independently received boundary accounts for22 selected samples including the six earlier observations. It does not certify the entire958-sample rollout or964-sample collection, and it does not establish a time-window mean or stationarity.

The issued remaining-window controller selected63 predeclared chunks, at most16 times per chunk. It skips those six prior observations, keeps the full159-frame lane separate and retains the1800s native/120s cleanup limits. Its32h maximum execution window is further limited by the actual parent/step deadline, cleanup reserves and fresh per-chunk resource checks. On rejection or insufficient time it records the accepted chunks and exact unattempted suffix; it neither retries nor accepts an unqualified failed prefix. The interactive-allocation dependency remains explicit.

The later terminal record supersedes that first-chunk checkpoint. Before interpreting the failure, the [fourth-case model, stored inputs and observation definitions](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/stored_wall_partial958_rollout16_01/chunks/salt4_hi10q__001/actual/CASE_RECORD.md) specify the same stored-wall-only problem and original acceptance rules.

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/stored_wall_partial958_rollout16_01/chunks/salt4_hi10q__001/actual/CASE_RECORD.md`

Independent receiving accepted47 chunks:717 new samples plus the six prior samples, giving723 of964 requested samples. Salt2 minus10%, Salt2 plus10% and Salt4 minus10% each have all241 samples; Salt4 plus10% has none accepted. Its first16-sample chunk was rejected and the remaining225 samples were not attempted. The failed prefix is not included in the accepted collection. The required four-window aggregation remains held. The prepared averaging route assumed one completely successful63-chunk run, so it cannot simply be pointed at the accepted723 samples plus a future241-sample recovery. A versioned admission adapter is being prepared to require the exact, nonoverlapping964-sample collection and retain both producer histories. The window statistics and four-case requirement are unchanged.

[Source compatibility check for complete-window admission](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/models/cfd_postprocess_source/stored_wall_reader_01/window_aggregation_01/FOURTH_WINDOW_SOURCE_COMPATIBILITY_NOTE_2026-12-10.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/models/cfd_postprocess_source/stored_wall_reader_01/window_aggregation_01/FOURTH_WINDOW_SOURCE_COMPATIBILITY_NOTE_2026-12-10.json`

The guard observed an empty rank-zero command line while the recorded PID, start identity, user and executable identity matched. It stopped the owned step and verified cleanup. This establishes the observed rejection, not its cause: no replacement command, physical failure or timeout was demonstrated. A source diagnosis is in progress; no retry or acceptance-rule change follows from this record. Literal stored-wall observations still do not establish physical wall fidelity, full-fluid energy closure or stationarity.

[Independent terminal receiving and exact input/evidence routes](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_stored_wall_reader_01/bulk_reduction_01/declared_chunk16_05/revision_03_final/execution_rollout16_01/terminal_actual_01/RECEIPT.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_stored_wall_reader_01/bulk_reduction_01/declared_chunk16_05/revision_03_final/execution_rollout16_01/terminal_actual_01/RECEIPT.json`

#### Fourth-window recovery: first16 received

The [actual Salt4 plus10% retained-field case and observation definition](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/stored_wall_fourth241_coherent_recovery_01/chunks/salt4_hi10q__001/actual/CASE_RECORD.md) describes this distinct recovery attempt under the reviewed process-measurement policy. Its bound executed worker release and input/source recipes are retained in the independent receipt. The case text was first hash-bound after this attempt, with that custody limit stated explicitly.

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/stored_wall_fourth241_coherent_recovery_01/chunks/salt4_hi10q__001/actual/CASE_RECORD.md`

Independent receiving accepted the first16 new observations, including64 genuine ranks for each time,1024 distinct generated-use record identities, exact source/mesh/support commitments, normal exit and owned cleanup. Together with the separately received original723, this accounts for739 selected samples at this boundary. It does not qualify all241 recovery samples or all964 requested samples;225 new samples are outside this receipt. The serial recovery remains active.

The optional command-line recheck and original rejection records were absent for this chunk. No cause of the earlier failure, use of the new recheck, speed improvement, mean or stationarity is inferred. The old failed16-sample attempt remains rejected and has not been relabelled.

[Independent first16 recovery boundary, executed inputs and evidence limits](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_stored_wall_reader_01/bulk_reduction_01/declared_chunk16_05/revision_03_final/execution_rollout16_01/terminal_actual_01/coherent_argv_source_06/fourth241_integration_07/revision_02_worker_final/first16_actual_01/RECEIPT.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_stored_wall_reader_01/bulk_reduction_01/declared_chunk16_05/revision_03_final/execution_rollout16_01/terminal_actual_01/coherent_argv_source_06/fourth241_integration_07/revision_02_worker_final/first16_actual_01/RECEIPT.json`

### Earlier execution checkpoints (preserved)

A durable exact-baseline pilot has been submitted as job3656579 on NuclearEnergy/ASC23046; its terminal receipt determines actual outcome. It checks the preserved baseline and measures serial versus paired execution before production packing. The first new include-mask parser check failed solely on three unused summary-power assignments; that rejected attempt is preserved. Removing those metadata-only declarations allowed the corrected Salt3 mask to pass the native parser. All ten masks and all ten resolved decks subsequently passed actual native parser checks (20/20); this is input syntax acceptance, not a physics-solve result. Calibration acceptance is reported from its own receipts, not inferred here.

The [Salt1 candidate model/input table](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_01/study/source_0ca0948f52bcc93b/evaluations/f4863069c20328b14d441aa8/actual/CASE_RECORD.md) records the evaluated boundary problem, beta0.5 and eta2.5. Its initial preparation header is preserved; the adjacent actual completion records the subsequent native run, unchanged input identity and separate postprocessing rejection.

Case path: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_01/study/source_0ca0948f52bcc93b/evaluations/f4863069c20328b14d441aa8/actual/CASE_RECORD.md`.

The current-node training driver stopped after three consecutive rejected candidates, as originally specified. A saved-output diagnostic traced Salt1's rejection to the declared fluid-property domain check. In the first failing section, pipe_11, all three temperatures are finite; its local range is419.380007–420.630875K, with one node below the420K table boundary. This is a section diagnostic, not the global temperature range. The original rejection remains. Training and the six-case assessment are incomplete; a numerical endpoint alone does not establish admissible properties or accepted heat balances. A versioned successor now checks at most three predeclared coefficient pairs for admissibility before fitting: (beta,eta)=(0.25,1.7748101693393585), (0,1.7748101693393585), then (0,1). It selects the first pair passing all original checks, without scoring response agreement. These attempts consume the existing40-candidate budget. Each leave-one-nominal-out fit checks only its three fitting cases. Physical initial temperature/velocity, properties, bounds, scorer and protected test-data sequence remain unchanged. If no declared pair is feasible, that stage stops. The original three-rejected-objective rule is retained and also enforced before resuming persisted rejected trials. This is an explicit optimizer-initialization policy change, not an extension of property validity. The successor is launched; a complete fit and six-case assessment are not yet accepted.

### Later calibration stop and selected constrained-search source preparation

The [candidate013 model, assumptions, boundaries and executed inputs](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/0cf604d20497d3dbbe3705b2/actual/CASE_RECORD.md) control this diagnostic.

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/0cf604d20497d3dbbe3705b2/actual/CASE_RECORD.md`

The second native workflow stopped after three consecutive receiving rejections. A bounded saved-output diagnostic reproduced the unchanged fluid-property predicate in candidate013: its first failing section, pipe_18, has seven finite nodal temperatures spanning419.803150–420.210620K, with a value below the420K lower table bound. This is a section diagnostic, not a global temperature range. Native process completion does not override that property limit. Later conservation checks were not reached, and candidates014–015 remain unclassified rather than being relabeled by analogy.

The [selected continuation policy](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/coordination/CURRENT_NATIVE_CONSTRAINED03_SELECTION.json) records the selected search method. A subsequently reviewed continuation was launched once, but its startup check stopped at saved-score identity qualification before any new native solve or charged request. The original17 consumed requests and scientific limits remain unchanged.

The scorer sums case errors in Python set iteration order. An independent source review confirmed that the original unsorted JSON writer retains the original per-case sum order. A narrow correction is being prepared to reconstruct saved aggregates in that recorded order and require exact agreement for every accepted cached candidate. No score tolerance, target change or old-score rewrite is admitted; the historical failed-process mismatch has not been proven from enumeration alone.

[Actual startup failure and zero-new-call record](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/NATIVE_CONSTRAINED03_CACHE_HOLD_HANDOFF.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/NATIVE_CONSTRAINED03_CACHE_HOLD_HANDOFF.json`

[Exact saved-score reconstruction prerequisites](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_nominal_constrained_poll_03/execution_integration_01/cache_score_policy_01/METHOD_VERDICT.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_nominal_constrained_poll_03/execution_integration_01/cache_score_policy_01/METHOD_VERDICT.json`

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/coordination/CURRENT_NATIVE_CONSTRAINED03_SELECTION.json`

It replaces penalty-driven Powell trials with a deterministic feasible-incumbent coordinate poll. The dimensionless beta and eta retain their original bounds0–1 and1–4. Initial poll steps are0.125 and0.375, one eighth of those spans, in the fixed order positive beta, negative beta, positive eta, negative eta. Only a point passing all required fit-case checks receives the unchanged response score. A complete poll without improvement halves both steps. Unknown source/runtime/receiving failures hold the search; confirmed domain rejections remain unscored and still count toward the original three-rejection stop. No property range or scientific threshold is relaxed, and no global optimizer convergence is claimed.

The original budget is not reset: one feasibility attempt plus sixteen objective requests consumed seventeen of forty. At most twenty-three additional requests remain, including a genuine re-admission of the best previously accepted cache point as the first counted request. Original records remain immutable. Reuse requires identical parameter/input, native/receiving and target/score commitments. Each leave-one-nominal-out fit starts a fresh subset state from the fixed feasibility-seed policy on its own three cases; it does not use the current four-case optimum. That policy retains the earlier Salt3 CFD-conditioned eta initializer, so the source-provenance qualification in the December10 primary-fit section applies. Protected test responses remain unavailable until a frozen model and all required accepted test predictions exist.

Master's replay requires more than importing the current default solver. The original wrappers have hardcoded output roots/warm starts/preflight dependencies, and the current configuration loader reads validation targets at import. The owned replay adapter removes the target-loading/reporting layer, preserves equation implementations and routes outputs into this campaign. No external thesis or solver source is edited. The instrumented single-case pilot3656867 and conditional matrix source use strict independent numerical gates. Matrix work may expand only after actual pilot and paired-equivalence acceptance; source preparation alone grants no result acceptance. The localized nine-candidate grid now has a reviewed conditional common-nine comparison: four flows, two Salt1 point temperatures and three left-leg transport temperatures. The other nine nominal temperature rows lack matching finite spatial support in the retained master geometry and are excluded explicitly. All36 nominal candidate cases must pass before selection; the unchanged native primary objective retains all18 rows. A common-nine comparison requires rescoring both model families on those same rows and disclosing their different fitting coverage. Selection freezes before six predictions; master test-response scoring remains withheld pending its own support and provenance checks. No flow-only substitute or physical frame-equivalence claim is made.

The [master pilot case and input table](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/models/master_replay/2026-12-09_pilot_export_assessment_01/ASSESSMENT.md) controls the following failure diagnosis.

Case path: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/models/master_replay/2026-12-09_pilot_export_assessment_01/ASSESSMENT.md`.

A current-node diagnostic preserved the returned state before the original observer rejected its geometry. One of217 returned segments had identical endpoints: two different floating-point split fractions mapped to the same source coordinate. The raw core flags do not establish the independent root and heat-balance checks, which were not committed. The selected correction coalesces only fractions whose source coordinates are exactly equal, retains parent endpoints and all distinct positions, and records the original fractions. It changes the numerical mesh; it is not a claim of an unchanged historical solution. The original217-row output is preserved. Thirteen constructed source checks passed. The subsequent [corrected case and actual inputs](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/master_pilot_04_exact_grid_current_node/result/CASE_RECORD.md) identify the new discretization before its outcome: the C6/Salt3 case completed and passed the original independent pressure-root, periodic-temperature and reduced source/heat checks. Physical validation remains false, and this one case does not release the full model matrix. No distance tolerance, heat threshold or solver tolerance is relaxed.

Corrected case path: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/master_pilot_04_exact_grid_current_node/result/CASE_RECORD.md`.

The [versioned grid correction and reproduction details](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/models/master_replay/2026-12-09_pilot_export_assessment_01/grid_correction_01/README.md) identify the new source.

Source path: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/models/master_replay/2026-12-09_pilot_export_assessment_01/grid_correction_01/README.md`.

A separate source discrepancy is being retained explicitly: thesis prose and retained localized code differ in distribution of fixedjunction conductance. Any replay identifies which implementation it uses. We do not silently repair the physics to match a narrative.

## Recovery of the retained CFD data and complete postprocessing

The master’s retained documentation identified the shared ten-case archive collection. On December9, current-node processing verified the complete compressed checksums and restored the selected case inputs, meshes, checkpoints and scalar histories for all ten cases. The two-stream controller took4894.1135s. The source archives remain unchanged. These receipts establish recovery of the requested data; they do not establish CFD convergence or physical validity.

All ten restored setup dictionaries then passed the declared property, thermal-boundary, laminar/Fourier-transport and volume-source semantic checks. These are source-dictionary checks, not a replay of the original CFD evolution. The [recovery actual summary](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/coordination/RECOVERY_ACTUAL_COMPACT_SUMMARY.json) and [setup actual summary](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/coordination/SETUP_ACTUAL_COMPACT_SUMMARY.json) identify the worker receipts and evidence limits.

Actual receipt summaries: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/coordination/RECOVERY_ACTUAL_COMPACT_SUMMARY.json`; `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/coordination/SETUP_ACTUAL_COMPACT_SUMMARY.json`.

Scalar processing received all twenty fluid and wall temperature-history groups. The first attempt received19 of20 because Salt1's regular2954488-byte wall file exceeded a2MiB input bound. The4MiB-only successor completed all20groups in39.1041s, preserving the32MiB total bound, source identities, coordinates, time-window definitions and temperature calculations. The previous partial output is preserved. No data were removed or sanitized to pass the check. This receiving result does not establish stationarity, sensor equivalence, CFD physical accuracy or completed volume-field postprocessing.

The compact scalar receipt summary is `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/coordination/SCALAR_ACTUAL_COMPACT_SUMMARY.json`. New histories remain excluded from the frozen calibration objective. They do not authorize a test-informed refit.

Scientific postprocessing is a separate stage. It must first qualify one restored case’s 64-rank OpenFOAM runtime, source-state restoration, observation schema and physical region partition. Only then may the same reviewed operation expand across the ten cases and retained time frames. The coverage checklist distinguishes twelve observation lanes: conservative regional balances, cut transport, point/ray temperatures, material-wall nodes, wall-only traction, major/minor hydraulic losses and temporal storage among them. A failed comparison of saved wall fields with recomputed native operators remains a failed comparison; newly generated auxiliaries cannot serve as independent verification of their own generating operator.

Current-node execution is being used because the batch queue remains congested. Queued duplicates are protected before local launches. The native all-window and primary interface/geometry workflows retain their original first-case runtime checks and65-physical-core requirement. The accepted Salt3 pilot measured256distinct physicalcores, correcting the earlier128-core planning assumption. Serial continuation is selected while separate-group numerical equivalence and throughput are checked before production concurrency increases. Report jobs collect actual receipts; a process launch does not establish completed analysis. Historical ray geometry is older and schematic, without matching current mesh identity. It cannot be silently substituted for the restored cases; mesh-bound geometry is the selected prerequisite.

The serialized field-observation stage has now received the declared checkpoint observation for each of the ten cases. Of30 requested retained frame calls,29 passed and Salt1 time7875 was rejected during controlled-fatal capture. The separate two-worker experiment also rejected one incompletely serialized fatal report, so production concurrency remains one. No changed flow equation or different physical fatal has been identified by the bounded log diagnosis; the incomplete reports remain rejected. Only Salt1 contains a retained multi-frame field window in this restored collection. The other nine cases each have one complete retained field time, which cannot establish a temporal field average. Interface/geometry extensions and remaining observation qualifications are separate stages.

Every lane must publish either an actual qualified result or a precise missing-input/failure record. Missing evidence is not zero error. A primary snapshot, a historical scalar mean and an endpoint storage secant are different observations. Full five-family comparison and predictive transfer remain unqualified while these actual results are pending. The new observations are excluded from the frozen calibration targets; they cannot silently trigger a test-informed refit.

### Original ray definitions and current-mesh profile preparation

The bounded metadata search checked the ten explicitly named original/current restored source roots and selected member-name indexes. Those roots exist, but the exact original landmark sampling dictionary, its exact output directory and matching selected-index sample names were not found at the checked locations. Three named historical extraction roots were also absent there. Selected indexes are not exhaustive archive inventories: these findings do not establish global absence or deletion.

The original ray geometry and core-statistic provenance therefore remain unqualified. A separately declared current-mesh profile operator is now selected for source preparation only. It must first establish a physical section, connected fluid geometry, declared frame and sample order; no guessed centerline, circular radius, nearest projection or response-dependent placement is permitted. Geometry must be qualified before any separately reviewed temperature/velocity sampling. This new preparation does not replace the original ray operator, change calibration targets or establish that profiles have been sampled. Ambiguous geometry remains a hold.

[Exact bounded availability qualification](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_postprocess_coverage_01/point_ray_source_assessment_01/ORIGINAL_RAY_AVAILABILITY_01.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_postprocess_coverage_01/point_ray_source_assessment_01/ORIGINAL_RAY_AVAILABILITY_01.json`

### Seven held full-field frames: recorded execution failures

The following model/input records define these retained-field observers; none starts new CFD evolution.

[salt2_hi10q / retained time 12279: actual model and inputs](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_retained_complete_frames_02_copy/salt2_hi10q__12279/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_retained_complete_frames_02_copy/salt2_hi10q__12279/CASE_RECORD.md`

[salt2_hi10q / retained time 13700: actual model and inputs](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_retained_complete_frames_02_copy/salt2_hi10q__13700/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_retained_complete_frames_02_copy/salt2_hi10q__13700/CASE_RECORD.md`

[salt2_hi10q / retained time 13760: actual model and inputs](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_retained_complete_frames_02_copy/salt2_hi10q__13760/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_retained_complete_frames_02_copy/salt2_hi10q__13760/CASE_RECORD.md`

[salt2_hi5q / retained time 9773: actual model and inputs](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_retained_complete_frames_02_copy/salt2_hi5q__9773/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_retained_complete_frames_02_copy/salt2_hi5q__9773/CASE_RECORD.md`

[salt2_lo10q / retained time 14755: actual model and inputs](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_retained_complete_frames_02_copy/salt2_lo10q__14755/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_retained_complete_frames_02_copy/salt2_lo10q__14755/CASE_RECORD.md`

[salt2_lo5q / retained time 10270: actual model and inputs](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_retained_complete_frames_02_copy/salt2_lo5q__10270/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_retained_complete_frames_02_copy/salt2_lo5q__10270/CASE_RECORD.md`

[salt4_hi10q / retained time 15640: actual model and inputs](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_retained_complete_frames_02_copy/salt4_hi10q__15640/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_retained_complete_frames_02_copy/salt4_hi10q__15640/CASE_RECORD.md`

[Bounded seven-frame classification](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_post_overlay_serial_01/actual_terminal_01/SEVEN_HELD_FRAME_CLASSIFICATION.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_post_overlay_serial_01/actual_terminal_01/SEVEN_HELD_FRAME_CLASSIFICATION.json`

Five wrappers recorded a missing-file exception without preserving its filename or call site. Two rejected an empty rank-zero argument list while other target-identity fields remained recorded. All seven were stopped by owned cleanup before the1800s limit; all seven required current64-rank scheduler queries succeeded. These records do not establish a missing scientific field, an allowed execution transition, a physical-model failure or a reason to increase timeouts.

The selected next preparation adds bounded exception and owned-child context to one fresh Salt2+10% retained-time12279 observer, keeping its operator, arguments and acceptance rules unchanged. It is not a seven-frame blind retry or a completed diagnostic. The152 accepted observations and the original outer exit134 with unknown cause remain preserved.

### Master-model execution failures — December10 classification

The five affected cases are defined below before interpreting their failures. These are corrected-grid replays of retained master model forms. Their historical-source and known-duty cooling conditions differ; they are not exact replays of an archived master executable. The linked case records contain the geometry, equations, material assumptions, boundaries and controls. Their configuration and case hashes were first observed after failure, rather than committed by the original producer.

| Model | Cooling lane | Case | Actual model, assumptions and inputs |
|---|---|---|---|
| Localized-0.60 | historical-source | salt_3 | [Full case and boundaries](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/master_corrected_matrix_01/matrix/Localized-0.60__historical-source__salt_3/worker/result/CASE_RECORD.md)<br>`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/master_corrected_matrix_01/matrix/Localized-0.60__historical-source__salt_3/worker/result/CASE_RECORD.md`; [actual configuration](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/master_corrected_matrix_01/matrix/Localized-0.60__historical-source__salt_3/worker/result/CONFIGURATION.json)<br>`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/master_corrected_matrix_01/matrix/Localized-0.60__historical-source__salt_3/worker/result/CONFIGURATION.json` |
| Localized-0.60 | known-duty-response | salt_3 | [Full case and boundaries](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/master_corrected_matrix_01/matrix/Localized-0.60__known-duty-response__salt_3/worker/result/CASE_RECORD.md)<br>`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/master_corrected_matrix_01/matrix/Localized-0.60__known-duty-response__salt_3/worker/result/CASE_RECORD.md`; [actual configuration](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/master_corrected_matrix_01/matrix/Localized-0.60__known-duty-response__salt_3/worker/result/CONFIGURATION.json)<br>`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/master_corrected_matrix_01/matrix/Localized-0.60__known-duty-response__salt_3/worker/result/CONFIGURATION.json` |
| Localized-1.10 | historical-source | salt_3 | [Full case and boundaries](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/master_corrected_matrix_01/matrix/Localized-1.10__historical-source__salt_3/worker/result/CASE_RECORD.md)<br>`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/master_corrected_matrix_01/matrix/Localized-1.10__historical-source__salt_3/worker/result/CASE_RECORD.md`; [actual configuration](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/master_corrected_matrix_01/matrix/Localized-1.10__historical-source__salt_3/worker/result/CONFIGURATION.json)<br>`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/master_corrected_matrix_01/matrix/Localized-1.10__historical-source__salt_3/worker/result/CONFIGURATION.json` |
| Localized-1.10 | known-duty-response | salt_3 | [Full case and boundaries](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/master_corrected_matrix_01/matrix/Localized-1.10__known-duty-response__salt_3/worker/result/CASE_RECORD.md)<br>`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/master_corrected_matrix_01/matrix/Localized-1.10__known-duty-response__salt_3/worker/result/CASE_RECORD.md`; [actual configuration](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/master_corrected_matrix_01/matrix/Localized-1.10__known-duty-response__salt_3/worker/result/CONFIGURATION.json)<br>`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/master_corrected_matrix_01/matrix/Localized-1.10__known-duty-response__salt_3/worker/result/CONFIGURATION.json` |
| P1 | historical-source | salt_4 | [Full case and boundaries](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/master_corrected_matrix_01/matrix/P1__historical-source__salt_4/worker/result/CASE_RECORD.md)<br>`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/master_corrected_matrix_01/matrix/P1__historical-source__salt_4/worker/result/CASE_RECORD.md`; [actual configuration](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/master_corrected_matrix_01/matrix/P1__historical-source__salt_4/worker/result/CONFIGURATION.json)<br>`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/master_corrected_matrix_01/matrix/P1__historical-source__salt_4/worker/result/CONFIGURATION.json` |

The complete case/input/source/command and process-receipt list is in the [canonical failure classification](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_master_current_matrix_01/actual_held_lanes_01/CLASSIFICATION.json).
Absolute filesystem path: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_master_current_matrix_01/actual_held_lanes_01/CLASSIFICATION.json`.

At the fixed December10 06:42:38 UTC snapshot, the four Localized-0.60/1.10 cases (both cooling lanes, Salt3) reached the original 1,800 s process cap and completed owned cleanup. They did not emit an accepted model result or independent balance result. This establishes a cost-limited attempt; it does not establish a failed physical equation or a conservation-gate rejection. P1 historical-source Salt4 ended with signal 11 after about 541 s, without a cap event. Its precise fault and call site remain unknown from the retained compact evidence.

The existing stop-on-failure policy leaves nine other cases unattempted in each of the four localized lanes and six test cases unattempted in the P1 historical lane: **42 unattempted cases**, rather than 34. Previously recorded P1 passes are preserved. These missing cases must remain absent in model-ranking tables; elapsed time to failure is not a performance ranking. No retry, solver change, tolerance change or increased cap is implied. The active native calibration, CFD processing and remaining master matrix continue separately.

#### P1 diagnostic follow-up: outer rejection and wrapper boundary

This follow-up re-executes the retained P1 Salt4 historical-source computational case, with the same model equations, source boundaries, cold initialization, corrected grid and solver controls. The actual model and inputs precede the outcome below:

[Full P1 case, assumptions and boundaries](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/master_failure_observation_01/P1__historical-source__salt_4/worker/result/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/master_failure_observation_01/P1__historical-source__salt_4/worker/result/CASE_RECORD.md`

[Actual input/configuration](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/master_failure_observation_01/P1__historical-source__salt_4/worker/result/CONFIGURATION.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/master_failure_observation_01/P1__historical-source__salt_4/worker/result/CONFIGURATION.json`

[Recorded scientific and diagnostic commands](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/master_failure_observation_01/P1__historical-source__salt_4/worker/DIAGNOSTIC_COMMAND.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/master_failure_observation_01/P1__historical-source__salt_4/worker/DIAGNOSTIC_COMMAND.json`

The diagnostic process exited1 after about617 s with verified owned cleanup and no time-cap or guard event. Its strict outer acceptance remains false and no independent balance result was committed. The earlier signal-11 failure was not reproduced; its cause remains unknown.

A separately captured, first-observed-after-terminal model completion reports numerical acceptance with no model error. That metadata is not a producer-time commitment or an independent balance check. Saved source shows a concrete orchestration conflict: the model installs a process-wide write audit restricted to its output directory, while the wrapper attempts its final technical metadata write in a sibling directory. That write can replace a successful inner exit with an outer failure. No actual exception traceback for this conflict was recovered, so the source explanation and the observed exit remain separately identified.

The diagnostic has not been adopted into the master matrix, calibration cache or scores. A correction has been prepared in a separate source folder, leaving the active diagnostic untouched. It places final metadata inside the permitted model output and preserves the original model exit if technical publication fails. One additional strict P1 qualification is selected for source preparation only, after independent review and completion of the current diagnostic group; it will need new explicit runtime authority. The prior failed runs and their counts remain preserved.

[Canonical process receipt](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_master_current_matrix_01/actual_held_lanes_01/failure_observer_source_01/execution_current_caller_01/runtime_role_F2_final/P1_actual_01/RECEIPT.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_master_current_matrix_01/actual_held_lanes_01/failure_observer_source_01/execution_current_caller_01/runtime_role_F2_final/P1_actual_01/RECEIPT.json`

[Post-terminal metadata and custody limits](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_master_current_matrix_01/actual_held_lanes_01/failure_observer_source_01/execution_current_caller_01/runtime_role_F2_final/P1_actual_01/POST_TERMINAL_MODEL_COMPLETION_NOTE.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_master_current_matrix_01/actual_held_lanes_01/failure_observer_source_01/execution_current_caller_01/runtime_role_F2_final/P1_actual_01/POST_TERMINAL_MODEL_COMPLETION_NOTE.json`

[Corroborated source boundary and prospective correction](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_master_current_matrix_01/actual_held_lanes_01/failure_observer_source_01/execution_current_caller_01/runtime_role_F2_final/P1_actual_01/WRAPPER_FINAL_WRITE_SOURCE_BOUNDARY.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_master_current_matrix_01/actual_held_lanes_01/failure_observer_source_01/execution_current_caller_01/runtime_role_F2_final/P1_actual_01/WRAPPER_FINAL_WRITE_SOURCE_BOUNDARY.json`

#### Original matrix terminal: remaining cases are explicit

The [source-bound220-case request inventory](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/releases/master_corrected_matrix_bound_01/PLAN.json) identifies all fixed model forms, input configurations and cooling lanes defined above. For the additional P3 failure, the [actual P3 known-duty Salt2 plus5% case and boundary record](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/master_corrected_matrix_01/matrix/P3__known-duty-response__salt2_hi5q/worker/result/CASE_RECORD.md) precedes interpretation; its compact case/configuration identities were first bound after the failed process, not retroactively claimed as producer-time commitments. The canonical ledger below retains the exact requests, commands and evidence limits.

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/releases/master_corrected_matrix_bound_01/PLAN.json`

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/master_corrected_matrix_01/matrix/P3__known-duty-response__salt2_hi5q/worker/result/CASE_RECORD.md`

The original matrix controller has terminated. Independent compact receiving records174 attempted cases:168 producer-accepted reduced-model results and six holds, leaving46 requested cases unrecorded. It preserves the accepted case/input/output-gate commitments without re-auditing their scientific output values. This is a terminal work ledger, not an all220 success claim, CFD accuracy assessment or performance ranking.

| Held lane | Original stopped case | Recorded failure category | Other requested cases not recorded |
|---|---|---|---:|
| Localized-0.60 / historical-source | Salt3 | Original1,800 s cost cap |9|
| Localized-0.60 / known-duty-response | Salt3 | Original1,800 s cost cap |9|
| Localized-1.10 / historical-source | Salt3 | Original1,800 s cost cap |9|
| Localized-1.10 / known-duty-response | Salt3 | Original1,800 s cost cap |9|
| P1 / historical-source | Salt4 | Signal11; cause unknown |6|
| P3 / known-duty-response | Salt2 plus5% | Signal11 after180.955 s; no cap event; cause unknown |4|

The final46 supersedes the earlier42-case snapshot: the later P3 stop added four unrecorded cases. The new P1 acceptance described below remains a separate, independently received case and has not overwritten the old failed matrix row. The longer localized follow-up has now passed the original model checks under its separately declared7,200 s allowance, as documented below. The six missing P1 tests, one controlled new P3 plus5% attempt and four missing P3 tests have started in a separate bounded workflow, with the original equations and1,800 s per-case limits. Fresh allocation, memory and exclusive-core checks passed at entry; case outcomes remain pending. All36 originally missing localized cases remain explicit.

The eleven-case follow-up has subsequently completed with all11 passing the original recorded checks and verified owned cleanup. The [full per-case assumptions, actual requests and independent terminal receipt](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_master_current_matrix_01/actual_held_lanes_01/matrix_terminal_12078_01/remaining_fixed11_source_01/worker_source_review_01/revision_02_final/execution_current_caller_01/terminal_actual_01/RECEIPT.json) precede numerical interpretation. These are six P1 and five P3 source-replay cases under their original1,800 s allowances. They have not been automatically substituted into old failed rows, fitted caches or scores, and their acceptance does not prove all nested iterations reached their update tolerances.

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_master_current_matrix_01/actual_held_lanes_01/matrix_terminal_12078_01/remaining_fixed11_source_01/worker_source_review_01/revision_02_final/execution_current_caller_01/terminal_actual_01/RECEIPT.json`

[Exact remaining fixed-case source selection and unchanged original input requests](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/coordination/MASTER_REMAINING_FIXED11_SOURCE_SELECTION_01.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/coordination/MASTER_REMAINING_FIXED11_SOURCE_SELECTION_01.json`

[Canonical original matrix terminal, six failure classifications and exact unrecorded case IDs](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_master_current_matrix_01/actual_held_lanes_01/matrix_terminal_12078_01/RECEIPT.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_master_current_matrix_01/actual_held_lanes_01/matrix_terminal_12078_01/RECEIPT.json`

#### Closed diagnostic group and two accepted follow-up cases

The two-case diagnostic group has terminated with verified cleanup of its owned workers. This does not establish that the entire node is idle. Its two calls are consumed, with no remaining call under that authority. Both strict outer outcomes remain rejected; neither result was adopted into the original matrix or scores.

The localized physical/numerical case is defined before interpreting its cost stop or planning a longer attempt:

[Actual Localized-0.60 Salt3 model, inputs and boundaries](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/master_failure_observation_01/Localized-0.60__historical-source__salt_3/worker/result/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/master_failure_observation_01/Localized-0.60__historical-source__salt_3/worker/result/CASE_RECORD.md`

It reached the original1,800 s wall-clock ceiling. Dedicated model-generated technical stacks, received afterward with an explicit first-observation custody limit, contain samples in wall/ambient and material-property evaluation. These are sampled call locations, not a CPU cost profile, proof of forward convergence or an infinite-loop diagnosis. The wrapper's separate empty stack file has a source explanation: the original progress helper schedules its own repeating timer, replacing the wrapper's earlier timer. Python documents that a later scheduling call replaces the previous settings. [Python3.11 timeout-traceback documentation](https://docs.python.org/3.11/library/faulthandler.html#dumping-the-tracebacks-after-a-timeout).

The two separately versioned follow-up cases retain the following model assumptions and execution budgets:

| Fixed case | Scientific/numerical problem | External wall-clock budget |
|---|---|---|
| P1, Salt4, historical-source | Same equations, source configuration, cold initialization, grid and original acceptance checks; corrected diagnostic final-metadata handling | Original1,800 s plus60 s cleanup |
| Localized-0.60, Salt3, historical-source | Same equations, configuration, initialization, grid and original acceptance checks; no polynomial optimization or parameter/tolerance change | One exploratory7,200 s ceiling plus60 s cleanup |

The second budget allows one longer observation of the unchanged model. It is not a predicted completion time or a physical simulation horizon; the problem remains steady. Success under7,200 s would not turn the original1,800 s attempt into a pass, justify a fair-cost speed ranking, or prove physical accuracy. The larger execution profile must be versioned explicitly rather than silently changing an old request or reusing its hash. Enclosing supervision, report/cleanup allowances and actual allocation headroom must cover the larger study. No automatic extension or repeated budget increase is selected.

Independent source review and a zero-worker resource check passed before the new invocation. Fresh entry checks then passed, and both owned child starts were recorded. The P1 and longer localized outcomes are independently received below. Launch and child identity alone do not establish model completion or balance acceptance. The two attempts use new case requests and output folders; neither replaces the earlier failed evidence or enters matrix scores automatically. Native calibration and the original master matrix continue independently. The stored-wall CFD rollout is separately held at723/964 samples. No scalar Horner or other implementation optimization is selected: the source already uses scalar Horner arithmetic, and a benefit from unrolling has not been demonstrated.

[Executed request for Localized-0.60 / historical-source / salt_3](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/releases/master_two_fixed_studies_03/requests/Localized-0.60__historical-source__salt_3.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/releases/master_two_fixed_studies_03/requests/Localized-0.60__historical-source__salt_3.json`

[Executed request for P1 / historical-source / salt_4](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/releases/master_two_fixed_studies_03/requests/P1__historical-source__salt_4.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/releases/master_two_fixed_studies_03/requests/P1__historical-source__salt_4.json`

[Actual follow-up child-start evidence](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/MASTER_TWO_FIXED03_WORKER_START_HANDOFF_01.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/MASTER_TWO_FIXED03_WORKER_START_HANDOFF_01.json`

Before interpreting the new P1 result, the [actual P1 Salt4 model, configuration and input record](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/master_two_fixed_studies_03/P1__historical-source__salt_4/worker/result/CASE_RECORD.md) defines this retained-source computational replay. It is paired with the new request above and the actual execution commitments below; it is not an independently reproduced historical run.

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/master_two_fixed_studies_03/P1__historical-source__salt_4/worker/result/CASE_RECORD.md`

The corrected-wrapper P1 case completed normally under the original1,800 s ceiling and passed the original source, global-heat, wall, energy-root and pressure-bracketing checks. Its owned process took621.234 s wall time; the complete receiving worker took626.184 s. Independent compact receiving verified the source and execution commitments and copied checker outcomes without rerunning the model or re-reducing its scientific outputs.

This qualifies one new reduced-model case. It does not establish CFD accuracy, explain the old signal11 failure or demonstrate a speed improvement. The earlier failed runs remain unchanged. The new result has not been adopted into the original matrix, fitted coefficients, cache or scores; the full comparison campaign remains incomplete.

[Independent receiving of the new P1 case](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_master_current_matrix_01/actual_held_lanes_01/failure_observer_source_01/execution_current_caller_01/runtime_role_F2_final/group_terminal_actual_01/two_fixed_studies_source_03/shell_closure_02_final/P1_actual_01/RECEIPT.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_master_current_matrix_01/actual_held_lanes_01/failure_observer_source_01/execution_current_caller_01/runtime_role_F2_final/group_terminal_actual_01/two_fixed_studies_source_03/shell_closure_02_final/P1_actual_01/RECEIPT.json`

[Canonical two-case terminal and cleanup receipt](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_master_current_matrix_01/actual_held_lanes_01/failure_observer_source_01/execution_current_caller_01/runtime_role_F2_final/group_terminal_actual_01/RECEIPT.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_master_current_matrix_01/actual_held_lanes_01/failure_observer_source_01/execution_current_caller_01/runtime_role_F2_final/group_terminal_actual_01/RECEIPT.json`

[Bounded dedicated technical-stack assessment and custody limits](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_master_current_matrix_01/actual_held_lanes_01/failure_observer_source_01/execution_current_caller_01/runtime_role_F2_final/group_terminal_actual_01/selected_technical_stacks_01/TECHNICAL_STACK_RECEIPT.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_master_current_matrix_01/actual_held_lanes_01/failure_observer_source_01/execution_current_caller_01/runtime_role_F2_final/group_terminal_actual_01/selected_technical_stacks_01/TECHNICAL_STACK_RECEIPT.json`

[Independent finite-study method review](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_master_current_matrix_01/actual_held_lanes_01/failure_observer_source_01/execution_current_caller_01/runtime_role_F2_final/group_terminal_actual_01/TWO_ADDITIONAL_FIXED_STUDIES_METHOD.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_master_current_matrix_01/actual_held_lanes_01/failure_observer_source_01/execution_current_caller_01/runtime_role_F2_final/group_terminal_actual_01/TWO_ADDITIONAL_FIXED_STUDIES_METHOD.json`

#### Longer localized follow-up: original checks passed

The [actual Localized-0.60 Salt3 case, configuration, assumptions and boundaries](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/master_two_fixed_studies_03/Localized-0.60__historical-source__salt_3/worker/result/CASE_RECORD.md) defines the computational replay. The executed request linked above records the unchanged source equations, initialization and grid with an explicit7,200 s wall-clock allowance plus60 s cleanup. This is a steady reduced model; the allowance is computational time, not simulated physical time.

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/master_two_fixed_studies_03/Localized-0.60__historical-source__salt_3/worker/result/CASE_RECORD.md`

The new case completed normally and passed the original source, global-heat, wall, energy-root and pressure-bracketing checks. The complete worker took5,297.248 s wall time. Independent compact receiving checked the case, request, process, cleanup and original acceptance records without replaying the model or reading its result arrays. Both follow-up calls are consumed and their owned workers are cleaned up.

This establishes completion of one retained-source localized calculation under the larger budget. It does not change the earlier1,800 s holds, establish CFD accuracy, certify physical validity, or enter a model ranking automatically. The remaining39 fixed localized cases and the separate localized coefficient-grid study are unfinished. Parallel preparation retains the original numerical outputs for an exact reproduction check; its process-tree memory requirement must be established before execution.

[Independent two-case terminal and localized acceptance receipt](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_master_current_matrix_01/actual_held_lanes_01/failure_observer_source_01/execution_current_caller_01/runtime_role_F2_final/group_terminal_actual_01/two_fixed_studies_source_03/shell_closure_02_final/group_terminal_actual_01/RECEIPT.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_master_current_matrix_01/actual_held_lanes_01/failure_observer_source_01/execution_current_caller_01/runtime_role_F2_final/group_terminal_actual_01/two_fixed_studies_source_03/shell_closure_02_final/group_terminal_actual_01/RECEIPT.json`

[Eleven-case workflow entry and exact executed authority](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/MASTER_FIXED11_RUN_ENTRY_HANDOFF_01.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/MASTER_FIXED11_RUN_ENTRY_HANDOFF_01.json`

#### Why the localized reference case took about88 minutes

The engineering question is whether the retained localized wall model can be solved reliably and at useful cost before comparing its predictions with CFD and native SAM. The [actual Localized-0.60 Salt3 case and all model/input assumptions](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/master_two_fixed_studies_03/Localized-0.60__historical-source__salt_3/worker/result/CASE_RECORD.md) precede the timing interpretation. This is the master's retained Python steady-loop model with localized radial-wall closures, not a native SAM solve or88 minutes of simulated physical time. Its new execution profile allowed7,200 s plus60 s cleanup, with original scientific inputs and checks unchanged.

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/master_two_fixed_studies_03/Localized-0.60__historical-source__salt_3/worker/result/CASE_RECORD.md`

The saved function timers show that one model invocation repeatedly searches for a consistent mass flow and periodic temperature. Each pressure-residual trial invokes a thermal periodicity solve; each thermal trial marches temperatures around the complete loop; each segment then evaluates its localized wall, insulation, convection and radiation closures.

```mermaid
flowchart TD
  A[One steady-loop solve] --> B[Mass-flow scan and bracketed pressure root]
  B --> C[Temperature-periodicity scan and bracketed root]
  C --> D[Complete-loop temperature march]
  D --> E[Segment outlet-temperature updates]
  E --> F[Radial-wall and insulation updates]
  F --> G[Material properties, convection and radiation]
```

| Instrumented function | Recorded calls | Inclusive elapsed time [s] |
|---|---:|---:|
| Complete case solve |1|5,269.567|
| Pressure residual |48|5,269.374|
| Temperature periodicity solve |48|5,269.225|
| Complete-loop temperature march |2,297|5,244.844|

These intervals are nested and must not be added. Complete-loop marching occupied approximately99.5% of the instrumented solve interval. The complete worker took5,297.248 s, including work outside that interval. Saved60 s stack samples frequently passed through localized wall and ambient convection/radiation calculations. Those samples identify frequently observed code locations; they do not measure exclusive function cost. The ordinary four-function observer, operating-system waits and concurrent node activity are included in the elapsed intervals. Observer overhead and uninstrumented production cost were not separately measured.

The counts establish repeated nested evaluations, not2,297 independent jobs or repeated divergence. The old progress file retained only its latest timing/count snapshot, so it contains no residual trajectory or actual inner-iteration counts.

**There is a genuine convergence-observation gap.** Source review shows that the following inner loops can exhaust their fixed iteration counts and use the last iterate without reporting exhaustion:

| Inner update | Maximum updates | Early stopping test in the source | Actual cap hits in the accepted run |
|---|---:|---|---|
| Segment outlet temperature |10|Temperature update below1e-9 K|Not recorded|
| Localized radial wall |20|Temperature update below1e-8 K|Not recorded|
| Insulation/surface-property update |4|Temperature update below1e-9 K|Not recorded|

The accepted result did pass its recorded final checks, including radial-node and global heat residual limits of0.01 W, temperature periodicity of1e-6 K, and root/bracket checks. Those checks do not demonstrate that every inner update reached its own tolerance. We therefore describe this case as passing the original checks, rather than claiming complete convergence of every nested iteration. Neither repeated divergence nor absence of inner cap exhaustion has been established.

The next localized execution is restricted to one already-planned serial reproduction control. Its bounded diagnostics must record root trials, exceptions and returned residuals, together with inner iteration/cap-hit/final-update summaries and the worst affected segment. No residual will be recomputed merely for logging, and the original numerical return values, exceptions, equations and acceptance checks must remain unchanged. The complete numerical fingerprint must match the retained reference. Even a matching fingerprint does not authorize the remaining39 cases: the diagnostic results require a separate decision before further dispatch. This control consumes one of the existing41 planned calls; it is not an additional assessment case.

[Saved timing/counter diagnosis and provenance](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/models/master_replay/localized_remaining39_parallel_source_05/accepted_reference_progress_diagnosis_01/DIAGNOSIS.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/models/master_replay/localized_remaining39_parallel_source_05/accepted_reference_progress_diagnosis_01/DIAGNOSIS.json`

[Independent source finding, original convergence scope and single-control decision](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_master_current_matrix_01/actual_held_lanes_01/matrix_terminal_12078_01/remaining_localized39_source_01/ORIGINAL_CONVERGENCE_SCOPE_AND_STAGE_A_METHOD.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_master_current_matrix_01/actual_held_lanes_01/matrix_terminal_12078_01/remaining_localized39_source_01/ORIGINAL_CONVERGENCE_SCOPE_AND_STAGE_A_METHOD.json`

#### Fourth CFD stored-wall window recovered

The [actual source cases, per-window assumptions, observation operator and recovery execution evidence](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_stored_wall_reader_01/bulk_reduction_01/declared_chunk16_05/revision_03_final/execution_rollout16_01/terminal_actual_01/coherent_argv_source_06/fourth241_integration_07/revision_02_worker_final/terminal_actual_01/RECEIPT.json) are listed before the admission record in the canonical receipt. This operation reads retained CFD observations; it does not evolve a new CFD solution. The selected four perturbation windows each require241 samples over their declared300 s interval. The original723 accepted observations remain unchanged.

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_stored_wall_reader_01/bulk_reduction_01/declared_chunk16_05/revision_03_final/execution_rollout16_01/terminal_actual_01/coherent_argv_source_06/fourth241_integration_07/revision_02_worker_final/terminal_actual_01/RECEIPT.json`

The separate recovery has independently qualified all241 missing observations across16 bounded chunks, with their source,64-rank execution, generated-code use and owned-cleanup evidence. Together with the original723, all964 observation lineages are available. The failed earlier prefix was not adopted. No stored scalar or support values were replayed during this compact receiving check.

The complete964-sample inventory and four-window descriptive statistics have subsequently completed and passed independent compact receiving. Python now generates the [four-window report and all1,120 tabulated patch/channel rows](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-10/python_window_statistics/REPORT.md) directly from the qualified statistics, with source identities and a reproducible command.

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-10/python_window_statistics/REPORT.md`

 These statistics describe literal stored heat/stress channels only. They do not establish native wall heat, physical force, pressure loss, stationarity, confidence intervals, a full-energy closure or global node idleness; they are not new calibration targets.

## Four-nominal fixed-seed local heat comparison

This comparison asks where an accepted reduced SAM solution and the retained CFD heat-transfer operator assign different local heat rates under the same declared nominal heating and cooler inputs. It uses the predeclared feasibility seed, $\beta=0.25$ and $\eta=1.7748101693393585$, for all four nominal cases. The unscored feasibility operation inherits an eta initializer already conditioned on nominalSalt3 CFD viscous development. These specified early coefficients differ from the completed finite primary selection above. The geometry, property laws, steady equations, imposed heating, prescribed cooler duties, ambient boundaries and numerical gates are defined in the model table and nominal boundary table above. The following actual case records and executed decks identify the inputs used for each result; CFD sampling remains an instantaneous retained checkpoint rather than a demonstrated steady interval.

### Actual cases and inputs

**salt_1** — complete model, assumptions, boundary conditions and executed evidence:

[SAM case, mesh, material laws, boundary/initial conditions, controls and runtime evidence](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/403fa29b0ab10e5aa2a2e451/actual/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/403fa29b0ab10e5aa2a2e451/actual/CASE_RECORD.md`

[CFD case, retained checkpoint, boundary conditions and observation definition](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt_1__7884/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt_1__7884/CASE_RECORD.md`

[Exact executed SAM input](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/403fa29b0ab10e5aa2a2e451/actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/403fa29b0ab10e5aa2a2e451/actual/input.i`

**salt_2** — complete model, assumptions, boundary conditions and executed evidence:

[SAM case, mesh, material laws, boundary/initial conditions, controls and runtime evidence](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/2d8de2f28d8ad0d3b80443c6/actual/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/2d8de2f28d8ad0d3b80443c6/actual/CASE_RECORD.md`

[CFD case, retained checkpoint, boundary conditions and observation definition](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_salt2_exception_01/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_salt2_exception_01/CASE_RECORD.md`

[Exact executed SAM input](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/2d8de2f28d8ad0d3b80443c6/actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/2d8de2f28d8ad0d3b80443c6/actual/input.i`

**salt_3** — complete model, assumptions, boundary conditions and executed evidence:

[SAM case, mesh, material laws, boundary/initial conditions, controls and runtime evidence](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/46ac496e0b08fe64997122c3/actual/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/46ac496e0b08fe64997122c3/actual/CASE_RECORD.md`

[CFD case, retained checkpoint, boundary conditions and observation definition](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt_3__7618/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt_3__7618/CASE_RECORD.md`

[Exact executed SAM input](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/46ac496e0b08fe64997122c3/actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/46ac496e0b08fe64997122c3/actual/input.i`

**salt_4** — complete model, assumptions, boundary conditions and executed evidence:

[SAM case, mesh, material laws, boundary/initial conditions, controls and runtime evidence](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/82cf2772d0bc1cd3e0e5fb9c/actual/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/82cf2772d0bc1cd3e0e5fb9c/actual/CASE_RECORD.md`

[CFD case, retained checkpoint, boundary conditions and observation definition](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt_4__10000/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/cfd_primary_extensions_results_03/salt_4__10000/CASE_RECORD.md`

[Exact executed SAM input](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/82cf2772d0bc1cd3e0e5fb9c/actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/82cf2772d0bc1cd3e0e5fb9c/actual/input.i`

### Heat-rate definitions and source correspondence

Each case contains 16 inner-wall groups covering 36 CFD wall patches and 28 SAM wall sections, plus four separate direct-cap groups covering seven stub patches. The inner groups compare the integrated fluid-to-wall rate: the SAM wall-to-fluid output changes sign to give the stated fluid-to-wall convention, and the CFD rate is summed over each declared patch union. The direct-cap groups compare the SAM reduced fluid-to-ambient sink with the separately declared CFD stub-patch union. They are a distinct heat path and are not added to the inner-wall comparison or interpreted as the same three-dimensional boundary law.

Let $Q_{\mathrm{SAM}}$ and $Q_{\mathrm{CFD}}$ be the signed rates in watts for the declared group. The displayed difference is

$$\Delta Q=Q_{\mathrm{SAM}}-Q_{\mathrm{CFD}}\quad[\mathrm{W}].$$

Positive inner-wall rates mean heat leaves the fluid for the wall; a negative rate means the reverse. Positive direct-cap rates mean heat leaves the fluid through the separate ambient sink. A positive difference means SAM assigns a more positive rate under that convention; it does not necessarily mean a larger absolute heat-transfer magnitude. Rates are literal group sums, with no area weighting, area rescaling or division of a CFD group among individual SAM sections. No acceptance threshold or score is assigned to these differences.

The CFD quantity is the native thermophysical-transport `heat.q()` reevaluation on the retained fluid state. It is distinct from the serialized `wallHeatFlux` history/stored-wall extraction lane, from an as-run `RCqFluid` result, and from exterior wall-to-ambient $q_{\mathrm{Out}}$. Neither exterior heat loss nor a pressure-loss comparison is inferred from these local rates.

### Descriptive differences and complete copied table

[All 80 signed group rows, with case/input references (CSV)](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/08/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/FIXED_SEED_LOCAL_HEAT_COMPARISON.csv)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/08/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/FIXED_SEED_LOCAL_HEAT_COMPARISON.csv`

The preview below shows the largest absolute difference **within each case and each of its two separate heat paths**. It preserves the signed rates and difference. It is a compact description of these rows, not a ranking of models, cases or calibration accuracy. The CSV retains the other groups and full numerical precision.

| Nominal case | Heat path and group | $Q_{\mathrm{SAM}}$ [W] | $Q_{\mathrm{CFD}}$ [W] | $\Delta Q$ [W] |
|---|---|---:|---:|---:|
| salt_1 | Inner wall: `pipe_02_quartz` | 0.250609 | -0.887341 | +1.137950 |
| salt_1 | Direct cap: `pipe_15` | 2.489364 | 8.413358 | -5.923994 |
| salt_2 | Inner wall: `pipe_02_quartz` | 9.438631 | 5.679836 | +3.758795 |
| salt_2 | Direct cap: `pipe_15` | 2.996923 | 9.603274 | -6.606351 |
| salt_3 | Inner wall: `pipe_02_quartz` | 14.677799 | 10.545040 | +4.132759 |
| salt_3 | Direct cap: `pipe_15` | 3.320791 | 10.649487 | -7.328696 |
| salt_4 | Inner wall: `pipe_02_quartz` | 21.323906 | 16.768686 | +4.555220 |
| salt_4 | Direct cap: `pipe_15` | 3.700599 | 11.951020 | -8.250421 |

For **salt_1**, the quartz test-section group has opposite signs: SAM assigns fluid-to-wall heat while CFD assigns wall-to-fluid heat at the retained checkpoint. Its signed difference is +1.137950 W. The separate upper-right direct-cap group (`pipe_15`) is 5.923994 W lower in SAM. For **salt_2**, the largest inner-group difference is +3.758795 W at the same quartz group; the direct-cap difference at `pipe_15` is −6.606351 W. For **salt_3**, those signed differences are +4.132759 W and −7.328696 W. For **salt_4**, they are +4.555220 W and −8.250421 W. In the latter three quartz groups, both rates are fluid-to-wall. These observations locate differences worth examining; they do not identify an HTC, material, geometry or flow mechanism as their cause.

### What this result establishes and leaves open

All four SAM seed cases passed their original six reduced-model gates before this descriptive comparison. The numerical check supports use of these particular reduced solutions; it does not establish physical accuracy. The cooler duty is a known imposed input, so agreement of a total balance cannot be presented as independent cooler-duty prediction. This section supplies local group differences at one common early seed, not a final four-case fit, six-case retrospective test, independent reference qualification or a new calibration objective.

The CFD checkpoints are instantaneous and the SAM solutions are reduced steady states. No temporal mean, storage correction or evidence of CFD stationarity is introduced. The mapping is a declared reduction rather than identical three-dimensional sampling, an identified film coefficient or proof of full enthalpy/internal-energy equivalence. Legacy pre-receiving native snapshots are absent for these seed cases: retained command, final completion and endpoint evidence are preserved, while later first-observation custody is labelled separately from a producer-time commitment. No missing producer-time record has been replaced by a reconstructed snapshot. Physical validation and native wall-law fidelity remain unqualified.

[Accepted compact comparison, complete copied values and source/custody roles](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/fixed_seed_nominal_heat_compact_01/COMPARISON.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/fixed_seed_nominal_heat_compact_01/COMPARISON.json`

[Producer case-first explanation](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/fixed_seed_nominal_heat_compact_01/README.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/fixed_seed_nominal_heat_compact_01/README.md`

[Independent compact actual receipt and scope limits](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_nominal_wall_path_mapping_01/fixed_seed_heat_io_source_01/actual_01/RECEIPT.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_nominal_wall_path_mapping_01/fixed_seed_heat_io_source_01/actual_01/RECEIPT.json`


### Prepared final ten-case heat comparison

[Ten-case source mappings and physical-support limits](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/models/cfd_postprocess_source/nominal_wall_path_mapping_01/ten_case_heat_mapping_02/README.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/models/cfd_postprocess_source/nominal_wall_path_mapping_01/ten_case_heat_mapping_02/README.md`

[Final comparison source, custody checks and prerequisites](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/models/cfd_postprocess_source/nominal_wall_path_mapping_01/final_ten_case_heat_source_03/revision_02/README.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/models/cfd_postprocess_source/nominal_wall_path_mapping_01/final_ten_case_heat_source_03/revision_02/README.md`

[Independent source review](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_nominal_wall_path_mapping_01/final_ten_case_heat_source_03/revision_02_final/REVIEW_DISPOSITION.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_nominal_wall_path_mapping_01/final_ten_case_heat_source_03/revision_02_final/REVIEW_DISPOSITION.json`

The prepared tool extends the signed16-inner-group and four-cap comparison to all ten cases. Each retrospective case has its own source-checked material, geometry, patch and section mapping; case-specific heating duties remain separate. This is not a final numerical comparison. It preserves the accepted early-seed80 rows and the unresolved outer-wall/mixed-path limits rather than splitting grouped heat rates into unsupported individual section powers.

Before CFD response metadata or heat payloads can be used, the tool requires the final fit/freeze, six accepted predictions at that freeze, all ten original SAM gates, exact case custody and reconstruction of each executed input from its base, coefficient include and mask. Each CFD comparison also needs its individual accepted native operator, source, setup, mesh and retained-time records. Serialized wallHeatFlux, RC or exterior heat cannot substitute for native heat.q results. The comparison remains descriptive steady-SAM versus retained-CFD observations; averaging, stationarity and physical wall fidelity remain separate questions.

### Prepared ten-case wall-temperature comparison

A separate temperature mapping now defines16 inner and14 outermost wall-node comparisons per case, with two mixed-stack exterior groups held per case. All ten cases derive from their own fixed geometry/material sources; the original four nominal definitions reproduce the previously reviewed mappings. This is a temperature-specific extension. The existing ten-case heat-rate mapping does not grant temperature correspondence by itself.

The saved SAM observations contain axial coordinates and inner/outer wall-temperature profiles. Comparison uses piecewise-linear axial interval means and the declared source-area weights. The saved CFD literal node observations contain the inner RC-network node Tp and the outermost network node Ts, separate from fluid-interface temperature. Correspondence requires the exact radius, full material stack, patch ownership, area, support and time definition; a matching field name is insufficient. Ts is not automatically steel-skin temperature, and no intermediate-layer state is inferred. A steady SAM profile and instantaneous CFD node mean also do not establish temporal equivalence or wall-model fidelity.

The mapping has independent source approval for160 inner and140 outer definitions, retaining20 exterior holds. The final comparison helper also has independent source/method approval; the bounded IO stage and actual input/observation checks remain pending. No wall-temperature error, score, calibration-family extension or all-layer validation is claimed here.

[Independent temperature-mapping review](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_nominal_wall_path_mapping_01/ten_case_temperature_mapping_03/REVIEW_DISPOSITION.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_nominal_wall_path_mapping_01/ten_case_temperature_mapping_03/REVIEW_DISPOSITION.json`

[Independent final temperature-comparison source review](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_nominal_wall_path_mapping_01/final_ten_case_temperature_source_04/REVIEW_DISPOSITION.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_nominal_wall_path_mapping_01/final_ten_case_temperature_source_04/REVIEW_DISPOSITION.json`

## Positive-flow pressure and zero-imposed-heating implementation check

This synthetic control asks whether one installed fluid component produces the declared laminar pressure demand and near-isothermal behavior at prescribed finite flow. Its complete case definitions and executed evidence come first; the original prepared header and rejected event assumption remain historical.

[Original complete model, assumptions, boundaries, property tables and tolerances](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/positive_flow_control_01/actual/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/positive_flow_control_01/actual/CASE_RECORD.md`

[Executed-case and steady-event-policy addendum](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/positive_control_saved_event02_01/CASE_EVENT_POLICY_ADDENDUM.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/positive_control_saved_event02_01/CASE_EVENT_POLICY_ADDENDUM.md`

[Exact executed input](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/positive_flow_control_01/actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/positive_flow_control_01/actual/input.i`

[Actual native command and source commitments](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/positive_flow_control_01/actual/EXACT_NATIVE_COMMAND.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/positive_flow_control_01/actual/EXACT_NATIVE_COMMAND.json`

[Actual runtime/build and source configuration](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/positive_flow_control_01/context/CONFIG.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/positive_flow_control_01/context/CONFIG.json`

[Accepted native process and owned cleanup](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/positive_flow_control_01/actual/native/completion.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/positive_flow_control_01/actual/native/completion.json`

[Event-qualified receiving contract with unchanged scientific values](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/models/native_planC_limiting_source_01/positive_flow_control_01/saved_event_contract_02/CONTROL_CONTRACT_EVENT02.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/models/native_planC_limiting_source_01/positive_flow_control_01/saved_event_contract_02/CONTROL_CONTRACT_EVENT02.json`

[Independent compact receiving and scope disposition](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_native_planC_limiting_source_01/positive_flow_control_01/saved_event_contract_02/actual_01/RECEIPT.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_native_planC_limiting_source_01/positive_flow_control_01/saved_event_contract_02/actual_01/RECEIPT.json`

| Item | Fixed synthetic case and interpretation |
|---|---|
| Model and unknowns | One horizontal `PBOneDFluidComponent`, solving pressure, axial velocity and temperature; no PBPipe wall, plate, heater, cooler or radiation path |
| Geometry and mesh | Length 1.016 m, diameter 0.022098 m, 20 linear axial elements and 21 nodes, one block; zero gravity |
| Properties | Original tabulated EOS and property laws, 500 K within the unchanged 420–695 K fluid domain; 500 K is interpolated between existing knots, not a new knot |
| Boundaries and initialization | Prescribed inlet velocity 0.012153325261479459 m/s from source Re = 100; `T_bc = 500 K` on the original inlet/outlet junctions with their recorded thermal/backflow semantics; outlet pressure 100000 Pa; initial pressure 100000 Pa, temperature 500 K and velocity equal to inlet |
| Closure and forcing | Darcy `User64/Re` with multiplier 1, no junction/end losses, zero imposed fluid heat, fluid conduction disabled; every parameter fixed, no CFD target or fitted coefficient |
| Numerics and observation | Original Steady/PJFNK, full SMP/LU and tolerances in the case table; one accepted native solve, with separately received saved fields; density evaluated from the source EOS at observed T rather than an independently received native density field |
| Output coordinates | Actual ordered Exodus INITIAL 0 and FINAL 2, and CSV final 2; steady output labels, not a transient lasting 2 seconds or an averaging window |

For diameter $D$ [m], length $L$ [m], dynamic viscosity $\mu$ [Pa·s], density $\rho$ [kg/m³] and prescribed speed $u_0$ [m/s], the source declares Reynolds number $Re=\rho u_0D/\mu=100$ and Darcy factor $f_D=64/Re$. The analytic pressure demand is

$$\Delta p_{\mathrm{analytic}}=f_D\frac{L}{D}\frac{\rho u_0^2}{2}=\frac{32\mu L u_0}{D^2}.$$

The separate sensible-port residual uses heat capacity $c_p$ [J/(kg·K)], the two observed port mass flows $\dot m$ [kg/s], temperatures $T$ [K], and the fixed 298.15 K datum:

$$R_Q=c_p\left[\dot m_{out}(T_{out}-298.15)-\dot m_{in}(T_{in}-298.15)\right].$$

The following values are copied directly from the canonical compact receipt; this report performs no field reduction or new calculation.

| Accepted observation | Value |
|---|---:|
| Solved pressure drop [Pa] |4.169647595525021|
| Source analytic pressure drop [Pa] |4.169647602553897|
| Reduced sensible-port residual [W] |-1.3004857890575039e-08|

All ten original fixed assessment checks passed, including pressure/profile, near-isothermal, mass/velocity, Reynolds-number and sensible-port checks. Their tolerances were unchanged: pressure 0.005 Pa, near-isothermal 1e−5 K, relative mass/velocity 1e−6 and sensible-port residual 0.006 W. The original receiver had rejected its hardcoded 0/1 event assumption before reaching physical assessment. EVENT02 admits only the demonstrated 0/2 labels for these exact saved artifacts and now verifies CSV final 2; the old failure remains preserved. No second native solve was performed.

This qualifies only the fixed fluid-only `User64/Re` pressure/zero-imposed-heat control at Re = 100, 500 K and this discretization. It does not qualify cylindrical PBPipe walls, zero flow, installed heat-transfer closures, CFD matching, full native enthalpy/pressure-work equivalence or the calibration/test campaign. Prescribed flow is not a circulation prediction, and a near-isothermal zero-source result does not close the separate zero-flow problem.

## Input package and preparation contract

`inputs/sam_base.i` is the shared native model. Training/testing masks include it and a shared coefficient include, then override only declared case quantities. `resolved/input.i` is the finite numeric input for exact execution/receiving. `prepare_case.py --case-id ID --beta B --eta E --output ABS` writes a unique full case bundle; existing outputs are never overwritten. It reads source/configuration data, not training/test response targets.

All ten source configurations passed exact common source cell, source patch membership, layer k, radius, area and role checks. Case-specific heater/test/cooler allocation and hA are recomputed from named fragments. The property contract is an **explicit common declared-setup assumption** supported by the reference register, not recovered hashes of every case’s missing runtime physicalProperties. That limit belongs beside the scores and must not be dropped because the preparation boolean is true.

Static checks verify annular power integrals, cap coefficients, convection UA, radiation area normalization, pressure/friction scalar settings and emitted include expansion. A native HIT parser check remains mandatory. No native run was made by the model/source agent.

The final-package exporter has a separately reviewed compatibility update for the current calibration workflow. It preserves the original fit, freeze, six-test and ten-case checks and reconstructs the shared base/coefficient includes against each exact executed input. Its change is limited to explicitly retained recovery records and authorized prior accepted cases; it does not alter the model or export a package before those prerequisites pass.

[Exporter source and prerequisites](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/models/frozen_input_export_03/README.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/models/frozen_input_export_03/README.md`

[Independent source review](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_frozen_input_export_02/resource06_compatibility_03/REVIEW_DISPOSITION.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_frozen_input_export_02/resource06_compatibility_03/REVIEW_DISPOSITION.json`

## Exact source locations

[04_reduced_model_methodology.tex](/scratch/09748/andresfierro231/projects_scratch/Papers/UTexas_Research/Master_support/csem-Masters_thesis/chapters/04_reduced_model_methodology.tex)

`/scratch/09748/andresfierro231/projects_scratch/Papers/UTexas_Research/Master_support/csem-Masters_thesis/chapters/04_reduced_model_methodology.tex`

[05_model_assessment_and_interpretation.tex](/scratch/09748/andresfierro231/projects_scratch/Papers/UTexas_Research/Master_support/csem-Masters_thesis/chapters/05_model_assessment_and_interpretation.tex)

`/scratch/09748/andresfierro231/projects_scratch/Papers/UTexas_Research/Master_support/csem-Masters_thesis/chapters/05_model_assessment_and_interpretation.tex`

[FROZEN_HOLDOUT_CONTRACT.json](/scratch/09748/andresfierro231/projects_scratch/Papers/UTexas_Research/Master_support/csem-Masters_thesis/evidence/predictive_model_score_release_2026_07_28/FROZEN_HOLDOUT_CONTRACT.json)

`/scratch/09748/andresfierro231/projects_scratch/Papers/UTexas_Research/Master_support/csem-Masters_thesis/evidence/predictive_model_score_release_2026_07_28/FROZEN_HOLDOUT_CONTRACT.json`

[build_localized_two_coordinate_predictive_model.py](/scratch/09748/andresfierro231/projects_scratch/Masters_Thesis/ethan_runs/tools/analyze/build_localized_two_coordinate_predictive_model.py)

`/scratch/09748/andresfierro231/projects_scratch/Masters_Thesis/ethan_runs/tools/analyze/build_localized_two_coordinate_predictive_model.py`

[friction_closures.py](/scratch/09748/andresfierro231/projects_scratch/Masters_Thesis/cfd-modeling-tools/tamu_first_order_model/Fluid/tamu_loop_model_v2/friction_closures.py)

`/scratch/09748/andresfierro231/projects_scratch/Masters_Thesis/cfd-modeling-tools/tamu_first_order_model/Fluid/tamu_loop_model_v2/friction_closures.py`

[solver.py](/scratch/09748/andresfierro231/projects_scratch/Masters_Thesis/cfd-modeling-tools/tamu_first_order_model/Fluid/tamu_loop_model_v2/solver.py)

`/scratch/09748/andresfierro231/projects_scratch/Masters_Thesis/cfd-modeling-tools/tamu_first_order_model/Fluid/tamu_loop_model_v2/solver.py`

[CASE_REGISTRY.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/CASE_REGISTRY.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/CASE_REGISTRY.json`

[MASTER_MODEL_MATRIX.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/models/MASTER_MODEL_MATRIX.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/models/MASTER_MODEL_MATRIX.json`


## Reproducibility and current state

[Live progress and coverage](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/STATUS.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/STATUS.md`

[Ten-case archive locations and recovery policy](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/archive_recovery/README.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/archive_recovery/README.md`

[Complete postprocessing coverage and remaining lanes](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/postprocess_coverage/README.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/postprocess_coverage/README.md`

[Crash/session recovery handoff](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/HANDOFF.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/HANDOFF.md`

[Base input, model includes and ten masks](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/inputs)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/inputs`

[Actual twenty-mask/resolved parser-check receipt](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/ten_inputchecks_01/completion.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/ten_inputchecks_01/completion.json`

[All prepared case records and resolved inputs](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/models/CASE_PREPARATION.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/models/CASE_PREPARATION.json`

[Exact CFD case/source registry](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/CASE_REGISTRY.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/CASE_REGISTRY.json`

[Operator-corrected reference identities; original freeze preserved](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/REFERENCE_FREEZE_REV02.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/REFERENCE_FREEZE_REV02.json`

[Master model historical runtime and source routes](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/historical/RUNTIME_ROUTES.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/reference/historical/RUNTIME_ROUTES.md`

[Conditional master matrix, numerical gates and localized selection limits](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/models/master_replay/conditional_matrix_01/README.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/models/master_replay/conditional_matrix_01/README.md`

[Actual case-first master pilot export failure and bounded diagnostic recommendation](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/models/master_replay/2026-12-09_pilot_export_assessment_01/ASSESSMENT.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/models/master_replay/2026-12-09_pilot_export_assessment_01/ASSESSMENT.md`

[Localized fixed grid, common-nine selection and target-free prediction workflow](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/LOCALIZED_WORKFLOW.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/LOCALIZED_WORKFLOW.md`

[Durable pilot submission and expected receipts](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/JOB_SUBMISSION.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/JOB_SUBMISSION.json`

[Versioned finite feasible-initialization driver; original driver preserved](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/coordination/train_and_test_feasible_02.py)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/coordination/train_and_test_feasible_02.py`

[Independent source-policy review and constructed checks; no physical acceptance](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_native_feasibility_02/REVIEW_DISPOSITION.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-09_native_feasibility_02/REVIEW_DISPOSITION.json`

[Approved study rules](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/coordination/IMPLEMENTATION_PLAN.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/coordination/IMPLEMENTATION_PLAN.md`



## Python-guided parallel native study — December10

The question is whether the same cylindrical PBPipe model can be evaluated reliably for independent nominal cases in parallel and then used by the automated parameter search. This first candidate is an uncalibrated computational model at the policy-selected coefficients beta=0 and eta=1. The source policy selected it without observations using its deterministic space-filling rule; it is not yet an informed improvement from the surrogate. The actual point was checked against the existing evaluation directories before launch.

### Actual model, boundaries and inputs

| Item | Definition for this executed batch |
|---|---|
| Unknowns and equations | Native SAM pressure, axial velocity, fluid temperature and layered cylindrical wall temperatures; one-dimensional mass, momentum and sensible-energy transport, radial conduction and exterior convection/radiation. |
| Geometry | Closed main path with 32 sections and 28 cylindrical walls; ordinary bore 22.098 mm, radial steel 1.651 mm and radial insulation 35.56 mm. Quartz and fitting/heater exceptions remain in each case's adjacent geometry and translation records. No artificial reservoir, outlet or pump. |
| Material laws | Density 2293.6−0.7497 T kg/m³, heat capacity 1423.47 J/(kg K), source viscosity/conductivity tables and geometry-equivalent solid conductivity factors. Original 420–695 K fluid admission interval retained. Source applicability limits remain unchanged. |
| Closures and parameters | Original native film exchange; laminar Darcy friction eta·64/Re. Global branch-transport factor beta=0 and friction multiplier eta=1 at this candidate, within the declared [0,1] and [1,4] ranges. No manual tuning or property changes. |
| Boundary ownership | Main/test heater powers and signed cooler powers below are prescribed source inputs. Exterior convection and radiation use the original case ambient and surface definitions. Total ambient rejection remains constrained by supplied heating and cooler duty. No imposed target flow or fluid temperature. |
| Initial state | Case temperatures below; initial velocity 0.02 m/s and pressure datum 101000 Pa. Closed-loop circulation is solved. |
| Discretization | 112 axial linear finite elements, eight radial insulation elements and two elements in other layers; original TRAP/FIRST settings. No mesh-independence claim. |
| Steady and wall time | A canonical steady solve; no physical timestep or transient horizon. Event 1 is not one second of simulated time. The times below are elapsed computation time. |
| Solver | Finite-difference Jacobian, full SMP, preonly LU/SuperLU_DIST; nonlinear relative/absolute tolerances 1e−8 and limit 30; linear tolerance 1e−6 and limit 200. Native wall-time cap 600 s per case, with owned cleanup. |
| Original gates | Relative mass spread ≤1e−6, reduced whole-system and section-solid heat residual magnitudes ≤0.01 W, finite positive properties/pressure, original temperature interval and Re<2300 checks. Original process, endpoint and receiving proofs are separate. |
| Observations and comparison | Original source-coordinate native point/end observations, compared descriptively with qualified CFD flow and transport-weighted fluid-temperature references. No surface/profile equivalence, wall-temperature, local-heat or pressure-loss accuracy is established by the fitted objective. |
| Omissions and uncertainty | No axial conduction or resolved separate branch dynamics; native enthalpy/pressure-work equivalence remains unqualified. Equivalent solid properties, known cooler duty and prior exposure to all cases prevent interpreting this as independent physical validation or blind prediction. |

| Case | Main heater (W) | Test heater (W) | Prescribed cooler source (W) | Ambient (K) | Initial fluid temperature (K) |
|---|---:|---:|---:|---:|---:|
| salt_1 | 232.3 | 37.0 | -135.603178 | 299.11 | 440 |
| salt_2 | 265.7 | 37.0 | -136.350740 | 299.19 | 447 |
| salt_3 | 297.5 | 37.0 | -150.769639 | 299.79 | 459 |
| salt_4 | 337.6 | 37.0 | -169.226815 | 299.97 | 475 |

Each following case record was emitted at preparation and still contains the historical words “not yet executed.” The executed input, native command and accepted completion linked beside it are the authoritative as-run status; the archived preparation text has not been rewritten. The adjacent translation, dimensions, source configuration and numerical checks retain the complete source allocation and closure inputs.

**salt_1**

[Full model and assumptions](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_parallel_pilot_01/native_session/source_92846f65411d0bf2/evaluations/edb2254980bb69cefb266250/actual/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_parallel_pilot_01/native_session/source_92846f65411d0bf2/evaluations/edb2254980bb69cefb266250/actual/CASE_RECORD.md`

[Exact executed input](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_parallel_pilot_01/native_session/source_92846f65411d0bf2/evaluations/edb2254980bb69cefb266250/actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_parallel_pilot_01/native_session/source_92846f65411d0bf2/evaluations/edb2254980bb69cefb266250/actual/input.i`

Input SHA256 `238135991c84f02d667b55a6de10bf905e70a6451fbbb8e9ebb319c889de228a`.

[Resolved native invocation](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_parallel_pilot_01/native_session/source_92846f65411d0bf2/evaluations/edb2254980bb69cefb266250/actual/EXACT_NATIVE_COMMAND.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_parallel_pilot_01/native_session/source_92846f65411d0bf2/evaluations/edb2254980bb69cefb266250/actual/EXACT_NATIVE_COMMAND.json`

[Native execution and receiving evidence](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_parallel_pilot_01/native_session/source_92846f65411d0bf2/evaluations/edb2254980bb69cefb266250/actual/completion.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_parallel_pilot_01/native_session/source_92846f65411d0bf2/evaluations/edb2254980bb69cefb266250/actual/completion.json`

**salt_2**

[Full model and assumptions](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_parallel_pilot_01/native_session/source_92846f65411d0bf2/evaluations/cc0f4d65db63a5f662b24c19/actual/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_parallel_pilot_01/native_session/source_92846f65411d0bf2/evaluations/cc0f4d65db63a5f662b24c19/actual/CASE_RECORD.md`

[Exact executed input](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_parallel_pilot_01/native_session/source_92846f65411d0bf2/evaluations/cc0f4d65db63a5f662b24c19/actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_parallel_pilot_01/native_session/source_92846f65411d0bf2/evaluations/cc0f4d65db63a5f662b24c19/actual/input.i`

Input SHA256 `3ccca8b11dcb48e84d2b6af0c979df4983e7be49e00dba5e164df8cd893b7227`.

[Resolved native invocation](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_parallel_pilot_01/native_session/source_92846f65411d0bf2/evaluations/cc0f4d65db63a5f662b24c19/actual/EXACT_NATIVE_COMMAND.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_parallel_pilot_01/native_session/source_92846f65411d0bf2/evaluations/cc0f4d65db63a5f662b24c19/actual/EXACT_NATIVE_COMMAND.json`

[Native execution and receiving evidence](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_parallel_pilot_01/native_session/source_92846f65411d0bf2/evaluations/cc0f4d65db63a5f662b24c19/actual/completion.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_parallel_pilot_01/native_session/source_92846f65411d0bf2/evaluations/cc0f4d65db63a5f662b24c19/actual/completion.json`

**salt_3**

[Full model and assumptions](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_parallel_pilot_01/native_session/source_92846f65411d0bf2/evaluations/2c5f06f235cb3ecb72ce9d55/actual/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_parallel_pilot_01/native_session/source_92846f65411d0bf2/evaluations/2c5f06f235cb3ecb72ce9d55/actual/CASE_RECORD.md`

[Exact executed input](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_parallel_pilot_01/native_session/source_92846f65411d0bf2/evaluations/2c5f06f235cb3ecb72ce9d55/actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_parallel_pilot_01/native_session/source_92846f65411d0bf2/evaluations/2c5f06f235cb3ecb72ce9d55/actual/input.i`

Input SHA256 `cfb30d2c65f9f9c8cacf7466137a9e6107468b28df708fd87ccf60a8566f8b8a`.

[Resolved native invocation](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_parallel_pilot_01/native_session/source_92846f65411d0bf2/evaluations/2c5f06f235cb3ecb72ce9d55/actual/EXACT_NATIVE_COMMAND.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_parallel_pilot_01/native_session/source_92846f65411d0bf2/evaluations/2c5f06f235cb3ecb72ce9d55/actual/EXACT_NATIVE_COMMAND.json`

[Native execution and receiving evidence](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_parallel_pilot_01/native_session/source_92846f65411d0bf2/evaluations/2c5f06f235cb3ecb72ce9d55/actual/completion.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_parallel_pilot_01/native_session/source_92846f65411d0bf2/evaluations/2c5f06f235cb3ecb72ce9d55/actual/completion.json`

**salt_4**

[Full model and assumptions](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_parallel_pilot_01/native_session/source_92846f65411d0bf2/evaluations/9c72308606ced9430856045e/actual/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_parallel_pilot_01/native_session/source_92846f65411d0bf2/evaluations/9c72308606ced9430856045e/actual/CASE_RECORD.md`

[Exact executed input](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_parallel_pilot_01/native_session/source_92846f65411d0bf2/evaluations/9c72308606ced9430856045e/actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_parallel_pilot_01/native_session/source_92846f65411d0bf2/evaluations/9c72308606ced9430856045e/actual/input.i`

Input SHA256 `2a0dfae30774f34880364d649fc3134557944e9ee476eb6c730db2d459d6de52`.

[Resolved native invocation](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_parallel_pilot_01/native_session/source_92846f65411d0bf2/evaluations/9c72308606ced9430856045e/actual/EXACT_NATIVE_COMMAND.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_parallel_pilot_01/native_session/source_92846f65411d0bf2/evaluations/9c72308606ced9430856045e/actual/EXACT_NATIVE_COMMAND.json`

[Native execution and receiving evidence](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_parallel_pilot_01/native_session/source_92846f65411d0bf2/evaluations/9c72308606ced9430856045e/actual/completion.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_parallel_pilot_01/native_session/source_92846f65411d0bf2/evaluations/9c72308606ced9430856045e/actual/completion.json`

### Received result and computational cost

All four cases passed the unchanged native endpoint, cleanup and six scientific gates. They ran in two waves with two native slots; the complete pilot took 670.549 s. This is a successful execution result, not a measured speedup against a serial run.

[Independent compact actual receipt](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-10_autonomous_native_study_07/parallel_native_pilot_01/actual_01/RECEIPT.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-10_autonomous_native_study_07/parallel_native_pilot_01/actual_01/RECEIPT.json`

[Producer timing addendum](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_parallel_pilot_01/NATIVE_TIMING_ADDENDUM.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_parallel_pilot_01/NATIVE_TIMING_ADDENDUM.json`

The saved native-log reason summary records one final nonlinear convergence reason per case, `CONVERGED_FNORM_ABS`, with five nonlinear iterations and five summed reported linear iterations for every case. No divergence reason was recorded. These text diagnostics do not certify every inner thermal iteration or identify where wall time was spent. A separate bounded check of the Salt1 saved log found no recognized explicit phase-timing headers. Its supervised native-phase duration cannot be attributed to Jacobian assembly or linear solving from this record. [Timing-availability check and reproducible command](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_parallel_pilot_01/convergence_summary_01/PERFORMANCE_README.md). Path: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_parallel_pilot_01/convergence_summary_01/PERFORMANCE_README.md`. Their hashes are first-observed saved-log hashes, not producer-time commitments.

[Bounded saved-log summary and case links](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_parallel_pilot_01/convergence_summary_01/SUMMARY.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_parallel_pilot_01/convergence_summary_01/SUMMARY.json`

[Reusable summary script](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/coordination/summarize_native_convergence.py)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/coordination/summarize_native_convergence.py`

The original scorer reports objective 2.7967302990974003 for its explicitly available flow/fluid-temperature observations. It does not include pressure loss, wall temperature or local heat, and this first uncalibrated point is not claimed to improve on the previous finite search. Source inputs prescribing cooler duty remain in force. The pilot consumes one of the new primary study’s 24 proposal slots and four of its 250 maximum case calls; it does not reset or add to the old 40-request fit budget.

[Policy point, complete typed outputs and budget accounting](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_parallel_pilot_01/RESULT_HANDOFF.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_parallel_pilot_01/RESULT_HANDOFF.json`

The ongoing Python controller has now requalified these exact receipts and charged the pilot as its first primary proposal. It selected request 2 mathematically and started two independent native SAM cases on its separate core pair. The existing coordinate-poll calibration has resumed its third fold at charged request 5. Both are finite active workflows; final parameter freeze, six retrospective tests, local thermal/hydraulic comparison and the final modeling-form assessment remain open. The new controller’s present source approval covers its first fresh session; an exact checkpoint must be checked under ownership before a later resource session resumes.

[Normal next-candidate launch observation](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_continuation_session_01/FIRST_ONGOING_CANDIDATE_OBSERVATION.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_continuation_session_01/FIRST_ONGOING_CANDIDATE_OBSERVATION.json`


### How Python selects the next SAM coefficients

The controller changes two dimensionless coefficients: the branch-transport coefficient $\beta\in[0,1]$ and friction multiplier $\eta\in[1,4]$, with selected Darcy law $f_D=\eta64/Re$. The preceding case table, boundaries and unchanged numerical gates apply. The policy fits a surrogate of the existing flow/fluid-temperature objective $J$; every accepted objective comes from a native SAM case and the unchanged scorer. It does not infer missing wall-temperature, pressure-loss or local-heat targets.

Define the normalized point $\mathbf x=(\beta,(\eta-1)/3)$. For accepted losses $J_i$, let $\bar J$ be their mean and $s_J$ their population standard deviation bounded below by $10^{-8}$; for one accepted loss the code uses $s_J=1$. These loss scales are algorithmic, not measurement uncertainty. The dimensionless Gaussian kernel has fixed length $\ell=0.3$ and diagonal nugget $\nu=10^{-6}$:

$$
k(\mathbf x,\mathbf x')=\exp\left[-\frac{\|\mathbf x-\mathbf x'\|^2}{2\ell^2}\right],\qquad
K_{ij}=k(\mathbf x_i,\mathbf x_j),\quad
(K+\nu I)\boldsymbol\alpha=(\mathbf J-\bar J\mathbf1)/s_J.
$$

For kernel vector $\mathbf k(\mathbf x)$ against accepted points, the surrogate mean and variance are

$$
m_J(\mathbf x)=\bar J+s_J\mathbf k^T\boldsymbol\alpha,\qquad
\sigma_J^2(\mathbf x)=s_J^2\max\!\left(0,1-\mathbf k^T\mathbf v\right),\quad
(K+\nu I)\mathbf v=\mathbf k.
$$

The implementation uses Cholesky factorization and triangular solves. Its spread measures uncertainty within this fixed surrogate; it is not a physical confidence interval or proof of a global optimum. An unconstrained Gaussian surrogate can also give a negative mean for this nonnegative loss; that mean is a proposal heuristic, never an admitted physical loss or a scored solver result.

The initial policy used accepted cases and two classified rejections: property-domain and numerical-mass failure. The reviewed continuation also recognizes a verified, isolated global reduced-heat-gate failure as an unscored numerical rejection. All six acceptance gates, the 420 K lower property bound and the 0.01 W heat-balance threshold remain unchanged. A separate kernel-weighted admission estimate uses these accepted and known-rejected cases. With accepted index set $A$ and known-rejection set $N$, it is

$$
p_A(\mathbf x)=\frac{1+\sum_{i\in A}k(\mathbf x,\mathbf x_i)}{2+\sum_{i\in A\cup N}k(\mathbf x,\mathbf x_i)}.
$$

The unit pseudo-counts prevent certainty from a small sample. Runtime errors and missing results are not rejection training labels; they stop the workflow for diagnosis. Known rejected points remain charged and receive no objective.

After at least four accepted points, let $J_*$ be the smallest accepted loss, $\Delta=J_*-m_J$, and $z=\Delta/\sigma_J$. For standard-normal cumulative distribution $\Phi$ and density $\phi$, the acquisition is

$$
EI(\mathbf x)=\Delta\Phi(z)+\sigma_J\phi(z),\qquad a(\mathbf x)=p_A(\mathbf x)EI(\mathbf x).
$$

For negligible $\sigma_J$, the code uses $EI=\max(\Delta,0)$. Before four accepted points, it instead maximizes admission-weighted minimum squared distance from observed points. The finite proposal pool contains four corners plus 256 Halton points, up to 260 distinct candidates; attempted points are excluded by exact floating-point identity. Ties follow deterministic pool order. This is mathematical proposal selection, not manual coefficient adjustment.

The primary fit permits 24 new proposals and each of four leave-one-case-out fits permits 12. The pilot is charged as primary proposal 1. Nine qualified older nominal observations may warm-start the primary fit, while each leave-one-case-out fit starts without those pooled objective labels. This unequal search effort makes the fold results conditional finite-search sensitivity checks, not equal-budget unbiased cross-validation. Historical test exposure also prevents describing the six assessments as blind validation.

The finite stopping rule can stop after three consecutive low-acquisition opportunities only after at least eight new proposals and at least four trials without meaningful observed improvement. Budget, no-accepted-point and exhausted-pool stops are separate. No such rule certifies global convergence. Physical response checks and the retrospective test barrier remain outside the surrogate.

[Exact proposal implementation](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/models/autonomous_native_study_07/revision_02_checkpoint_counter/adaptive_policy.py)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/models/autonomous_native_study_07/revision_02_checkpoint_counter/adaptive_policy.py`

[Study accounting and stopping implementation](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/models/autonomous_native_study_07/revision_02_checkpoint_counter/study_controller.py)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/models/autonomous_native_study_07/revision_02_checkpoint_counter/study_controller.py`

[Selected finite budgets and policy constants](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/models/autonomous_native_study_07/revision_02_checkpoint_counter/RUN_PLAN_SOURCE.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/models/autonomous_native_study_07/revision_02_checkpoint_counter/RUN_PLAN_SOURCE.json`


### Continuation after a verified numerical rejection

Read the executed case records and inputs below before the rejection result. The common geometry, material laws, heating/cooling boundaries and discretization in the preceding four-case table apply; this is a different coefficient point, not the pilot point.

| Case definition | Request8 setting |
|---|---|
| Status/question | Steady computational development cases; test whether the proposed coefficients pass the existing numerical admission rules |
| Coefficients | Branch coefficient beta=0.90234375; Darcy multiplier eta=1.876543209876543; dimensionless |
| Geometry, properties and BCs | Same declared 32-section PBPipe geometry, cylindrical walls, material tables and per-case prescribed powers/cooler/ambient inputs documented in each executed case |
| Method and controls | Same steady unknowns, FD/full-SMP/LU settings and 600s native cap; no accepted transient horizon |
| Parameter/data role | Nominal-only search proposal; no test response used; no accepted objective assigned |
| Admission/limits | Original six gates, property-table bounds and 0.01W global heat threshold; process completion is separate from scientific acceptance |

[salt_1 executed case and assumptions](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_continuation_session_01/native_session/source_92846f65411d0bf2/evaluations/a5f6a187f973299594148e7e/actual/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_continuation_session_01/native_session/source_92846f65411d0bf2/evaluations/a5f6a187f973299594148e7e/actual/CASE_RECORD.md`

[Exact executed input](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_continuation_session_01/native_session/source_92846f65411d0bf2/evaluations/a5f6a187f973299594148e7e/actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_continuation_session_01/native_session/source_92846f65411d0bf2/evaluations/a5f6a187f973299594148e7e/actual/input.i`

[Resolved native command](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_continuation_session_01/native_session/source_92846f65411d0bf2/evaluations/a5f6a187f973299594148e7e/actual/EXACT_NATIVE_COMMAND.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_continuation_session_01/native_session/source_92846f65411d0bf2/evaluations/a5f6a187f973299594148e7e/actual/EXACT_NATIVE_COMMAND.json`

[salt_2 executed case and assumptions](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_continuation_session_01/native_session/source_92846f65411d0bf2/evaluations/fd25bdba441be6d9bf857e7d/actual/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_continuation_session_01/native_session/source_92846f65411d0bf2/evaluations/fd25bdba441be6d9bf857e7d/actual/CASE_RECORD.md`

[Exact executed input](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_continuation_session_01/native_session/source_92846f65411d0bf2/evaluations/fd25bdba441be6d9bf857e7d/actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_continuation_session_01/native_session/source_92846f65411d0bf2/evaluations/fd25bdba441be6d9bf857e7d/actual/input.i`

[Resolved native command](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_continuation_session_01/native_session/source_92846f65411d0bf2/evaluations/fd25bdba441be6d9bf857e7d/actual/EXACT_NATIVE_COMMAND.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_continuation_session_01/native_session/source_92846f65411d0bf2/evaluations/fd25bdba441be6d9bf857e7d/actual/EXACT_NATIVE_COMMAND.json`

[salt_3 executed case and assumptions](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_continuation_session_01/native_session/source_92846f65411d0bf2/evaluations/e2dcaa239182ef210ff1c4d0/actual/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_continuation_session_01/native_session/source_92846f65411d0bf2/evaluations/e2dcaa239182ef210ff1c4d0/actual/CASE_RECORD.md`

[Exact executed input](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_continuation_session_01/native_session/source_92846f65411d0bf2/evaluations/e2dcaa239182ef210ff1c4d0/actual/input.i)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_continuation_session_01/native_session/source_92846f65411d0bf2/evaluations/e2dcaa239182ef210ff1c4d0/actual/input.i`

[Resolved native command](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_continuation_session_01/native_session/source_92846f65411d0bf2/evaluations/e2dcaa239182ef210ff1c4d0/actual/EXACT_NATIVE_COMMAND.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_continuation_session_01/native_session/source_92846f65411d0bf2/evaluations/e2dcaa239182ef210ff1c4d0/actual/EXACT_NATIVE_COMMAND.json`

The eighth proposed point was not accepted. The saved cases include a property-domain rejection and two isolated global heat-gate failures; their native processes completed, but the scientific acceptance checks failed. The fourth case was not run after the workflow stopped. No loss is assigned to these rejected outputs, and a missing case is not used as a negative training label. The controller may reject a proposed point from a verified failed case; computing an accepted objective still requires the complete declared case set.

The continuation qualifies the existing producer-recorded checker inputs, preserves the original stopped study and all eight charged attempts, and records the new rejection policy explicitly in a versioned study. It permits the next proposal to be sequence9 within the original24-proposal primary budget. Fixed assessments retain their numerical-gate stop; unrecognized errors, unsafe cleanup, missing provenance and unexpected evaluator exits remain stops. No solver, tolerance, material law, prescribed boundary or physical output was changed to obtain this continuation. This is an implemented admission-policy amendment, not evidence of an improved fitted model.

[Actual rejected-case records, inputs and qualified checker evidence](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_study_heat03_01/REQUEST08_QUALIFIED_CASES.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_study_heat03_01/REQUEST08_QUALIFIED_CASES.json`

[Independent source, method and metadata review](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-10_autonomous_native_study_07/request08_heat_gate_source_proposal_01/implementation_heat03_review_01/revision_05_final/REVIEW_DISPOSITION.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-10_autonomous_native_study_07/request08_heat_gate_source_proposal_01/implementation_heat03_review_01/revision_05_final/REVIEW_DISPOSITION.json`

[Actual zero-native metadata continuation receipt](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_study_heat03_01/METADATA_RECOVERY_COMPLETION.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_study_heat03_01/METADATA_RECOVERY_COMPLETION.json`

[Explicit method continuation and identity](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_study_heat03_01/METHOD_CONTINUATION.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/autonomous07_study_heat03_01/METHOD_CONTINUATION.json`

[Current constraint-classification source packet](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/models/autonomous_native_study_07/revision_05_heat_gate_admitted_run_checked/FROZEN_PACKET.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/models/autonomous_native_study_07/revision_05_heat_gate_admitted_run_checked/FROZEN_PACKET.json`


## Held full-frame CFD recovery — December10

### Actual case and observation definition

Read the [restored CFD model, source boundaries and observation table](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/full12279_step_rpc_context_actual_06/CASE_RECORD.md) before the execution result.

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/full12279_step_rpc_context_actual_06/CASE_RECORD.md`

This is read-only postprocessing of Salt2 +10% at source time 12279 s, using the exact restored collated64 mesh, source dictionaries and saved primitive fields. It does not advance CFD, run SAM or fit a parameter. The selected metadata recipe includes the saved wall-heat-flux and wall-shear-stress fields, so no auxiliary field-generation phase was required. Physical geometry, heating/cooling and property settings remain those of the archived source case; this observation is not a new boundary-condition experiment. Its actual source-file selection and invocation are in the [terminal handoff](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/FULL12279_STEP_RPC06_TERMINAL_HANDOFF.json).

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/FULL12279_STEP_RPC06_TERMINAL_HANDOFF.json`

### Qualified diagnostic and retained fidelity failure

The new observation passed the original controlled-preabort diagnostic policy with 64 genuine rank/token links, the original primitive-restoration and h/Cp controls, and complete wall-node and wall-only Cartesian-traction metadata. The current-step query was saved before its assertion; it reports 64 tasks in RUNNING state and all original ownership predicates passed. The new invocation therefore resolves the missing observation for this frame. It does not explain the previous failed query, whose discarded response remains unavailable.

The reader exited 1 at the original deliberate wall-reconstruction mismatch branch. Native process acceptance, stored/reconstructed wall equivalence, reference acceptance and full conservative match remain false; cleanup passed. This is qualified diagnostic data, not a passed wall-fidelity check or evidence of physical accuracy. Cartesian traction is not an irreversible local pressure loss. Cut/surface equivalence, outer-wall-skin interpretation and a storage derivative remain unqualified.

The [independent compact receipt](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-10_autonomous_native_study_07/full12279_step_rpc_context_06_binding/actual_01/RECEIPT.json) joins the actual case/input/command, 64 rank tokens, 64 nonce-bound expected-fatal proofs, saved current-step response and produced output receipts. It reads compact records only; it does not replay a field reader, reducer, native process or scorer.

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-10_autonomous_native_study_07/full12279_step_rpc_context_06_binding/actual_01/RECEIPT.json`

### Completion of the selected 159 observations

The following executed case records state the retained CFD model, archived boundaries, selected fields and diagnostic observation before the collection result. These six cases use the same read-only restoration procedure described above; no CFD time integration or SAM solve was added.

[Actual CFD case: salt2_hi10q at 13700 s](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/full_remaining6_actual_07/salt2_hi10q__13700/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/full_remaining6_actual_07/salt2_hi10q__13700/CASE_RECORD.md`

[Actual CFD case: salt2_hi10q at 13760 s](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/full_remaining6_actual_07/salt2_hi10q__13760/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/full_remaining6_actual_07/salt2_hi10q__13760/CASE_RECORD.md`

[Actual CFD case: salt2_hi5q at 9773 s](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/full_remaining6_actual_07/salt2_hi5q__9773/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/full_remaining6_actual_07/salt2_hi5q__9773/CASE_RECORD.md`

[Actual CFD case: salt2_lo10q at 14755 s](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/full_remaining6_actual_07/salt2_lo10q__14755/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/full_remaining6_actual_07/salt2_lo10q__14755/CASE_RECORD.md`

[Actual CFD case: salt2_lo5q at 10270 s](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/full_remaining6_actual_07/salt2_lo5q__10270/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/full_remaining6_actual_07/salt2_lo5q__10270/CASE_RECORD.md`

[Actual CFD case: salt4_hi10q at 15640 s](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/full_remaining6_actual_07/salt4_hi10q__15640/CASE_RECORD.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/full_remaining6_actual_07/salt4_hi10q__15640/CASE_RECORD.md`

All six remaining frames completed their original controlled-preabort diagnostic checks, including genuine 64-rank participation, restored primitives, expected-fatal records and cleanup. Together with the separately received 12279 s frame and the original 152 observations, the independently checked collection contains exactly 159 distinct selected case/time observations across all ten cases. The original 152 were not rerun. The six-frame batch took 688.924 s wall time. Original failed attempts remain failed historical evidence.

[Independent receipt and all executed case/command records](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-10_autonomous_native_study_07/full_remaining6_completion_07/actual_01/RECEIPT.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-10_autonomous_native_study_07/full_remaining6_completion_07/actual_01/RECEIPT.json`

Collection completion does not change the deliberate wall-reconstruction mismatch. Native process acceptance, stored/native wall equivalence, reference acceptance, full conservative match and physical validation remain false. The original outer-launch qualification remains withheld. These are received diagnostic observations, not 159 validated CFD solutions or a pressure-loss calibration dataset.

[Exact admitted case/time index](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-10_autonomous_native_study_07/full_remaining6_completion_07/actual_01/FULL159_ADMITTED_INDEX.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/numerics/2026-12-10_autonomous_native_study_07/full_remaining6_completion_07/actual_01/FULL159_ADMITTED_INDEX.json`

The selected time ranges are unequal. The final contiguous groups span 20 s for Salt1, 9 s for Salt2–4 and Salt2 ±5%, and 100 s for the four ±10% cases. Those four cases also contain an isolated earlier observation separated by a large gap. Do not average across these gaps or equate these groups with the separate 300 s stored-channel windows. No steady condition or storage derivative is established by this membership summary.

[Reproducible temporal-support summary](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/coordination/full159_time_support_03_admitted/README.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/coordination/full159_time_support_03_admitted/README.md`

For local hydraulic comparison, the existing force and inventory outputs do not recover velocity-weighted force products. An independently reviewed stress-work observer already exists as unexecuted source. It should be reused if that next observation is selected; signed stress work alone is not irreversible pressure loss or a complete mechanical-power balance.

[Source assessment of available hydraulic observations and missing work products](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/models/cfd_postprocess_source/compact_budget_receiving_01/hydraulic_observation_status_04/FINDING.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/models/cfd_postprocess_source/compact_budget_receiving_01/hydraulic_observation_status_04/FINDING.md`


**December 11 equation/source comparison:** [Eleven master configurations, hydraulic and thermal equations, cooler boundaries and numerical limits](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/master_form_equation_comparison_01/REPORT.md). The retained-source signed junction law above was independently reviewed before correction; the original report bytes and exact source continuity are preserved in the [correction record](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/review/master_form_equation_source_01/REPORT_CORRECTION.json). P6 remains an unresolved source identifier and the full numerical matrix is incomplete.

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/master_form_equation_comparison_01/REPORT.md`

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/review/master_form_equation_source_01/REPORT_CORRECTION.json`


**All-ten cooler-boundary interpretation, December 11:** [Archived input declarations, actual SAM allocations and complete power table](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/coordination/cooler_boundary_matching_01/README.md). Both comparisons prescribe cooler power. The six retrospective cases vary main heating and cooler removal together; they do not isolate a heater-only change. Static input identity does not establish identical local wall/source operators, terminal boundary constancy, stationarity or independent physical cooler prediction. No input, solver, response, score or ML rule was changed by this clarification.

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/coordination/cooler_boundary_matching_01/README.md`


### Executed reference-model ambient and geometry choices

The retained P1/P3 replay uses active exterior conductance/radiation rows on four physical parents. Those rows replace the ordinary ambient term on matched sections, using a diagnostic exterior-surface temperature from the resistance network; unmatched parents retain the ordinary fallback. Its common builder uses a one-inch insulation base: the P1 factor 0.08 gives 2.032 mm, and the P3 section map acts on that base. The localized constructor instead uses 1.4 in = 35.56 mm, clears those role rows and applies its signed localized closure. The actual-input companion gives the case-specific row coefficients and geometry, including the quartz dimensions that differ from the native model. These choices must remain visible when comparing forms; different labels do not isolate a friction-only change.

[Actual seventeen reference-model inputs and definitions](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/master_form_equation_comparison_01/MODEL_AND_INPUTS_FIXED17.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/master_form_equation_comparison_01/MODEL_AND_INPUTS_FIXED17.md`

The recovered original common builder already selected the one-inch scenario and installed operator rows. Its exact identity strengthens the builder provenance; the complete historical engine/helper/configuration revision remains unqualified. Current calculations therefore remain retained-source replays under their executed configurations. The source correction changes their description, not any input, balance, response or score.

[Exact source finding](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/review/master_fixed11_balances_01/ambient_geometry_source_01/SOURCE_FINDING.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/review/master_fixed11_balances_01/ambient_geometry_source_01/SOURCE_FINDING.json`
