# Current publication clarification: parent-file hashing

The training replay decoded and scored only the four frozen accepted training responses. Its unchanged as-run script also physically read every immediate parent file with `read_bytes()` to hash those files before and after the replay. That preservation step included test-bearing JSON/CSV files. Consequently, the issued README's absolute statement that no test response was read must not be interpreted as physical zero-byte access.

The exact hash-only parent files are listed below using the already recorded `parent_files_unchanged` evidence from SOURCE_PINS.json. No parent rehash was performed for this clarification.

| Parent filename | Recorded unchanged SHA256 |
|---|---|
| `MATH_CONTROLS.json` | `83cfc5939db673af3528266360e2f1981e9c488acf7ff8f5c2070c810f6dc324` |
| `OUTPUT_MANIFEST.json` | `f34ef04429e7e934d6b91e4dc1955fc4c664899fc7ea8eb2c61b4b6db3ca9525` |
| `README.md` | `9e5013da208c6be2734d31b66e981711543a36fd8a6948b9cb057531663ab497` |
| `SOURCE_PINS.json` | `4c01112fd2938b2c7eb9883bfc56ab781ff1fc2e35117edf1c7058edacf72750` |
| `SUMMARY.json` | `38420dd87a154bfcab1f41ba87f799c00bd6dfdad4a22dbbcfad5d905c28070d` |
| `assessed_residual_rows.csv` | `70d4d3f99d1da2d4b7669d5423294586644521d7f2f7d399e658d53e90f09ffa` |
| `case_family_metrics.csv` | `81837e31b6553965d14bae12a2d26ecb13dea9160cc62d4d0b370d656d7ef0d5` |
| `family_metrics.csv` | `ba9a08a53b57c676028751207d2849c89877dd0a63a1171dea07267f12dfd4f7` |

Parent directory: `/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/assessment_metrics_01`

The preservation loop did not parse those parent JSON/CSV files, decode their test-response values, score test responses or use them to alter parameters. **Logical test-response decodes:0; test scorer calls:0; training scorer calls:1; refits:0.** The issued receipt's `test_response_reads=0` denotes logical response decoding/scoring, not physical absence of reads. Training-data-only scoring remains correct; neither the training reconstruction nor this clarification is blind validation.

The as-run replay script, math, outputs, issued receipt and README, and all eight parent files remain unchanged. The exact objective match and statistics are unaffected. This addendum is the current root-publication clarification and should accompany the issued package.

Structured clarification: [PROVENANCE_ADDENDUM.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/assessment_metrics_01/training_replay_01/PROVENANCE_ADDENDUM.json)
`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/reports/solver/2026/12/native_pbpipe_cfd_matching_audit/2026-12-08/ten_case_model_comparison/2026-12-11/assessment_metrics_01/training_replay_01/PROVENANCE_ADDENDUM.json`
