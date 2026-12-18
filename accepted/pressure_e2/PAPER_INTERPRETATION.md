# Conditional two-cut static-pressure interpretation

The engineering question is whether the existing reduced native model and a separately archived CFD snapshot yield different static-pressure differences at the selected right-middle cuts. These are computational results under prescribed case inputs. The native model has32 fluid sections and28 coupled cylindrical walls, pressure/velocity/fluid-and-wall-temperature unknowns, gravity/acceleration/friction and reduced thermal coupling. It uses fixed historically calibrated coefficients and supplied heating, cooler duty and ambient conditions. The cooler duty is an input, not a predicted cooling capacity. Four rows are training cases; six are previously exposed retrospective cases, assessed once through the shared six-case record. Thirty archive views do not create thirty independent native cases.

Read the complete equations/closures, geometry, material laws, per-case boundary/initial/source conditions, as-run inputs/CLI/completion and archived source/snapshot definitions before using the values:

[Full case/model/BC/input and archived-reference context](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-17_OPS-TRANS-003_durable_agent_team/author_requests/2026-12-17_sam_cfd_validation_paper/operations/pressure_execution_02/interpretation_01/CASE_CONTEXT.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-17_OPS-TRANS-003_durable_agent_team/author_requests/2026-12-17_sam_cfd_validation_paper/operations/pressure_execution_02/interpretation_01/CASE_CONTEXT.md`

The native observation is original axial P1 static pressure at the two reviewed pipe17 cuts. The archived observation uses pressure-area moments and each positive own-port area at the original ordered owner/peer sides. Both within-model quantities use upper minus lower pressure in Pa. The signed discrepancy column is the issued native difference minus the issued archived-reference difference. This table transcribes the accepted result; no subtraction, operator replay, averaging, resumming or new statistic was performed for this report.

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

Each `/cases/i` pointer identifies the same row in the accepted result. COPIED_RESULTS.json records the three exact field pointers and original numeric tokens for every row:

[COPIED_RESULTS.json](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-17_OPS-TRANS-003_durable_agent_team/author_requests/2026-12-17_sam_cfd_validation_paper/operations/pressure_execution_02/interpretation_01/COPIED_RESULTS.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-17_OPS-TRANS-003_durable_agent_team/author_requests/2026-12-17_sam_cfd_validation_paper/operations/pressure_execution_02/interpretation_01/COPIED_RESULTS.json`

[Accepted issued result](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-17_OPS-TRANS-003_durable_agent_team/author_requests/2026-12-17_sam_cfd_validation_paper/operations/primary_pressure_observer_v6_typed_controls/runtime_outputs/paper004-primary-pressure-v6-20261218-01/RESULT.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-17_OPS-TRANS-003_durable_agent_team/author_requests/2026-12-17_sam_cfd_validation_paper/operations/primary_pressure_observer_v6_typed_controls/runtime_outputs/paper004-primary-pressure-v6-20261218-01/RESULT.json`

SHA256 `088870d58c7a923b72b5bc812c09f13d04270d50242f6b93aed584ae8435b78d`. The byte-identical local copy is retained as ACCEPTED_RESULT_BYTES.json.

The issued native and archived within-model differences in the table are negative under the specified upper-minus-lower convention. Salt1's issued signed discrepancy is negative; the other displayed signed discrepancies are positive. These signs describe the direction of the conditional disagreement at the selected cuts. They supply no acceptance threshold or physical performance grade. A signed discrepancy here is not an identified irreversible pressure loss or a friction correction.

The reference remains a distinct archived snapshot, not evidence of current-primary CFD equivalence. Own unequal areas and volumes are retained, and instantaneous archived sampling does not establish common steady/time/storage support. Within-model datum cancellation does not establish common absolute datum. Static pressure includes gravity and acceleration; this artifact supplies no decomposition that assigns the displayed disagreement to friction, geometry or a closure. The observer's declared Pa units do not independently qualify the native pressure build or physical applicability. Salt3 retains its historical code version and typed NULL direct case-binding/mesh commitments.

The independent review accepts the exact copied artifact and record linkage with limits; it does not establish independently recomputed numerical accuracy, an uncertainty band, physical validation, full32 mapping, complete enthalpy/work/storage equivalence or irreversible loss. Ratios, percentages, scores and grades remain NULL. No fitting or new target was introduced. This bounded interpretation leaves PAPER004 OPEN and wall strict HOLD unchanged, with policy/cause NULL and no retry.

The successful e2 attempt and be3e release are consumed and its allowance is closed. The earlier e1 control-type failure and all issued receipts remain preserved. This copy/reporting task opens no underlying native profile, CFD payload, raw field or log and grants no new runtime authority. Existing writer alone may integrate this note with the full case context.
