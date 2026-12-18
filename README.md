# SAM–TAMU CFD thermal and hydraulic assessment

Active author-selected source: [Andresfierro231/sam-report](https://github.com/Andresfierro231/sam-report). This is a **working paper**, not a completed physical-validation claim or a submission-ready manuscript.

Read [REPORT.md](REPORT.md) or the [compiled paper](paper.pdf). The main text includes **four nominal training cases and all six previously exposed retrospective tests**. It introduces SAM, explains an actual Salt3 input, retains complete case/model/BC tables before results, and discusses section heat paths, hydraulic diagnostics and thermal performance evidence. Cooler duty is supplied, not independently predicted. No new SAM/CFD solve, field extraction, fitting or scoring was performed for this manuscript integration.

Local owner checkout:
`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/manuscripts/sam-report`

## Model, inputs and evidence

[MODEL_AND_INPUTS.md](MODEL_AND_INPUTS.md) contains all ten reader-facing case records. [SOURCE_INDEX.md](SOURCE_INDEX.md) and [SOURCE_INDEX.json](SOURCE_INDEX.json) identify original absolute paths, compact preserved copies and hashes. [data/INPUT_MANIFEST.json](data/INPUT_MANIFEST.json) selects the exact shared base/coefficient/masks and archived standalone execution evidence. All files under inputs/as_run retain original source/preparation headers; command, completion and canonical receiving establish subsequent execution. Portable include masks are reconstructions, not newly executed cases. The annotated Salt3 excerpt is explanatory, not a separate runnable deck.

[TECHNICAL_REPORT.md](TECHNICAL_REPORT.md) is the earlier issued report snapshot; its dated publication statements remain historical. Overleaf is superseded as the active target and is not a blocker for this GitHub paper. Original main.tex is preserved at initial Git revision 55b7716809220428921837f6c9983bbca06ba836 and in [history/initial_main.tex](history/initial_main.tex), including its original comments.

Source/documented/assembled axial terms remain distinct. Selected fluid_conduction=false and dim_wall=1, or 112 axial fluid elements/wall samples, do not establish compiled axial solid connectivity. Radial equivalent-k does not qualify isotropic axial use. MainSAM’s retained-baseline decision is linked in the manuscript. Scientific runtime/budget authority remains with MainSAM.

## Reproduce the paper

On TACC, from this checkout:

```bash
bash reproduce.sh
```

This runs the existing-evidence assembly, plots the issued signed heat differences, renders native LaTeX, compiles after loading texlive/2023 in the same shell, and checks the package. Python requires NumPy and Matplotlib; the plotter uses options compatible with the installed plotting environment. BUILD_RECEIPT.json records the actual compiler. Render/figure hashes prevent compiling stale sources or missing figures. main.tex, paper.pdf, figures and receipts are tracked; transient build logs/auxiliaries stay under ignored build/.

The figure source is sources/heat/SIGNED_HEAT_COMPARISON.csv, not raw fields. The producer checks all200 rows, membership across all10 cases and text bounds; it does not compute a new performance score. No image/PDF pages were visually inspected. Source generation is deterministic except receipt timestamps and compiler/PDF metadata; matching source hashes do not prove physical validity.

## Incomplete analysis and ownership

The paper’s evidence-status table distinguishes quantified flow/fluid-T discrepancies, grouped heat/native pressure diagnostics, imposed cooler duty and unresolved matched quantities. No arbitrary letter grades, new tolerances or probability intervals are introduced. PAPER001 frozen source-definition review, PAPER003 conservative physical-section/path ledger, PAPER004 matched pressure assessment, PAPER005 wall/profile/path assessment and PAPER006/007 metrics/pipeline receiving remain explicit tasks until their owner receipts arrive.

One Sol operational coordinator owns task receiving/navigation. Writer alone owns this checkout and index; analysts deliver compact evidence through the author-request bundle. Do not repeat finished solver campaigns, fit to retrospective test outcomes, overwrite immutable inputs, modify reviewed SOURCE_CHECK, or infer geometry/support from nearest points or names. Author instructions require named approval before any visual figure/PDF inspection. Scoped normal GitHub commits/pushes are authorized; no force push, secret export or raw bulk payloads.

Coordinator source definitions are preserved in contracts/: all10, typed gaps and separate legacy/terminal lanes. CONTRACT_FREEZE_RECEIPT.json is SOURCE_DEFINITIONS_FROZEN_REVIEW_PENDING; heat-path schemas are source-only, with physical32 mapping NULL. No observation admission or new scoring follows from import. data/CONTRACT_IMPORT.json records exact hashes.

MainSAM selected search_00/01/02 as separately labelled PRIMARY terminal source lanes; legacy tables/figure are SECONDARY existing context, not transferred by coefficient equality. One shared six-case test execution is counted once through PRIMARY_FINAL_ASSESSMENT_RECEIPT.json. Original18training/18test flow/fluidT contract retained; wall/heat/pressure diagnostic. Thermal005 readiness is source-only; no new result values/scoring/runtime.

## Accepted primary scalar comparisons

The main paper now transcribes accepted actual RESULTS/COMPLETION and MainSAM receiving from accepted/actual_scalars/. Read PRIMARY_CASE_AND_INPUTS.md before those values. The original10cases/36unique pairs/108labelled views/102source groups remain distinct counts; sharedsix is one execution. Flow metrics use literal source groups; temperature rows are individual pairs only. No new relative/diagnostic scores, uncertainty interval or physical validation.

`tools/present_actual_scalars.py` copies already accepted values and formats tables; it never imports or runs the archived evaluator/adapter/runner sources. Those `_source.py` files are immutable audit copies, not reproduction commands. No rerun of production, observers, fields or native simulations is part of paper reproduction. data/ACTUAL_RESULTS_IMPORT.json pins all immutable outputs and primary inputs. Earlier mixed objectives and legacy tables remain separately labelled historical evidence; they are not silently replaced. Receipt-history reconciliation is additive, with no retry.

## Issued native accounting

NATIVE_MODEL_ACCOUNTING.md and accepted/native_accounting preserve320issued native component rows and10original global ledgers with case/context/flags/source-cell hashes. GLOBAL exterior already includes caps; SECTION exterior is solid exterior only. This is native accounting, not paired CFD assessment or wholePAPER003/004completion. No resums/residuals/shares/ratios/grades are computed by the presentation script. The6.6MB sectionJSON and5.6MB CSV retain repeated provenance literally; these two exact source tables have named byte/hash size bounds in the import manifest, not an allowance for raw scientific fields or archives.

## Failed wall receiving and pressure source boundary

[WALL_RECEIVING_STATUS.md](WALL_RECEIVING_STATUS.md), included in the main report, explains the case/input context before the failed saved-wall receiving outcome. Strict interval support rejected the one attempt before CFD endpoint comparison. Endpoint equivalence, actual cause and a revised policy remain unestablished; no tolerance change or retry is selected. This is receiving rejection, not solver divergence or physical model failure. The pressure review establishes a missing reviewed port bridge in the named inventory, not global pressure-data absence. Accepted scalar results and literal native accounting remain separate. [data/WALL_RECEIVING_IMPORT.json](data/WALL_RECEIVING_IMPORT.json) identifies the 13 exact metadata copies, including failed evidence; no field payload was read, and no calculation, plot or solve was run for this update.

## Accepted copied static-pressure diagnostic

[PRESSURE_E2_DIAGNOSTIC.md](PRESSURE_E2_DIAGNOSTIC.md), included in the main report, presents the frozen ten-case static-Pa diagnostic after its [case/input and archived-snapshot context](PRESSURE_CASE_AND_SNAPSHOTS.md). Upper-minus-lower/native-minus-reference signs, original P1 sampling, own-port pressure-area operators and unequal supports are retained. Exact numeric tokens are copied; no calculation, percentages, scores, grades, fitting or causal friction/loss claim is introduced. The archived snapshot reference does not establish current-primary CFD equivalence or physical validation. Salt3 retains its historical version and typed NULL commitments; time/datum/unit/build limits remain. E2/be3e are consumed and old failures preserved. PAPER004 stays open; wall HOLD/cause-policy NULL/no retry unchanged. [data/PRESSURE_E2_IMPORT.json](data/PRESSURE_E2_IMPORT.json) records source/custody copies. No new run or backup dispatch belongs to this integration.

The preferred pressure context is the same author's additive corrected full context, adapted portably by `python3 tools/present_pressure_context.py`. It uses explicit case IDs, including source-list versus result-row locator differences. Original frozen context/interpretation/value tokens remain unchanged; MAPPING_DISPOSITION and correction verification document the Salt2/Salt3 context transposition. The corrected companion precedes claims. Only existing accepted metadata/report files are read by this presentation step.

The additional MainSAM interpretation-receiving receipt (SHA256618aa8ec55468ff56a18854e5d04a25bd0a760ba00c23750f47212c92cea8f3d) is preserved exactly in accepted/pressure_e2 and the pressure source index. It predates the context correction. The main text retains editable P1 interpolation, own-port pressure-area and signed static-difference equations; these method definitions are not evaluated during integration. Stable publication coverage goes to the existing backup owner without duplicating the separate prior73-file packet.

MainSAM's exact case-ID snapshot reconciliation is preserved in accepted/pressure_e2/SAM_PRESSURE_SNAPSHOT_IDENTITY_RECONCILIATION.json (SHA2566b2d513c). It confirms all ten underlying source-context/result labels and references already match; no frozen source, result or acceptance change. The additive correction qualifies derived reader-context descriptions only.

MainSAM's later human reader-context receiving59eff113 is copied exactly and linked before pressure values. It verifies the preferred corrected human headings and distinguishes that check from earlier6b2 JSON equality, which did not resolve the separate original Markdown mismatch. Corrected63c context/3c mapping, original sources, numeric tokens and acceptance remain unchanged.
