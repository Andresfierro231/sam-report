# Fixed master forms and retained SAM: four training cases and six test cases

This comparison evaluates already-computed, fixed model outputs on the same declared flow and fluid-temperature observations. It does not refit a parameter, choose a model from test responses, or replace the retained SAM model. The later finite optimization campaign has since completed; its record is separate from these fixed comparison tables.

## Actual models, boundaries and inputs

[Master equations, closure choices and model-form definitions](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/master_form_equation_comparison_01/REPORT.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/master_form_equation_comparison_01/REPORT.md`

[Actual geometry, material laws and boundary/input tables for the later reference cases](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/master_form_equation_comparison_01/MODEL_AND_INPUTS_FIXED17.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/master_form_equation_comparison_01/MODEL_AND_INPUTS_FIXED17.md`

[Retained native SAM and CFD model, boundary and input records](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/final_ten_case_heat_comparison_01/CASE_AND_INPUTS.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/final_ten_case_heat_comparison_01/CASE_AND_INPUTS.md`

[All 230 actual case configurations, requests, inputs and execution records](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/comparison/master_native_all10_01/actual_01/CASE_INPUT_INDEX.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/comparison/master_native_all10_01/actual_01/CASE_INPUT_INDEX.json`

| Model or comparison feature | Actual interpretation |
|---|---|
| Master models | Eleven fixed configurations, each with historical-source and known-duty-response boundaries. They are retained Python reduced-model replays, not eleven new SAM deck families. |
| Native SAM | One retained coupled cylindrical-pipe-wall model, with fixed fitted cap and hydraulic multipliers, evaluated in the known-duty lane only. It is not a new optimizer winner. |
| Geometry and ambient conditions | Each executed configuration retains its own dimensions, insulation, material laws and ambient operator. These differ between models; equal observation definitions do not make the physical problems identical. |
| Cooler input | Known-duty cases impose configured cooler removal. Solved flow and temperature response under that input is not independent prediction of air-side cooling. |
| Training conditions | Four nominal Salt1–Salt4 cases. The common comparison uses four flow observations and five temperature observations in total. |
| Retrospective test conditions | Six variants: Salt2 ±5% and ±10%, Salt4 ±10%. Main heating and cooler removal change together; the 37 W test heater stays fixed. Six flow and twelve temperature observations are retained. |
| Numerical acceptance | Each original case retains its process, reduced conservation and source requirements. A missing or rejected case remains unavailable; it is never zero error. |
| Evidence limit | Different development histories, geometry, boundary operators and retrospective exposure prevent a controlled optimizer-superiority or blind physical-validation claim. |

“Historical-source” names a boundary lane; it does not certify the complete historical solver revision. A bounded source recovery matched three selected contract scripts and the original common builder, but did not qualify the complete original engine, helper and configuration tree. These tables describe the retained replay inputs and outputs, not a verified reproduction of every numerical result in the master's thesis. The exact source limits are recorded in the [historical-source recovery note](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/coordination/master_historical_source_locator_01/RECOVERY_NOTE.json).

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/coordination/master_historical_source_locator_01/RECOVERY_NOTE.json`

## What the errors measure

The observation policy extends a one-dimensional bulk state uniformly over its declared cross-section. This is a comparison approximation, not proof that bulk, core, flux-weighted and time-averaged temperatures are equal. Nominal Salt1 uses its declared physical point observations; nominal Salt2–Salt4 use the supported left-test-section transport-temperature observation. The other nine nominal temperature rows remain unsupported for this common master–native comparison and are not used to rank the models here. This does not remove rows from the separately declared native 18-row training objective.

The ±5% temperature references retain the processed adjacent-span ray/core reconstruction label. The ±10% references retain the original point-probe 301-sample, 300 s means and per-case windows. A steady one-dimensional state is compared conditionally with those references; it is not a recreated transient average.

For observation $i$, let $y_i$ be the frozen reference and $\widehat y_i$ the model prediction, in kg/s for mass flow or K for temperature. Let $s_i$ be its normalization scale in the same units. The normalized error is

$$e_i=(\widehat y_i-y_i)/s_i.$$

Flow uses $s_i=\max(|y_i|,10^{-6}\ \mathrm{kg/s})$. Temperature uses the previously fixed nominal-parent engineering range, not a fitted uncertainty or the current prediction span. These ranges are Salt1 10.082915730769287 K, Salt2 8.97046438461524 K, Salt3 8.132970423076927 K and Salt4 6.627807038461583 K.

For each family $f$ and required case $c$, $n_{fc}$ is its observation count and $N_c$ is the required case count (four training or six testing). The reported dimensionless objective is

$$J=\frac12\sum_{f\in\{\mathrm{flow},T\}}\frac1{N_c}\sum_c\frac1{n_{fc}}\sum_{i\in(f,c)} e_i^2.$$

Both families and every required case must be present for a group objective. Physical-unit root-mean-square errors below are the original scorer’s row-wise RMSE; the objective instead balances cases within each family. Neither is a physical uncertainty estimate. The retained native model is rescored on these same observations for comparison; its original 18-row training objective remains distinct from this common-observable comparison. The completed search does not change these issued tables.

## Complete and incomplete cohorts

All 220 master slots and ten native cases are retained. The accepted comparison observed 225 cases and preserved five unavailable outcomes. Of 46 model/lane/split groups, 43 have complete scores; three Localized-1.10 groups have NULL aggregates. Its historical-source test cohort has four of six cases; known-duty training has three of four and testing four of six. Available case errors remain in the detailed CSV, but no reduced-denominator group objective is manufactured.

All five unavailable cases belong to Localized-1.10. These are original worker classifications, not new solver diagnoses:

| Boundary lane | Case | Original recorded outcome |
|---|---|---|
| known-duty-response | nominal Salt2 | Owned process or cost hold; no accepted observation |
| known-duty-response | Salt2 −5% | Owned process or cost hold; no accepted observation |
| historical-source | Salt2 −10% | Owned process or cost hold; no accepted observation |
| historical-source | Salt4 +10% | Strict gate hold |
| known-duty-response | Salt4 +10% | Owned process or cost hold; no accepted observation |

The following tables retain model-name order, not error ranking. Historical-source and known-duty lanes are different boundary problems and must not be pooled.

## historical-source: training

| Model | Objective J | Flow RMSE [kg/s] | Temperature RMSE [K] | Cohort |
|---|---:|---:|---:|---|
| C5 | 6.7297197 | 0.0027419172 | 24.810863 | 4/4 |
| C6 | 1.0299134 | 0.0054066407 | 9.3342274 | 4/4 |
| Localized-0.60 | 0.2964428 | 0.0042547043 | 5.8252109 | 4/4 |
| Localized-1.10 | 0.1376571 | 0.00013277404 | 6.5375497 | 4/4 |
| P1 | 1.0769459 | 0.0060752758 | 9.4671816 | 4/4 |
| P2-0.60 | 0.86570563 | 0.0025902424 | 8.8649569 | 4/4 |
| P2-CFD | 0.75003157 | 0.00047996114 | 8.4233402 | 4/4 |
| P2-highR | 0.61690548 | 0.0021210768 | 7.8106436 | 4/4 |
| P2-unity | 0.67300341 | 0.001009211 | 8.0807064 | 4/4 |
| P3 | 210.32643 | 0.017546749 | 164.2137 | 4/4 |
| P4 | 211.45893 | 0.013955158 | 164.78194 | 4/4 |

## historical-source: testing

| Model | Objective J | Flow RMSE [kg/s] | Temperature RMSE [K] | Cohort |
|---|---:|---:|---:|---|
| C5 | 6.0900004 | 0.0014123309 | 26.677136 | 6/6 |
| C6 | 0.57592154 | 0.0053849836 | 7.3885154 | 6/6 |
| Localized-0.60 | 0.12080871 | 0.0042864213 | 3.0427159 | 6/6 |
| Localized-1.10 | NULL | NULL | NULL | 4/6; incomplete, no aggregate |
| P1 | 0.61590137 | 0.0061206216 | 7.5425818 | 6/6 |
| P2-0.60 | 0.43600727 | 0.0025955152 | 6.6748184 | 6/6 |
| P2-CFD | 0.34509955 | 0.00047954712 | 5.9992264 | 6/6 |
| P2-highR | 0.25256571 | 0.0022287346 | 4.9542341 | 6/6 |
| P2-unity | 0.28947823 | 0.0011013663 | 5.4351014 | 6/6 |
| P3 | 231.84555 | 0.017533218 | 168.47564 | 6/6 |
| P4 | 233.09861 | 0.013933547 | 169.04119 | 6/6 |

## known-duty-response: training

| Model | Objective J | Flow RMSE [kg/s] | Temperature RMSE [K] | Cohort |
|---|---:|---:|---:|---|
| C5 | 43.473931 | 0.0013679799 | 68.707281 | 4/4 |
| C6 | 29.335541 | 0.0012484359 | 58.18062 | 4/4 |
| Localized-0.60 | 30.837514 | 0.00036373771 | 59.823836 | 4/4 |
| Localized-1.10 | NULL | NULL | NULL | 3/4; incomplete, no aggregate |
| NATIVE_LEGACY_FROZEN | 0.13563387 | 0.00079471549 | 3.6840279 | 4/4 |
| P1 | 29.346784 | 0.0012874036 | 58.17021 | 4/4 |
| P2-0.60 | 28.103749 | 0.0018832039 | 56.772491 | 4/4 |
| P2-CFD | 27.199409 | 0.0035317723 | 55.728131 | 4/4 |
| P2-highR | 25.739325 | 0.0055304078 | 53.989424 | 4/4 |
| P2-unity | 26.42512 | 0.0046772734 | 54.813532 | 4/4 |
| P3 | 58.640927 | 0.016350138 | 84.834029 | 4/4 |
| P4 | 59.060936 | 0.012343113 | 85.379484 | 4/4 |

## known-duty-response: testing

| Model | Objective J | Flow RMSE [kg/s] | Temperature RMSE [K] | Cohort |
|---|---:|---:|---:|---|
| C5 | 43.854467 | 0.0015461198 | 72.236839 | 6/6 |
| C6 | 27.868075 | 0.0013537281 | 57.524251 | 6/6 |
| Localized-0.60 | 29.33296 | 0.00034816084 | 59.129845 | 6/6 |
| Localized-1.10 | NULL | NULL | NULL | 4/6; incomplete, no aggregate |
| NATIVE_LEGACY_FROZEN | 0.67083654 | 0.00087370774 | 9.2191505 | 6/6 |
| P1 | 27.885916 | 0.0014081521 | 57.532179 | 6/6 |
| P2-0.60 | 26.650964 | 0.0017955184 | 56.186539 | 6/6 |
| P2-CFD | 25.751172 | 0.0035120102 | 55.170045 | 6/6 |
| P2-highR | 24.302363 | 0.0055856405 | 53.482968 | 6/6 |
| P2-unity | 24.982262 | 0.0047008338 | 54.281704 | 6/6 |
| P3 | 69.605082 | 0.016573747 | 92.489756 | 6/6 |
| P4 | 70.119934 | 0.012553442 | 93.03217 | 6/6 |

## What the tables establish

For the retained native SAM model in the known-duty lane, the recorded temperature RMSE is 3.6840 K on the four nominal cases and 9.2192 K on the six retrospective cases. Flow RMSE is 0.00079472 kg/s and 0.00087371 kg/s, respectively. These errors leave substantial room for improvement; passing a conservation gate does not make the model accurate. The temperature observation operators also differ between the nominal and test groups, so this change does not isolate a pure extrapolation error.

The master models' errors depend strongly on their boundary lane. For example, Localized-0.60 has a recorded test temperature RMSE of 3.0427 K with historical-source cooling and 59.1298 K with known-duty response. Those are different boundary problems. The difference does not identify the cause or establish which model is physically superior. Geometry, ambient treatment, cooler conditioning and development history remain confounded in this comparison; a low flow error alone also does not demonstrate accurate temperature prediction.

The practical next step is to receive the queued SAM training searches, preserve their training-only winner selection, and evaluate their frozen models on the same declared test observations. This report supplies a common-observation baseline, not permission to tune against the six test responses. Local pressure-loss and heat-path work must continue alongside that assessment.

## Scope of the conclusion

The tables quantify conditional flow/temperature differences for fixed saved models. They do not establish a common local pressure-loss distribution, matched radial wall temperatures, complete heat-path equivalence, CFD stationarity, native enthalpy/internal-energy equivalence, or physical validation. The existing local-heat and right-middle diagnostics remain separate evidence. Native-only input checks and independent reduced conservation checks also remain distinct from prediction error.

[Original signed local-heat comparison and case explanation](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/final_ten_case_heat_comparison_01/REPORT.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/final_ten_case_heat_comparison_01/REPORT.md`

[Pressure-operator source contract and remaining reconstruction work](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/coordination/master_pressure_comparison_source_01/README.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/coordination/master_pressure_comparison_source_01/README.md`

[Canonical independent receiving of this comparison](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/review/master_native_all10_comparison_01/actual_01/RECEIPT.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/review/master_native_all10_comparison_01/actual_01/RECEIPT.json`

[Full machine-readable comparison, definitions and failure records](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/comparison/master_native_all10_01/actual_01/COMPARISON.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/comparison/master_native_all10_01/actual_01/COMPARISON.json`

No new solver, field extraction, property evaluation or score adoption was performed to publish this report. Tables and CSV values are copied from the accepted scorer outputs; this formatter does not recompute an objective or RMSE.

## Downloadable data

[Group summaries CSV; previewed in the four tables above](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/master_form_equation_comparison_01/ALL_TEN_SHARED_OBSERVABLE_SUMMARIES.csv)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/master_form_equation_comparison_01/ALL_TEN_SHARED_OBSERVABLE_SUMMARIES.csv`

[Individual observation errors CSV](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/master_form_equation_comparison_01/ALL_TEN_SHARED_OBSERVABLE_ERRORS.csv)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/master_form_equation_comparison_01/ALL_TEN_SHARED_OBSERVABLE_ERRORS.csv`

| Model / case | Observation | Units | Reference | Prediction | Signed error |
|---|---|---|---:|---:|---:|
| C5 / salt_2 | salt_2:mdot | kg/s | 0.013198272 | 0.014641911 | 0.0014436387 |
| C5 / salt_2 | salt_2:mdot_pipeleg_left_04_test_section:transport_T | K | 455.41986 | 426.3395 | -29.080362 |
| C5 / salt_3 | salt_3:mdot | kg/s | 0.014989451 | 0.016457091 | 0.0014676399 |
