# Native global-model accounting

The accounting question is where the retained native model sends the prescribed heating under each case’s supplied cooler duty and ambient conditions. These are computational reduced-model records for four calibrated training cases and six previously exposed retrospective cases; they do not establish blind prediction or experimental validation.

Read the complete case tables below before using the ledger preview. They define the model, closures, topology and dimensions, material laws and range, prescribed boundaries and source allocation, fixed and estimated parameters, initialization, mesh, solver controls, original gates and observation limits for all ten actual cases.

[All ten actual case/model/input tables and execution references](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-17_OPS-TRANS-003_durable_agent_team/author_requests/2026-12-17_sam_cfd_validation_paper/operations/native_global_ledgers_v1/CASE_CONTEXT.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-17_OPS-TRANS-003_durable_agent_team/author_requests/2026-12-17_sam_cfd_validation_paper/operations/native_global_ledgers_v1/CASE_CONTEXT.md`

[Owning primary case/model/input archive](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/CASE_AND_INPUTS.md)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-11_SAM-CFD-TRAIN-010_multiday_optimization/model_exports/2026/12/14/terminal_winners_01/CASE_AND_INPUTS.md`

The case tables preserve their original preparation definitions. Actual deck hashes, saved command references and accepted completions establish what ran; preserved preparation headers are not execution evidence. The model is steady: output-event labels are not a simulated one-second transient, and recorded wall time is an execution cost rather than physical time.

The primary model solves pressure, axial velocity and fluid/layered-wall temperatures in a closed one-dimensional loop with radial wall conduction, bulk-film exchange, exterior convection and radiation. Its source-declared heating and cooler removal constrain total steady modeled ambient rejection. A conditional partition can explain the model’s heat paths, while agreement of that constrained total cannot independently assess cooler capacity or total heat-loss prediction.

Every thermal field below is in watts (W). Specified solid generation is an input; the signed cooler source is negative for removal. Solid exterior and direct-cap outputs use outward rejection, while positive wall-to-fluid exchange transfers heat internally into the fluid.

| Original global field [W] | Source meaning and accounting role |
|---|---|
| `specified_solid_power_W` | Total specified solid-generation input, W. |
| `specified_cooler_W` | Total specified signed fluid cooler source, W; removal negative. |
| `exterior_heat_W` | GLOBAL: total modeled ambient rejection, solid exterior plus direct-cap paths, W. This differs from SECTION exterior_heat_W, which denotes solid exterior only. |
| `solid_exterior_heat_W` | Global solid exterior convection+radiation transfer only, W; excludes direct caps. |
| `direct_endcap_heat_out_W` | Global grouped cap transfer, W; already included in GLOBAL exterior_heat_W. |
| `wall_to_fluid_W` | Global internal modeled wall-to-fluid exchange, W; not an additional ambient loss. |
| `global_reduced_thermal_residual_W` | Original source+signedcooler−solidexterior−directcap diagnostic, W; copied, not recalculated. |
| `solid_total_residual_W` | Original source−solidexterior−walltofluid reduced diagnostic, W. |
| `fluid_reduced_sensible_total_residual_W` | Original walltofluid+signedcooler−directcap reduced sensible diagnostic, W. |
| `max_section_solid_residual_W` | Producer recorded maximum absolute section solid residual, W; no maximum recalculated here. |

GLOBAL exterior_heat_W already includes the direct-cap paths; adding direct_endcap_heat_out_W to that global field counts them twice. The companion SECTION exterior_heat_W denotes solid exterior transfer only and excludes caps. Internal wall-to-fluid exchange must not be counted as a second ambient loss; it cancels between the connected model solid and fluid ledgers.

The global, solid and fluid reduced residuals are copied producer diagnostics, not newly calculated balances. They share the same inputs and internal exchanges and are algebraically related, so they are not three independent physical tests. The recorded section maximum is also copied; this task evaluates no new maximum, sum, residual, fraction, error or grade.

Original numerical gate flags and the false CFD-match and physical-validation flags remain unchanged for each case. Receiving a scalar discrepancy elsewhere does not upgrade those flags. Physical32 CFD assignments, a complete enthalpy/work/storage ledger and a paired CFD local heat/pressure comparison remain explicit NULLs with reasons.

Companion section pressures are in pascals (Pa) and follow each original native component coordinate. Static pressure drop means pressure at the component start minus pressure at its end, and it can contain gravity and acceleration as well as resistance. Static pressure, hydrostatically corrected p_rgh, total pressure, traction force, work and irreversible loss are distinct quantities.

| Companion native pressure field [Pa] | Original definition |
|---|---|
| `pressure_drop_Pa` | Producer static p(start)-p(end) along the native component coordinate; not irreversible friction loss. |
| `gravity_along_flow_Pa` | Producer signed integrated gravity contribution along the native component coordinate. |
| `selected_effective_wall_pressure_Pa` | Producer selected effective distributed wall-resistance diagnostic; not a qualified CFD form-loss distribution. |
| `advective_pressure_Pa` | Producer signed acceleration contribution; variable-density form is not generally an endpoint dynamic-pressure difference. |
| `equation_residual_Pa` | Producer static/gravity/wall/acceleration reconstructed remainder; not native assembled weak residual or a new convergence gate. |

The selected wall-demand and signed gravity/acceleration terms are model diagnostics. The reconstructed pressure remainder is not the assembled native weak residual, a new convergence gate or a qualified CFD irreversible-loss measurement. A globally specified loss coefficient has no unique local allocation unless the owning source defines it; no arbitrary distribution over corners or sections is introduced here.

The separate section-table owner reports the320 native component rows; this task copies only ten global case ledgers. Four grouped cap sinks do not resolve seven independent cap predictions, and the eleven folded side-wall paths must not be counted again. Legacy CFD group diagnostics retain their own cases, supports and operators and are not substituted for these terminal native ledgers.

The following two rows preview the copied CSV only after the case and accounting definitions above. They retain the source’s literal serialized values and are not rounded into new results or used for a derived comparison. Ten actual case records have thirty archive lane views; those views are not thirty independent simulations.

[Ten global rows with exact source pointers and preserved flags (CSV)](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-17_OPS-TRANS-003_durable_agent_team/author_requests/2026-12-17_sam_cfd_validation_paper/operations/native_global_ledgers_v1/GLOBAL_MODEL_LEDGERS.csv)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-17_OPS-TRANS-003_durable_agent_team/author_requests/2026-12-17_sam_cfd_validation_paper/operations/native_global_ledgers_v1/GLOBAL_MODEL_LEDGERS.csv`

| Case | Global ambient rejection [W], caps included | Solid exterior only [W] | Direct caps [W], included above |
|---|---:|---:|---:|
| salt_1 | 133.69841144667004 | 120.66804359458352 | 13.0303678520865 |
| salt_3 | 183.73318255475277 | 166.42101514913662 | 17.31216740561616 |


[Case-first copied records and source hashes (JSON)](/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-17_OPS-TRANS-003_durable_agent_team/author_requests/2026-12-17_sam_cfd_validation_paper/operations/native_global_ledgers_v1/GLOBAL_MODEL_LEDGERS.json)

`/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-17_OPS-TRANS-003_durable_agent_team/author_requests/2026-12-17_sam_cfd_validation_paper/operations/native_global_ledgers_v1/GLOBAL_MODEL_LEDGERS.json`

The global receiving source is pinned at SHA256 `279fd0599b92606a96d750a65512530219049fa17d9e613ae66174cfec87c974`; each JSON record retains `/cases/i/copied_native_global_values` and the original BALANCES source hash.

Run the command below from this directory to reproduce the literal copy, schema, path and equality checks. The producer reads only the three pinned receiving records and the named case documentation, and invokes no original parser, scorer, observer, native solver, property function, field reader or image viewer. This is bounded native accounting support, not completion of all PAPER003/004 heat and pressure comparisons.

```bash
python3.11 -B copy_ledgers.py
```

Inputs, parameters and outputs: the handoff selects the three exact receiving records; no numeric parameter override is accepted. Outputs are GLOBAL_MODEL_LEDGERS.json/.csv, CASE_CONTEXT.md, PREVIEW.md, COPY_CHECKS.json and COPY_RECEIPT.json. The final COMPLETION.json additionally binds this guide and its writing review.
