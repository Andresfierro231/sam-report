# Full master pressure receipt tables

## Actual models, assumptions and inputs

[Original pressure definitions and model limits](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/master_form_equation_comparison_01/PRESSURE_LOSS_DISTRIBUTIONS.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/master_form_equation_comparison_01/PRESSURE_LOSS_DISTRIBUTIONS.md`

[Source-defined model forms and cases](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/master_form_equation_comparison_01/REPORT.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/master_form_equation_comparison_01/REPORT.md`

[Exact per-case input, source and custody references](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/master_form_equation_comparison_01/2026-12-14/full_pressure_coverage_01/revision_02/CASE_INPUT_INDEX.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/master_form_equation_comparison_01/2026-12-14/full_pressure_coverage_01/revision_02/CASE_INPUT_INDEX.json`

| Case/model item | Meaning |
|---|---|
| Engineering question | Where each retained source model places its declared hydraulic contributions |
| State and model | Previously solved one-dimensional master model states; no new simulation |
| Geometry and discretization | Original source cells and physical parent sections, retained per actual input |
| Properties, boundaries and fixed/estimated parameters | Original model/lane/case configuration and source laws, unchanged and linked in the input index |
| Physical time and numerical controls | Original run controls and accepted or failed status in the linked case evidence; this operation only formats saved terms |
| Observation | Source loss and buoyancy terms in Pa, with original zero-tolerance identity acceptance |
| Limits | No native weak-residual, physical-validation or common CFD irreversible-loss equivalence claim |

The accepted saved-state cohort contains 220 model/lane/case slots: 215 source-exact reconstruction or received reuse rows and five preserved unavailable rows. The input index retains each actual configuration, case specification, source pins and independent chunk receiving references. No new solve, property evaluation or pressure reconstruction is performed by this publication. Pressure equations and sign conventions remain those in the linked original pressure report; this helper neither changes nor evaluates them.

## Tables and interpretation

Cell and source-parent tables sum already emitted terms in their original order. These are reporting aggregates, not a new hydraulic identity check; regrouping binary64 values can change the last rounding bit. The original source-total values are copied separately. Exact source parent names define the physical-section/leg grouping; no new anatomical mapping, native-section alignment or CFD alignment is inferred. Signed buoyancy stays separate from resistance. Global bend K, contraction and expansion remain unallocated.

| Table | Rows | Meaning |
|---|---:|---|
| MASTER_PRESSURE_SUMMARIES.csv | 220 | Literal emitted terms or summaries |
| MASTER_PRESSURE_TERMS.csv | 139965 | Literal emitted terms or summaries |
| MASTER_BUOYANCY_TERMS.csv | 46440 | Literal emitted terms or summaries |
| MASTER_SECTION_TERM_TOTALS.csv | 185760 | Reporting-only sum of emitted terms |
| MASTER_PARENT_SECTION_TERM_TOTALS.csv | 10320 | Reporting-only sum of emitted terms |
| MASTER_UNALLOCATED_GLOBAL_TERMS.csv | 645 | Literal emitted terms or summaries |

[MASTER_PRESSURE_SUMMARIES.csv](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/master_form_equation_comparison_01/2026-12-14/full_pressure_coverage_01/revision_02/MASTER_PRESSURE_SUMMARIES.csv)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/master_form_equation_comparison_01/2026-12-14/full_pressure_coverage_01/revision_02/MASTER_PRESSURE_SUMMARIES.csv`

[MASTER_PRESSURE_TERMS.csv](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/master_form_equation_comparison_01/2026-12-14/full_pressure_coverage_01/revision_02/MASTER_PRESSURE_TERMS.csv)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/master_form_equation_comparison_01/2026-12-14/full_pressure_coverage_01/revision_02/MASTER_PRESSURE_TERMS.csv`

[MASTER_BUOYANCY_TERMS.csv](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/master_form_equation_comparison_01/2026-12-14/full_pressure_coverage_01/revision_02/MASTER_BUOYANCY_TERMS.csv)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/master_form_equation_comparison_01/2026-12-14/full_pressure_coverage_01/revision_02/MASTER_BUOYANCY_TERMS.csv`

[MASTER_SECTION_TERM_TOTALS.csv](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/master_form_equation_comparison_01/2026-12-14/full_pressure_coverage_01/revision_02/MASTER_SECTION_TERM_TOTALS.csv)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/master_form_equation_comparison_01/2026-12-14/full_pressure_coverage_01/revision_02/MASTER_SECTION_TERM_TOTALS.csv`

[MASTER_PARENT_SECTION_TERM_TOTALS.csv](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/master_form_equation_comparison_01/2026-12-14/full_pressure_coverage_01/revision_02/MASTER_PARENT_SECTION_TERM_TOTALS.csv)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/master_form_equation_comparison_01/2026-12-14/full_pressure_coverage_01/revision_02/MASTER_PARENT_SECTION_TERM_TOTALS.csv`

[MASTER_UNALLOCATED_GLOBAL_TERMS.csv](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/master_form_equation_comparison_01/2026-12-14/full_pressure_coverage_01/revision_02/MASTER_UNALLOCATED_GLOBAL_TERMS.csv)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/master_form_equation_comparison_01/2026-12-14/full_pressure_coverage_01/revision_02/MASTER_UNALLOCATED_GLOBAL_TERMS.csv`

The following three rows preview the summary CSV; NULL remains an unavailable observation rather than a zero contribution.

| Model | Lane | Case | Loss [Pa] | Buoyancy [Pa] |
|---|---|---|---:|---:|
| P1 | historical-source | salt2_lo5q | 44.0626560772558 | 44.06265609163765 |
| P1 | historical-source | salt2_hi5q | 43.910328441094606 | 43.910328482879436 |
| P1 | historical-source | salt2_lo10q | 44.201849025508764 | 44.20184879769502 |

First-offline custody is not producer-time custody. Reused rows keep their prior received role. Five unavailable rows are NULL rather than zero. These source-model ledgers do not establish physical validity, a P6 alias, native assembled momentum residuals, or common CFD irreversible-loss equivalence.
