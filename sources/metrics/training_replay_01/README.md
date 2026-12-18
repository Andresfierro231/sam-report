# Reconstructed frozen-primary training residuals

This expansion answers how the four frozen nominal training cases compare with the original admitted training observations. It reuses the accepted reduced native PBPipe results; it does not refit or run a model. These are synthetic/reduced-model assessments against CFD references, not physical validation. Read the exact model, geometry/material/closure/boundary assumptions, executed inputs and numerical evidence for each case before the residual table:

| Case | Full original case/input record |
|---|---|
| salt_1 | [salt_1 full model/input/BC record](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/0338f423cd5b870cf0b627ec/actual/CASE_RECORD.md) |
| salt_3 | [salt_3 full model/input/BC record](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/97ac6bcb6f233ee499bb88e1/actual/CASE_RECORD.md) |
| salt_2 | [salt_2 full model/input/BC record](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/83d50f223d0efbe25c9447ed/actual/CASE_RECORD.md) |
| salt_4 | [salt_4 full model/input/BC record](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/ccb3a126b43f8e005ecfb3a5/actual/CASE_RECORD.md) |

Absolute case paths:

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/0338f423cd5b870cf0b627ec/actual/CASE_RECORD.md`

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/97ac6bcb6f233ee499bb88e1/actual/CASE_RECORD.md`

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/83d50f223d0efbe25c9447ed/actual/CASE_RECORD.md`

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-08_SAM-CFD-TRAIN-010_ten_case_comparison/execution/training_current_node_02_feasible/study/source_92846f65411d0bf2/evaluations/ccb3a126b43f8e005ecfb3a5/actual/CASE_RECORD.md`

## Scope and lineage

The exact original TRAINING_CONTRACT commitment is afe7d301…, frozen by MODEL_FREEZE5fc41762…. Its four cases are salt1–4 and its18 admitted target rows contain no test responses. The FIT_RESULT97c2a566… pins the unchanged original score_metrics.py665eb3db… and the selected beta/eta. Canonical bed44776… independently joins the same four accepted receipts and OBSERVABLES hashes. The replay used those exact compact OBSERVABLES only, not fields or new targets. Exact source/input commitments and first/late identities are in [SOURCE_PINS.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/assessment_metrics_01/training_replay_01/SOURCE_PINS.json)
`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/assessment_metrics_01/training_replay_01/SOURCE_PINS.json`.

The original scorer ran exactly once. It reproduced the stored weighted objective **0.15709433893417954 exactly**, with difference0 at binary64 precision. No acceptance threshold, source parameter, target, normalization scale or weight changed. This is a postfreeze reconstruction of residual rows, not recovery of producer-published residual rows. The original fit was development-exposed and budget-stopped; this result does not establish optimizer convergence or blind validation.

## Descriptive training errors

Residual means prediction minus reference. Bias is the signed mean; mean absolute error (MAE) and root mean square error (RMSE) describe magnitudes. Statistics retain separate family units and use the existing c57b7aef… `stats`/`grouped` functions via stdlib AST extraction, without rerunning its controls or main assessment. No overall RMSE combines kg/s and K.

| Family | Samples | Bias | MAE | RMSE | Maximum absolute error | Units |
|---|---:|---:|---:|---:|---:|---|
| Flow |4|0.000583807200|0.000728501657|0.000794715488|0.001165083070|kg/s|
| Fluid temperature |14|4.388317833|4.388317833|4.525723449|5.556652759|K|

Flow is native declared mass-flow support against the admitted CFD mass-flow reference. Fluid temperature uses the original explicit component-point/axial interpolation mapping. Reference operator differences (Salt1 terminal-window means versus other nominal instant references; point/facezone versus uniform1D temperature) remain in each row's operator limit. None is resolved by exact score agreement. Wall temperature, pressure loss and local heat have no admitted training rows: missing information is not zero error or five-family completion.

The weighted objective is distinct from these pooled descriptive errors. The original scorer averages squared normalized residuals within each case/family, then equally averages represented cases within a family, then equally averages available families. The frozen temperature scales are engineering weighting ranges, not uncertainty estimates; flow uses the original row scales. Full definitions are in [original-scorer output](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/assessment_metrics_01/training_replay_01/REPLAY_RESULT.json)
`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/assessment_metrics_01/training_replay_01/REPLAY_RESULT.json` and [summary](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/assessment_metrics_01/training_replay_01/SUMMARY.json)
`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/assessment_metrics_01/training_replay_01/SUMMARY.json`.

[Training residual CSV](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/assessment_metrics_01/training_replay_01/training_residual_rows.csv)
`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/assessment_metrics_01/training_replay_01/training_residual_rows.csv`

The table above previews its family statistics. Per-case/family statistics are in [case/family CSV](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/assessment_metrics_01/training_replay_01/case_family_metrics.csv)
`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/assessment_metrics_01/training_replay_01/case_family_metrics.csv`.

## Evidence limits and publication status

Root review is pending; this nested evidence does not replace the parent assessment files or their earlier narrower-scope trainingNULL record. Parent files were hashed before and after and remain byte-identical. The test no-refit barrier is unchanged: no test response, test metric or new held target was read. Historical four-case receipts omit the additional scientific_source_first_late_equal flag; it remainsNULL, not backfilled. Existing first-offline identities are not producer-time commitments. No fields, raw logs, scorer alternatives, fitting, model imports or native calls occurred.

The one-use reconstruction source is [replay_training.py](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/assessment_metrics_01/training_replay_01/replay_training.py)
`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/assessment_metrics_01/training_replay_01/replay_training.py`. It refuses to overwrite an existing result. Do not repeat the scorer to regenerate unchanged evidence.
