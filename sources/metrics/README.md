# Stored final legacy assessment: supported residual statistics

## Case and source scope

Engineering question: what signed discrepancies are actually reported for the already frozen legacy model on its six retrospective duty-change cases? These are known-duty conditional SAM predictions against already assessed CFD observables. No refit, new simulation, field reduction, new target read or scorer replay was performed.

Read the existing full [case/model/boundary/input report](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/REPORT.md) before interpreting the tables.
`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/REPORT.md`

The original four-case primary fit selected branch transport factor 0.4214328637393796 and wall friction multiplier 1.774810169339359. All geometry, material/closure choices, boundary and initial conditions, duties, mesh/steady-event and solver/gate definitions remain those of the linked as-run cases. Their numerical acceptance is distinct from physical validation. The final freeze hash is `5fc4176248a74e080aa8ae853af1356d0b080990a37dbac0caa923dfe0d7922f`. The canonical producer receiving record is [FINAL_OUTCOME_AND_OWNERSHIP_RECEIPT.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/coordination/legacy_rev03_terminal_actual_01/FINAL_OUTCOME_AND_OWNERSHIP_RECEIPT.json).
`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/coordination/legacy_rev03_terminal_actual_01/FINAL_OUTCOME_AND_OWNERSHIP_RECEIPT.json`

| Assessed case | Full as-run case record | Executed input |
|---|---|---|
| salt2_hi10q | [case record](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/19a226d6845f3a7796209f44/actual/CASE_RECORD.md) | [input.i](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/19a226d6845f3a7796209f44/actual/input.i) |
| salt2_hi5q | [case record](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/36e55e0de3001ffae0e4abf0/actual/CASE_RECORD.md) | [input.i](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/36e55e0de3001ffae0e4abf0/actual/input.i) |
| salt2_lo10q | [case record](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/fef4f43e7748d133746b2ab0/actual/CASE_RECORD.md) | [input.i](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/fef4f43e7748d133746b2ab0/actual/input.i) |
| salt2_lo5q | [case record](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/f92e28a75606c7891d336c9a/actual/CASE_RECORD.md) | [input.i](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/f92e28a75606c7891d336c9a/actual/input.i) |
| salt4_hi10q | [case record](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/daac06df96c69b274537401a/actual/CASE_RECORD.md) | [input.i](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/daac06df96c69b274537401a/actual/input.i) |
| salt4_lo10q | [case record](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/3305951d327f1513ef6581f2/actual/CASE_RECORD.md) | [input.i](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/3305951d327f1513ef6581f2/actual/input.i) |

Each residual is **prediction minus the stored assessed reference**. Positive bias means overprediction. Bias is the mean signed residual; MAE is the mean absolute residual; RMSE is the square root of the mean squared residual; maximum absolute error is the largest magnitude. Statistics are unweighted row summaries within one family and one unit. Normalization scales remain the producer's declared choices and are not uncertainty bounds.

## Family summaries

| family | units | n | bias | MAE | RMSE | max_absolute_error |
|---|---|---|---|---|---|---|
| flow | kg/s | 6 | 0.00077544476 | 0.00077544476 | 0.00087370774 | 0.0014794859 |
| fluid_temperature | K | 12 | 8.8447369 | 8.8447369 | 9.2191505 | 12.811859 |

These native-unit RMSE and maximum-error values also match the stored producer family summaries. Do not average kg/s and K or treat a normalization-weighted objective as a percentage accuracy. The report contains six flow rows and twelve temperature rows; source support/operator differences remain attached to each exported row.

## Per-case summaries

| case_id | family | units | n | bias | MAE | RMSE | max_absolute_error |
|---|---|---|---|---|---|---|---|
| salt2_hi10q | flow | kg/s | 1 | 0.0008956296 | 0.0008956296 | 0.0008956296 | 0.0008956296 |
| salt2_hi10q | fluid_temperature | K | 2 | 10.854216 | 10.854216 | 10.871387 | 11.464999 |
| salt2_hi5q | flow | kg/s | 1 | 0.00094194482 | 0.00094194482 | 0.00094194482 | 0.00094194482 |
| salt2_hi5q | fluid_temperature | K | 2 | 12.046796 | 12.046796 | 12.071065 | 12.811859 |
| salt2_lo10q | flow | kg/s | 1 | 0.00027756691 | 0.00027756691 | 0.00027756691 | 0.00027756691 |
| salt2_lo10q | fluid_temperature | K | 2 | 6.1218102 | 6.1218102 | 6.1566498 | 6.7758564 |
| salt2_lo5q | flow | kg/s | 1 | 0.00034856136 | 0.00034856136 | 0.00034856136 | 0.00034856136 |
| salt2_lo5q | fluid_temperature | K | 2 | 6.6095798 | 6.6095798 | 6.6498692 | 7.3404804 |
| salt4_hi10q | flow | kg/s | 1 | 0.0014794859 | 0.0014794859 | 0.0014794859 | 0.0014794859 |
| salt4_hi10q | fluid_temperature | K | 2 | 11.095863 | 11.095863 | 11.109289 | 11.641866 |
| salt4_lo10q | flow | kg/s | 1 | 0.00070947996 | 0.00070947996 | 0.00070947996 | 0.00070947996 |
| salt4_lo10q | fluid_temperature | K | 2 | 6.3401569 | 6.3401569 | 6.3653244 | 6.9056352 |

## Producer objective and unavailable information

The producer training score is 0.1570943389341795; the producer final-test objective is 0.6708365449934318. Both remain dimensionless producer outputs, shown separately from the native-unit tables. The score source averages normalized MSE by case within each available family and then averages families. No objective was recomputed here.

PrimaryFIT has no stored physical residual rows, so its training bias/MAE/RMSE/max-absolute error are unavailable. No unscaling, inferred residuals or substitution from the final tests was used. Wall temperature, pressure loss and local heat are unavailable; `complete_five_family_assessment=false`. This is not overall five-family accuracy. Held-nominal Salt1 remains domain-rejected and unscored.

The four nominal development cases and earlier Salt3 conditioning make this a retrospective robustness assessment, not blind generalization, physical uncertainty, native full h/e equivalence or general CFD reproduction. The original frozen-prediction/test-response ordering and `no_test_refit=true` are preserved.

## Row support limits

- CFDpointprobe vs nativeuniform1D temperature at published rounded coordinates; <=0.5micrometre locationrounding. PM10stationarity released but same-QoI mesh uncertainty missing. Not same operator/window as PM5reconstructedraycore target.
- Conditional physicalstation association from TP landmark at source spanend/start and retained samecaseprobe coordinate. Ray/core reconstruction differs from CFDpointprobe and nativeuniform1D. Source snapshot10275s(lo5q)/9780s(hi5q); do not call samewindow PM10 or matchfullprofile/materialinterface. Exact native point does not certify identical source wall/material geometry.
- Historical released terminal CFD scalar flow vs native conserved mass; native mass gate mandatory. Time windows differ from current nominal instant catalogs; same-QoI mesh uncertainty missing, not zero.

## Reproduce and use the exports

The owning script is [summarize_assessment.py](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/models/assessment_metrics_01/summarize_assessment.py).
`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/models/assessment_metrics_01/summarize_assessment.py`

[Family CSV](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/assessment_metrics_01/family_metrics.csv)
`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/assessment_metrics_01/family_metrics.csv`

[Per-case CSV](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/assessment_metrics_01/case_family_metrics.csv)
`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/assessment_metrics_01/case_family_metrics.csv`

[All18 stored residual rows, support and operator limits](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/assessment_metrics_01/assessed_residual_rows.csv)
`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/assessment_metrics_01/assessed_residual_rows.csv`

[Summary JSON](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/assessment_metrics_01/SUMMARY.json)
`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/assessment_metrics_01/SUMMARY.json`

Absolute case/input routes:

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/19a226d6845f3a7796209f44/actual/CASE_RECORD.md`
`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/19a226d6845f3a7796209f44/actual/input.i`

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/36e55e0de3001ffae0e4abf0/actual/CASE_RECORD.md`
`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/36e55e0de3001ffae0e4abf0/actual/input.i`

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/fef4f43e7748d133746b2ab0/actual/CASE_RECORD.md`
`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/fef4f43e7748d133746b2ab0/actual/input.i`

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/f92e28a75606c7891d336c9a/actual/CASE_RECORD.md`
`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/f92e28a75606c7891d336c9a/actual/input.i`

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/daac06df96c69b274537401a/actual/CASE_RECORD.md`
`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/daac06df96c69b274537401a/actual/input.i`

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/3305951d327f1513ef6581f2/actual/CASE_RECORD.md`
`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/legacy_domain_recovery_study_02/evaluations/3305951d327f1513ef6581f2/actual/input.i`
