# Ten-case heat-transfer distribution comparison

The purpose is to compare the heat-transfer distribution of the retained SAM pipe model with the existing CFD observations across the four nominal training cases and six heater-power test cases. The coefficients are frozen; no test response is used to refit them in this calculation. The tests are retrospective because prior exposure is recorded.

Read the complete model, assumptions, boundary conditions, executed inputs and paired CFD case records before the numerical comparison:

[Case and input tables for all ten cases](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/final_ten_case_heat_comparison_01/CASE_AND_INPUTS.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/final_ten_case_heat_comparison_01/CASE_AND_INPUTS.md`

| Item | Model and observation definition |
|---|---|
| SAM form | Existing native steady pipe flow with coupled cylindrical multilayer walls; 32 fluid sections and 28 wall sections. |
| Fixed coefficients | Branch/endcap transport factor β=0.4214328637393796 and Darcy-friction multiplier η=1.7748101693393585; no change from the retained model. |
| Supplied boundaries | Original per-case heater powers, ambient conditions and cooler duty from the executed inputs. Cooler heat removal is prescribed, not independently predicted. |
| CFD reference quantity | Native heat.q re-evaluated on original case checkpoints and integrated over source-defined patches. It is not literal stored wallHeatFlux, as-run custom cooler flux or exterior heat loss. |
| Comparison geometry | Sixteen shared inner-wall groups; multiple SAM sections may share one CFD total. Four direct-cap paths remain separate. There are not 28 independently resolved CFD wall observations. |
| Time | Existing steady SAM solutions versus individual instantaneous CFD checkpoints. No averaging interval, stationarity or storage assessment is supplied here. |
| Numerical acceptance | All ten SAM cases retain the original six reduced gates and their actual execution/custody evidence. This table export adds no solver acceptance or physical qualification. |
| Scope | Descriptive differences only. CFD wall fidelity, physical/reference validation, full conservative equivalence and complete thermal/hydraulic assessment remain unqualified. |

The input package contains one common base, one frozen coefficient include, four training masks and six test masks. The linked case/input companion lists each actual executed deck, portable mask, geometry/material configuration and native command before any result.

## Definitions and signs

Let $Q_{S,g}$ and $Q_{C,g}$ be the SAM and CFD heat-transfer rates for shared group $g$, in watts. For inner groups, positive heat transfer is fluid to wall. The SAM quantity is minus the stored wall-to-fluid rate, summed only over the sections assigned to that group. The CFD quantity is the outward native heat.q integral over its assigned patches. Direct-cap rates are positive from fluid to ambient and are reported independently.

$$
\Delta Q_g=Q_{S,g}-Q_{C,g},\qquad
D_{\mathrm{MA}}=\frac{1}{N}\sum_{g=1}^{N}|\Delta Q_g|,\qquad
D_{\max}=\max_g|\Delta Q_g|.
$$

Here $D_{\mathrm{MA}}$ is the mean absolute numerical difference and $D_{\max}$ is the largest absolute numerical difference, both in watts. They describe the supplied computational quantities; neither is a physical error estimate, a new training objective or an acceptance score. The signed sums below are taken within each path family. Inner and direct-cap totals are never added to construct a new global heat budget.

## Sixteen shared inner-wall groups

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

## Four direct-cap paths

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

## Full data and reproducibility

The CSV contains exactly 200 rows: sixteen inner groups and four cap paths for each of ten cases. It preserves original case order, group membership, sign convention, both rates and their signed difference. No ranking, fitting or new score is calculated.

[All 200 signed heat-transfer rows (CSV)](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/final_ten_case_heat_comparison_01/SIGNED_HEAT_COMPARISON.csv)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/final_ten_case_heat_comparison_01/SIGNED_HEAT_COMPARISON.csv`

A short preview of the CSV follows. All rates and differences are in watts; the complete source group and patch lists are retained in the file.

| Case | Path | Group | SAM (W) | CFD (W) | SAM−CFD (W) |
|---|---|---|---:|---:|---:|
| salt_1 | inner | pipe_00 | 7.076816 | 7.042444 | 0.034372 |
| salt_1 | inner | pipe_02_fit_in | 0.907828 | 0.917252 | -0.009425 |
| salt_1 | inner | pipe_02_fit_out | 0.907964 | 0.914076 | -0.006112 |
| salt_1 | inner | pipe_02_quartz | -1.107114 | -0.887341 | -0.219774 |

[Per-case descriptive statistics (JSON)](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/final_ten_case_heat_comparison_01/DESCRIPTIVE_STATISTICS.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/final_ten_case_heat_comparison_01/DESCRIPTIVE_STATISTICS.json`

[Reusable standard-library table-export script](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/final_ten_case_heat_comparison_01/export_heat_summary.py)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/final_ten_case_heat_comparison_01/export_heat_summary.py`

[Exact source-pinned invocation](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/final_ten_case_heat_comparison_01/SAVED_COMMAND.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/final_ten_case_heat_comparison_01/SAVED_COMMAND.json`

[Table-export completion and first/late inputs](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/final_ten_case_heat_comparison_01/EXPORT_RECEIPT.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/final_ten_case_heat_comparison_01/EXPORT_RECEIPT.json`

The export script was run once under a 60-second timeout, a 30-second CPU cap, a four-GiB address-space cap and a lease for CPU126 in the existing allocation. It completed in about 0.30 seconds. It read only the already received comparison, index, completion and independent receiving JSON plus its own source. It opened no raw CFD/SAM field, Exodus, CSV source, solver log or scientific package and ran no solver. Its generated CSV is a presentation export. The exact command is saved above; regeneration must use a new output directory so existing artifacts are preserved.

[Independent receiving of all ten comparisons](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/coordination/legacy_rev03_ten_case_heat_actual_02/RECEIPT.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/coordination/legacy_rev03_ten_case_heat_actual_02/RECEIPT.json`

[Accepted comparison JSON](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_rev03_ten_case_heat_comparison_02/COMPARISON.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_rev03_ten_case_heat_comparison_02/COMPARISON.json`

[Response-free source/case index](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_rev03_ten_case_heat_comparison_02/INDEX.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_rev03_ten_case_heat_comparison_02/INDEX.json`

[Original comparison completion and custody](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_rev03_ten_case_heat_comparison_02/COMPLETION.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_rev03_ten_case_heat_comparison_02/COMPLETION.json`

## What this establishes and what remains

The local signed heat comparison is now available for all four training and six retrospective test cases using the unchanged retained model. Its complete 200-row output makes the existing regional differences inspectable without another field extraction. The earlier four-case seed comparison remains historical and has not been replaced in its original files.

This does not establish that SAM predicts cooler duty, that the CFD boundary implementation is physically qualified, that instantaneous CFD and steady SAM share a verified steady window, or that the full pressure-loss and heat-path comparison is complete. The original false wall-fidelity/reference flags remain false. Native full enthalpy/internal-energy correspondence, independently resolved local surface equivalence, uncertainty and the remaining hydraulic observations still require their own evidence. No new model, fitting decision, test-use decision or scientific acceptance threshold follows from this report.

[Source-backed interpretation of β and the four direct-cap paths](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/final_ten_case_heat_comparison_01/DIRECT_CAP_INTERPRETATION.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/final_ten_case_heat_comparison_01/DIRECT_CAP_INTERPRETATION.md`

The executed β attenuates four lumped core-fluid-to-cap sinks only; it is not also a wall-conductivity factor. Seven bare CFD stub surfaces map to these four sinks. Inherited per-section≈0.65 labels do not replace the actual frozen≈0.4214 cap coefficient. Unknown local branch/cap temperatures and boundary-operator equivalence prevent attributing the observed discrepancy or admitting cap heat as a new target. No coefficient, law, gate or calibration-admission flag changed.

