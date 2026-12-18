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
