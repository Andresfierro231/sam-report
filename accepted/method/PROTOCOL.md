# Three optimizer arms for the next SAM campaign

This study asks whether a finite change in search strategy can find a better numerically admitted SAM parameter pair without changing the model, target data or acceptance criteria. It compares global constrained expected improvement, a feasibility-filtered version, and a local trust-region version. These are coordinated searches sharing a historical seed and exclusion ledger, not independent statistical replications. No optimizer has a physical-accuracy or global-optimum guarantee.

## Model and data before outcomes

| Item | Fixed scientific scope |
|---|---|
| Actual prior case/input records | [Ten-case cylindrical PBPipe input archive](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/model_exports/2026/12/11/legacy_frozen_ten_case_inputs_01/README.md) and [closed final-six case/scope](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/review/original_final_six_terminal_01/CASE_AND_SCOPE.md). Read these engineering assumptions, actual decks, CLI overrides and conservation/convergence evidence before historical outcomes or future search statistics. |
| Model | Existing steady one-dimensional closed-loop SAM model:32 physical fluid sections,28 cylindrical coupled steel/insulation wall structures and four fluid-only interface/cooler sections. Primitive fluid states and wall temperatures are solved; this is not the former plate substitute. |
| Dimensions/materials | Original CFD-assumption bore22.098mm, steel radial thickness1.651mm, insulation35.56mm, with separately declared fittings/quartz/heater stacks and property/source laws. Source references and applicability limits stay in the controlling case records. |
| Boundary/source assumptions | Original per-case heater allocation, ambient/exterior exchange, gravity, initial conditions, pressure datum and specified cooler removal remain fixed. Supplying cooler duty is conditional benchmarking, not independently predicting cooling. |
| Estimated physical-model coefficients | Dimensionless beta in[0,1] attenuates four lumped cap sinks; dimensionless eta in[1,4] multiplies the retained laminar friction form. Wall conductivity is not additionally tuned. No new parameter, bound or target family is added. |
| Numerical admission | Original finite-property-domain, positive-pressure, laminar, mass and signed reduced heat gates; original solver/discretization and residual thresholds. A converged native process may still fail a numerical gate. A gate failure is not automatically physical infeasibility. |
| Training data | Only the original four nominal CFD cases and admitted original observation rows/scales. Existing local wall/pressure/heat diagnostic comparisons are not new tuning targets. |
| Retrospective assessment | The same six heater-power variants, only after all three training winners are frozen. These cases were previously exposed; the assessment is retrospective, not blind. |
| Physical limits | Existing surface/weighting, boundary-body, property/phase, native equation-body, CFD steadiness and full-energy-equivalence limitations remain. Surrogate variation is algorithmic uncertainty, not physical confidence. |

Actual paths:

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/model_exports/2026/12/11/legacy_frozen_ten_case_inputs_01/README.md`

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/review/original_final_six_terminal_01/CASE_AND_SCOPE.md`

The original campaign is closed at40 primary/88 total charges. Its independently received source permits an immutable snapshot of49 unique PRIMARY observations and76 global parameter exclusions; the history also includes imported observations and therefore is not identical to the charged-request count. The initial adapter-identity snapshot is preserved. A second explicit source-equivalence snapshot binds the same PRIMARY rows to the new computation key, keeps the original adapter identity as ancestry, and separately records the native backend constructor identity. No old state, charge or model freeze is reset.

## Unchanged objective and statistical kernel

Let theta=(beta,eta) denote the two dimensionless coefficients. For available admitted family f, case c and observation j, y is the CFD reference value, yhat(theta) is the native prediction, and s is the original positive normalization scale in the same units as that observation. N_fc is the number of admitted observations for that family/case, C_f its cases, and F the set of available families. The existing scorer uses the case-balanced, then family-balanced objective

$$
J(\theta)=\frac{1}{|F|}\sum_{f\in F}\frac{1}{|C_f|}\sum_{c\in C_f}\frac{1}{N_{fc}}\sum_j\left(\frac{\widehat y_{fcj}(\theta)-y_{fcj}}{s_{fcj}}\right)^2.
$$

The exact `score_metrics.py` source is pinned in PLAN. Its missing families are unavailable, not zero errors; its scales are not automatically measurement uncertainties. Every newly scored point requires all four original nominal cases to pass. Qualified domain/mass/heat rejections have no J value and are used only by the admission model; unsafe, missing or unknown outcomes stop further requests rather than becoming poor scores.

The unchanged standard-library Gaussian-process kernel works in normalized coordinates z=(beta,(eta-1)/3). With length scale l=0.5 and nugget epsilon=1e-6, it uses

$$
k_l(z,z')=\exp\left[-\frac{\|z-z'\|_2^2}{2l^2}\right],\qquad K_{ij}=k_l(z_i,z_j)+\epsilon\delta_{ij}.
$$

Accepted objective values are centered and scaled by their empirical standard deviation, with the original numerical floor. Cholesky solves produce the posterior mean mu and standard deviation sigma; no new matrix solver, hyperparameter optimizer or machine-learning library is introduced. Both `adaptive_policy.py` and the reused state/classification helpers are byte-identical copies of the current qualified kernel.

The admission estimate is the original kernel-weighted Beta pseudo-count expression. With a=0.05, feasibility length l_f=0.1 and w_i=k_lf(z,z_i),

$$
\widehat P_f(z)=\frac{a+\sum_{i\in\mathrm{accepted}}w_i}{2a+\sum_{i\in\mathrm{qualified\ accepted\ or\ rejected}}w_i}.
$$

This estimate is not a calibrated probability of physical safety or validity. For best admitted objective J_min and Delta=J_min-mu, expected improvement and the original acquisition are

$$
\mathrm{EI}(z)=\Delta\Phi(\Delta/\sigma)+\sigma\phi(\Delta/\sigma),\qquad A(z)=\widehat P_f(z)\,\mathrm{EI}(z).
$$

The original zero-spread branch and initial admission-weighted space-filling fallback are retained. The finite original candidate pool consists of four corners plus256 base-2/base-3 Halton points, with exact duplicate removal. An isolated wrapper exposes only the pool argument of the original proposal function; reversing that one argument/pool change reproduces its original abstract syntax tree. Acquisition arithmetic, Gaussian-process fitting and admission calculations are unchanged.

## Predeclared optimizer choices

| Arm | Proposal rule | Optimizer settings, not physical-model calibration |
|---|---|---|
| A:GLOBAL_CEI | Original constrained EI over the remaining global pool | Original policy values unchanged |
| B:FEASIBILITY_FILTERED_CEI | Original constrained EI among remaining points with predicted admission at least0.8 | If none qualify, select the largest predicted-admission set, then original CEI within exact ties. This is an explicit heuristic fallback, not an admission waiver. |
| C:LOCAL_TRUST_REGION_CEI | Original constrained EI over the original pool mapped into a clipped normalized L-infinity box around the best admitted point | Initial radius0.15; halve after three consecutive qualified group rejections; double after three consecutive genuine admitted objective improvements; radius bounds[0.01,0.5]. |

For arm C, an original normalized pool point u maps to clip(z_best+r(2u-1),0,1). Exact duplicates and already claimed parameter pairs are removed after mapping. A genuine improvement means a strictly lower original admitted J than that arm's best prior value; a rejected group has no invented penalty or improvement. The trust radius changes search geometry only, never pipe geometry, property laws, solver tolerance or numerical gates.

Each arm stops after24 newly charged training proposals, the unchanged finite-pool/EI stopping rules, or12 qualified completed proposals without a genuine improvement. The 12-proposal rule is an operational spending limit, not evidence of convergence. Finished arms remain finished across blocks; neither poor progress nor unused allocation expands bounds, targets, gates or budgets.

## Parallel execution, claims and resumption

A persistent shared ledger tracks each arm's observations, all pending/completed parameter claims, typed receipt-cache references, request counters, trust radius and stopping reason. The method charges and checkpoints a unique request before execution can launch it. Candidate identities use exact binary64 parameter hex keys and the source-bound computation identity; case-cache entries carry case IDs, exact receipt/result references and a mandatory requalification role. They index references rather than duplicate large field-observation payloads into the state file.

Fixed round-robin proposal order and a completed-wave barrier make the searches deterministic for the recorded admitted-width sequence. Up to three searches can run simultaneously, with four case workers inside each request. Width1 or2 rotates all three arms rather than dropping an arm. Physical CPU templates are assigned by wave position, not search-ID modulo; this avoids collisions when a width-two wave rotates. Every search learns only from the common seed and its own new rows, while all searches exclude globally claimed points.

The execution owner admits actual job/node/CPU/RAM, current calibration, leases and complete-request time headroom. The method uses threads only to coordinate standard-library execution wrappers; each wrapper must spawn its scientific backend in a separate bounded Python process. Original NativeBackend, native preparation/evaluation, scorer, typed heat/domain/mass qualification and owned cleanup remain execution-owned. The source-bound backend constructor identity is recomputed and checked; it is never overwritten to force compatibility with an old adapter identity.

Only an exact already-published terminal journal may be reconciled after interruption without recomputation. Any unresolved charged request, uncertain cleanup, source conflict or unsafe result causes a global hold and no automatic native retry or refund. A lifetime supervisor lock prevents simultaneous controllers from launching a duplicate campaign. A known quiet resource boundary checkpoints without charging a request; later blocks continue the same counters and exclusions.

At most five saved10-hour blocks may be admitted under the separately approved50-node-hour ceiling. This is a ceiling, not a target to consume. Slot width is1..3 only when actual resources permit; the execution plan uses144GiB per search plus16GiB shared headroom. A source/context failure is not converted into a resource checkpoint. No scheduler submission or new native fit occurred in method preparation.

## Frozen assessment and deliverables

All three training winners must be frozen before any test response is used or assessment is dispatched. Each winner is the best admitted nominal objective available to its arm, including the immutable seed; it need not improve the existing model. The six retrospective variants are then predicted once per distinct winner/source identity, with exact compatible receipt reuse permitted. Identical winners share a genuinely qualified assessment rather than repeat the same native cases. Six-case scoring is allowed only after all six required predictions pass the original protected guard, and no assessment result returns to a proposal history.

The training ceiling is72 new groups or288 native cases; terminal assessments add at most18 cases, for306 in total before compatible reuse. MPI calibration is recorded separately. New-campaign counters are separate from the original40/88; unknown attempts are never refunded or relabelled. The code writes per-arm objective/admission/parameter/native-call/wall-time/convergence traces, keeps every failed reason or null, and reports no global optimum or physical confidence interval.

Machine outputs include editable Markdown/CSV views and immutable request/result/freeze references. `MODEL_EXPORT_REQUESTS.json` identifies each winner's actual input evidence and requests the existing base/include reconstruction machinery:base.i,coefficients.i,four training and six retrospective masks, and exact as-run decks/CLI/case records. Portable masks must be labelled reconstructed, not new runs; byte-equality reconstruction must be received before publication is called complete. No extra native parser run is selected merely to retest an already executed deck. Optional plots cannot block tables or source delivery.

## Source preparation and review

Constructed tests use synthetic objectives and temporary ledgers only. They check original-kernel equality, each optimizer arm, null/unknown classification, duplicate claims, resource boundaries, budget separation, round-robin width fallback, journal resumption, immutable freezes, the all-arm test barrier and identical-winner assessment reuse. Two initial fixture expectations were corrected and preserved:the original EI rule and a deliberately tiny finite pool could correctly stop before the isolated12-trial check. Production rules did not change to satisfy those fixtures.

Independent method and execution-source review, root's dated authority, current resource evidence and exact seed/source overlays are still required before any native work. This source packet is not a launch permission or a claim of prediction accuracy. The next actual step is the separately reviewed packed execution callback and saved scheduler chain, not hand-selected parameter changes.
