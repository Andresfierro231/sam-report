<!-- FULL_PRESSURE_RECEIVED_20261214 -->
## Full pressure-path tables: received December 14

[Actual model forms, boundaries and input definitions](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/master_form_equation_comparison_01/MODEL_AND_INPUTS_FIXED17.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/master_form_equation_comparison_01/MODEL_AND_INPUTS_FIXED17.md`

[Current pressure tables: section, leg, buoyancy and unallocated global terms](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/master_form_equation_comparison_01/2026-12-14/full_pressure_coverage_01/revision_02/README.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/master_form_equation_comparison_01/2026-12-14/full_pressure_coverage_01/revision_02/README.md`

The full source-model matrix now accounts for 220 slots: 199 new saved-state reconstructions and 16 reused summaries, with five unavailable outcomes retained as NULL. The tables preserve each model's own cells and physical-parent sections. Signed buoyancy is separate from resistance; global bend, contraction and expansion terms remain unallocated. These are source-model diagnostics, not measured CFD irreversible losses or a new physical-validation result.

[Independent publication reception and evidence limits](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/review/2026/12/14/master_pressure_full_form_adapter_01/full_coverage_aggregation_source_01/actual_revision_02/RECEIPT.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/review/2026/12/14/master_pressure_full_form_adapter_01/full_coverage_aggregation_source_01/actual_revision_02/RECEIPT.json`

# Where the retained models place pressure terms

This report exposes existing one-dimensional hydraulic diagnostics. Sixteen master-model cases reproduce their saved loss and buoyancy totals exactly, and ten retained native SAM cases provide 32 component budgets each. The tables do not establish a common CFD irreversible-loss distribution or the native solver’s assembled momentum residual.

## Actual cases, models and inputs

[Master-model equations and source-defined forms](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/master_form_equation_comparison_01/REPORT.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/master_form_equation_comparison_01/REPORT.md`

[Actual fixed-seventeen geometry, properties, boundaries, controls and inputs](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/master_form_equation_comparison_01/MODEL_AND_INPUTS_FIXED17.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/master_form_equation_comparison_01/MODEL_AND_INPUTS_FIXED17.md`

[Native SAM and CFD actual case and input tables](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/final_ten_case_heat_comparison_01/CASE_AND_INPUTS.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/final_ten_case_heat_comparison_01/CASE_AND_INPUTS.md`

[Native ten-case executed input and custody index](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/receiving/native_pressure_budgets_01/actual_01/CASE_INPUT_INDEX.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/receiving/native_pressure_budgets_01/actual_01/CASE_INPUT_INDEX.json`

| Item | Actual scope |
|---|---|
| Master cohort | Six historical-source P1 variants, five known-duty P3 variants, and six Localized-1.10 cases. Sixteen have received states; one owned process−11 case remains NULL. This is a subset of the eleven-form, 220-slot comparison. |
| Native cohort | Four nominal and six retrospective variants of the retained SAM model, with 32 fluid sections: 28 coupled-pipe components and four one-dimensional fluid components. All declared extra junction K values are zero. |
| Fixed physics | Each executed model retains its own geometry, properties, boundary conditions, fitted/fixed multipliers and mesh. No heat or hydraulic coefficient was retuned. |
| Numerical meaning | The master reconstruction reuses exact source functions and original accumulation order, then checks zero-Pa identity with the accepted saved totals. Native values are copied from existing producer-bound compact outputs without another property evaluation. |
| Physical time and cost | No new transient horizon or model solve was run. These are saved-state/compact receiving operations; their wall times are not the original solver costs. |
| Reference limit | Historical-source is a boundary lane, not proof of complete original thesis-engine revision. The partial historical source-recovery limit in the flow/temperature comparison still applies. |

## Pressure quantities and signs

A static pressure difference can contain gravity and acceleration as well as resistance. It must not be relabeled friction loss. For the native diagnostics below, s is the original component coordinate [m], p is static pressure [Pa], rho is density [kg/m³], u is signed axial velocity [m/s], mu is dynamic viscosity [Pa·s], Dh is hydraulic diameter [m] and eta is the declared wall-friction multiplier. The original checker defines

$$\Delta p=p(0)-p(L),\qquad G=\int_0^L\rho\,(-9.81\,t_z)\,ds,\qquad W=\int_0^L\frac{32\eta\mu u}{D_h^2}\,ds,\qquad A=\int_0^L\rho u\frac{du}{ds}\,ds.$$

Here $t_z$ is the source component’s vertical direction cosine. The saved diagnostic residual is $R=\Delta p+G-W-A$ [Pa]. It is an independently reconstructed diagnostic, not the native weak momentum residual or a new convergence gate. With variable density, A is not generally an endpoint dynamic-pressure difference. Signs and the original saved integration rule are retained; this publication recalculates none of these integrals.

For master cell i, the original closure returns a distributed/developing pressure contribution bi [Pa]. Mi is the effective friction multiplier, alphaR the major-loss multiplier, and local/reset K are dimensionless. The recorded source terms are

$$L_i=\alpha_R(b_iM_i)+K_{i,\mathrm{local}}\frac{\rho_i v_i^2}{2}+K_{i,\mathrm{reset}}\frac{\rho_i v_i^2}{2}.$$

The global bend K and contraction/expansion terms use density at the unweighted mean cell temperature and the first main-pipe cell’s velocity. They have no unique source-defined corner allocation and stay in separate unallocated rows. The master buoyancy terms use g=9.80665 m/s² and original geometric vertical increments; the native diagnostic uses 9.81 m/s². These definitions are not silently equated.

[Exact master reconstruction equations, source ordering and identity requirements](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/coordination/master_pressure_comparison_source_01/saved_state_reconstruction_01/README.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/coordination/master_pressure_comparison_source_01/saved_state_reconstruction_01/README.md`

[Exact native diagnostic definitions, source fields and remaining operator limits](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/coordination/native_pressure_distribution_source_01/README.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/coordination/native_pressure_distribution_source_01/README.md`

## Received master summaries

The following values are literal accepted reconstruction outputs. A successful identity check reproduces the declared source model; it does not prove the friction law is physically correct. The original diagnostic-sidecar labels remain preserved, with limited hydraulic joining to the accepted cases. The Localized-1.10 known-duty Salt2 −5% process failure stays unevaluated.

| Model | Lane | Case | Loss total [Pa] | Buoyancy [Pa] | Main Reynolds number | Outcome |
|---|---|---|---:|---:|---:|---|
| P1 | historical-source | salt2_lo5q | 44.062656 | 44.062656 | 103.36469 | source-exact |
| P1 | historical-source | salt2_hi5q | 43.910328 | 43.910328 | 130.518 | source-exact |
| P1 | historical-source | salt2_lo10q | 44.201849 | 44.201849 | 90.986248 | source-exact |
| P1 | historical-source | salt2_hi10q | 43.890062 | 43.890062 | 145.24193 | source-exact |
| P1 | historical-source | salt4_lo10q | 43.978056 | 43.978056 | 157.61074 | source-exact |
| P1 | historical-source | salt4_hi10q | 44.429473 | 44.429473 | 245.25256 | source-exact |
| P3 | known-duty-response | salt2_hi5q | 35.33145 | 35.33145 | 499.64849 | source-exact |
| P3 | known-duty-response | salt2_lo10q | 33.667427 | 33.667427 | 393.4428 | source-exact |
| P3 | known-duty-response | salt2_hi10q | 35.888708 | 35.888708 | 535.97719 | source-exact |
| P3 | known-duty-response | salt4_lo10q | 36.089144 | 36.089144 | 579.76908 | source-exact |
| P3 | known-duty-response | salt4_hi10q | 38.943967 | 38.943967 | 771.31007 | source-exact |
| Localized-1.10 | known-duty-response | salt_3 | 87.650798 | 87.650798 | 38.82694 | source-exact |
| Localized-1.10 | known-duty-response | salt_4 | 85.82133 | 85.821331 | 53.269605 | source-exact |
| Localized-1.10 | historical-source | salt2_lo5q | 48.174158 | 48.174158 | 80.025979 | source-exact |
| Localized-1.10 | known-duty-response | salt2_lo5q | NULL | NULL | NULL | original process NULL |
| Localized-1.10 | historical-source | salt2_hi5q | 47.773047 | 47.773046 | 102.28921 | source-exact |
| Localized-1.10 | known-duty-response | salt2_hi5q | 89.446563 | 89.446563 | 32.357132 | source-exact |

[All seventeen summary rows CSV; previewed above](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/master_form_equation_comparison_01/MASTER_PRESSURE_SUMMARIES.csv)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/master_form_equation_comparison_01/MASTER_PRESSURE_SUMMARIES.csv`

[Every recorded cell/global loss term CSV](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/master_form_equation_comparison_01/MASTER_PRESSURE_TERMS.csv)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/master_form_equation_comparison_01/MASTER_PRESSURE_TERMS.csv`

The term file keeps cell names, physical-parent fractions, dimensions, state/property values and raw closure details. Global terms have no cell location. No missing case is filled with zero.

| Model / case | Term kind | Source cell | Contribution [Pa] |
|---|---|---|---:|
| P1 / salt2_lo5q | cell_distributed_developing | left_lower_vertical__s00 | 0.45412996 |
| P1 / salt2_lo5q | cell_local_fixed | left_lower_vertical__s00 | 0 |
| P1 / salt2_lo5q | cell_reset_development | left_lower_vertical__s00 | 0 |

| Term kind | Location | Meaning and units |
|---|---|---|
| cell_distributed_developing | Exact source cell and parent fraction | Already-scaled selected closure contribution [Pa] |
| cell_local_fixed / cell_reset_development | Exact source allocation only | Local/reset K contribution [Pa] |
| global_fixed_K / global_contraction / global_expansion | Unallocated | Global reference-state contribution [Pa]; no inferred bend position |

[Per-cell buoyancy terms CSV](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/master_form_equation_comparison_01/MASTER_BUOYANCY_TERMS.csv)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/master_form_equation_comparison_01/MASTER_BUOYANCY_TERMS.csv`

The buoyancy CSV contains case, model, lane, cell, signed buoyancy [Pa], density [kg/m³] and vertical increment [m]. It uses the same original cell order. A buoyancy contribution is a driving term, not a dissipative loss.

| Model / case | Source cell | Buoyancy [Pa] | Density [kg/m³] | Vertical increment [m] |
|---|---|---:|---:|---:|
| P1 / salt2_lo5q | left_lower_vertical__s00 | -350.50834 | 1962.5684 | 0.0182118 |
| P1 / salt2_lo5q | left_lower_vertical__s01 | -350.51829 | 1962.6241 | 0.0182118 |
| P1 / salt2_lo5q | left_lower_vertical__s02 | -350.52823 | 1962.6798 | 0.0182118 |

## Native nominal Salt2: all 32 components

Salt2 is shown as a fixed nominal reference, not selected for the smallest error. All ten cases remain in the CSV below. Component names are the actual input names; this table does not fit or translate them onto the master’s different parent geometry.

| Component | p0−pL [Pa] | Gravity G [Pa] | Selected wall W [Pa] | Acceleration A [Pa] | Diagnostic R [Pa] |
|---|---:|---:|---:|---:|---:|
| pipe_00 | 5854.3122 | -5849.1137 | 5.1986057 | -0.00011444759 | 1.612754e-05 |
| pipe_01 | 22.098105 | -22.078431 | 0.019673865 | 1.5338606e-12 | -1.1241783e-09 |
| pipe_02_fit_in | 600.02853 | -599.37346 | 0.65508514 | -1.7992418e-05 | 4.4585193e-07 |
| pipe_02_quartz | 3543.7881 | -3539.9093 | 3.8789029 | -0.00012130151 | 4.040707e-05 |
| pipe_02_fit_out | 600.13408 | -599.47554 | 0.65855997 | -1.7928558e-05 | 4.4536672e-07 |
| pipe_03 | 22.102468 | -22.082677 | 0.019791722 | -3.8000015e-12 | -1.6715675e-09 |
| pipe_04 | 6837.3758 | -6831.2351 | 6.1407568 | -0.00013238714 | 2.2233258e-05 |
| pipe_05 | 347.07178 | -346.62885 | 0.44302109 | -0.00010343128 | 1.2689476e-05 |
| pipe_06 | 1.8855154 | 0 | 1.8855551 | -3.9856494e-05 | 9.9246505e-08 |
| pipe_07 | -37.593982 | 37.777778 | 0.18379941 | -3.8758161e-06 | 1.9152932e-09 |
| pipe_08 | -799.07357 | 801.05892 | 1.9853999 | -4.2217066e-05 | -5.3549959e-06 |
| pipe_09 | -583.28027 | 584.73776 | 1.4577016 | -0.00021001634 | 5.6318742e-07 |
| pipe_10 | -1838.3517 | 1843.115 | 4.7647987 | -0.0013508687 | -0.00011990057 |
| pipe_11 | -584.52281 | 586.09419 | 1.5715935 | -0.00020903091 | -2.1639786e-06 |
| pipe_12 | -808.99076 | 811.17878 | 2.1880623 | -4.0329313e-05 | -1.2257113e-06 |
| pipe_13 | -37.68226 | 37.883272 | 0.20101585 | -3.7118508e-06 | -4.4451679e-10 |
| pipe_14 | 2.0663447 | 0 | 2.0663817 | -3.7118592e-05 | 1.0663811e-07 |
| pipe_15 | -347.23003 | 347.71898 | 0.48909141 | -0.0001222886 | -1.6520013e-05 |
| pipe_16 | -5387.2975 | 5392.6894 | 5.3919793 | -9.6356157e-05 | -1.6795739e-05 |
| pipe_17 | -6735.1843 | 6741.9608 | 6.7766215 | -0.00012027113 | -1.8078001e-05 |
| pipe_18 | -5388.9947 | 5394.4451 | 5.4505121 | -9.56545e-05 | -1.6642787e-05 |
| pipe_19 | -347.44132 | 347.941 | 0.49980572 | -0.00010136543 | -2.2980514e-05 |
| pipe_20 | 0.61537299 | 0 | 0.61538539 | -1.2407039e-05 | 1.1912005e-08 |
| pipe_21 | 1.5110384 | 0 | 1.5110641 | -2.5851373e-05 | 1.3427005e-07 |
| pipe_22 | 38.115301 | -37.907989 | 0.20731257 | -8.079273e-07 | 4.4921974e-10 |
| pipe_23 | 1551.2677 | -1547.0696 | 4.1971038 | 0.0010459737 | -9.8115709e-05 |
| pipe_24 | 1548.6224 | -1544.6346 | 3.9869323 | 0.0010495037 | -0.00021228979 |
| pipe_25 | 1538.0754 | -1534.3001 | 3.7745461 | 0.0010446446 | -0.0002602648 |
| pipe_26 | 37.907776 | -37.729581 | 0.17819312 | 1.2312385e-06 | -4.4601507e-10 |
| pipe_27 | 1.3198835 | 8.7180054e-15 | 1.3199123 | -2.9015131e-05 | 1.209285e-07 |
| pipe_28 | 0.51126021 | 0 | 0.51127389 | -1.3691371e-05 | 1.0315592e-08 |
| pipe_29 | 346.83333 | -346.39998 | 0.4334509 | -0.00010812631 | 3.4834135e-06 |

[All 320 native component rows CSV; five pressure fields in Pa](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/master_form_equation_comparison_01/NATIVE_PRESSURE_BUDGETS.csv)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/master_form_equation_comparison_01/NATIVE_PRESSURE_BUDGETS.csv`

## What can and cannot be compared

These files now show where each declared one-dimensional model puts its own hydraulic terms. They do not yet supply an error in common per-segment irreversible loss against CFD. The models have different geometry, boundary operators and states; globally lumped losses cannot be moved to corners simply to align a plot.

The existing native–CFD right-middle comparison is a separate static-pressure diagnostic on its declared support. CFD Cartesian pressure/viscous resultants are forces, not scalar losses; stored force sums cannot recover velocity–force work products. Gravity, acceleration, storage, pressure work and discrete balance remainders must be treated before a common irreversible-loss claim. No area rescaling, nearest-position fit or pressure-datum fitting is used here.

[Existing all-ten right-middle native/CFD conditional comparison](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/right_middle_conditional_comparison_01/REPORT.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/right_middle_conditional_comparison_01/REPORT.md`

[Independent master reconstruction receiving](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/review/master_pressure_reconstruction_01/actual_02/RECEIPT.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/review/master_pressure_reconstruction_01/actual_02/RECEIPT.json`

[Independent native compact receiving](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/review/native_pressure_budgets_01/actual_01/RECEIPT.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/review/native_pressure_budgets_01/actual_01/RECEIPT.json`

Earlier startup failures and the serialization-only identity hold are preserved in the run bundle. The source-defined serializer correction changes optional nonfinite diagnostic markers into the producer’s null representation; finite hydraulic states and exact pressure identities were not relaxed. This report copies accepted numbers and writes CSVs; it does not reevaluate properties, sum loss contributions, integrate fields, refit a model or change the optimizer.
