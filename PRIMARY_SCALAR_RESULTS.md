## Accepted primary scalar comparisons

### Actual model, inputs and observation support before results

Read the [full primary case/model/boundary/input tables](PRIMARY_CASE_AND_INPUTS.md), [original primary export case record](accepted/PRIMARY_CASE_AND_INPUTS.original.md), and [frozen observation contract](contracts/CASE_AND_OBSERVATIONS.md) before the discrepancies below. Each of search_00, search_01 and search_02 retains its own executed decks, commands, completions and accepted source ancestry. The preceding governing balances, assumed property laws and closure limits explain the model; the primary records control each actual case. Missing original CFD evolution controls and uncertainty remain explicit rather than being reconstructed.

The comparison uses specified heater powers, ambient conditions and supplied cooler removal. It solves steady circulation and fluid/wall temperatures under the retained fitted closures and original numerical gates. The new operation is saved-scalar postprocessing of already received simulations, not a new simulation, observer, interpolation or fit. Its processing duration is not the archived simulation cost. [RESULTS.json](accepted/actual_scalars/RESULTS.json) places full case and observation context before its metrics; [COMPLETION.json](accepted/actual_scalars/COMPLETION.json) records exact code/data/source bindings, and [MainSAM receiving](accepted/actual_scalars/MainSAM_RECEIVING.json) bounds the accepted reporting scope.

Ten actual case records yield thirty archive-lane case views, thirty-six unique original scalar pairs and one hundred eight labelled observation views. The accepted output contains one hundred two source-defined reporting groups. These are provenance/reporting counts, not numbers of independent experiments or native solver invocations. The shared six-case assessment is counted once through its accepted ancestry. The three primary labels and secondary legacy context remain distinct, even where accepted source reuse leads to repeated numbers.

The accepted completion and [MainSAM receiving/history records](accepted/actual_scalars/MainSAM_RECEIVING.json) control evaluation status; preparation labels in source snapshots remain historical text. Both reviewed receipt generations, including the [original reviewed completion](accepted/actual_scalars/ORIGINAL_REVIEWED_COMPLETION.json), are preserved additively with the immutable result. No original record is replaced, and no retry is needed for the closed receipt-history clarification.

### Meaning of the discrepancies and completeness

Discrepancy means SAM minus the original source-defined CFD reference: negative indicates underprediction and positive indicates overprediction. Mass-flow discrepancies use kg/s and temperature discrepancies use K. Flow bias is the signed mean, MAE the mean absolute discrepancy, RMSE the root mean square discrepancy and maximum the largest absolute discrepancy, under the frozen source-group weights. Unit flow weights are comparison-case weights, not uncertainty, duration, area or normalization weights. Maximum-case locations are copied from the result.

Temperature rows are individual admitted observation pairs. The displayed signed discrepancy is the accepted single-observation bias; no new pooled temperature statistic is formed. The earlier mixed-operator objectives/legacy pooled statistics remain separately labelled historical and are not replaced or extended by these source groups. All numbers below are transcribed from the immutable accepted result, rounded only to nine significant digits for display. Full precision, expected support IDs, missing reasons and source/operator/window identities remain in the result and exported tables. No subtraction, averaging, reweighting or other metric evaluation is performed by the paper exporter.

No arbitrary performance bands, uncertainty intervals or unsupported relative errors are introduced. Wall/heat/exterior/source-cooler/pressure quantities remain diagnostic and are not included in the new scalar metrics. Shares and full physical energy residuals remain withheld. Supplied cooler duty and the constrained net heat budget do not establish independent cooler capacity, total-loss prediction or physical validation.

### Flow source groups

Salt1’s training terminal-window mean is separate from the Salt2–4 instantaneous group. Each retrospective flow case remains its own comparison because common time-window equivalence is unresolved. These are the literal frozen source groups; none is created by pooling new operators. The required cases/supports and missing reasons accompany every reported group.
| ID | Original source group | Expected cases |
|---|---|---|
| F01 | flow_training_salt1_terminal_mean_7284_7884 | salt_1 |
| F02 | flow_training_salt234_instant_facezone | salt_2, salt_3, salt_4 |
| F03 | flow_testing_salt2_lo5q_source_window_unresolved | salt2_lo5q |
| F04 | flow_testing_salt2_hi5q_source_window_unresolved | salt2_hi5q |
| F05 | flow_testing_salt2_lo10q_source_window_unresolved | salt2_lo10q |
| F06 | flow_testing_salt2_hi10q_source_window_unresolved | salt2_hi10q |
| F07 | flow_testing_salt4_lo10q_source_window_unresolved | salt4_lo10q |
| F08 | flow_testing_salt4_hi10q_source_window_unresolved | salt4_hi10q |

#### search_00 flow: source-defined groups [kg/s]

| Group | Required cases | Missing | Bias | MAE | RMSE | Max absolute | Max case |
|---|---|---|---|---|---|---|---|
| F01 | salt_1 | none | -0.000289388914 | 0.000289388914 | 0.000289388914 | 0.000289388914 | salt_1 |
| F02 | salt_2, salt_3, salt_4 | none | 0.000874872571 | 0.000874872571 | 0.000902320136 | 0.00116508307 | salt_4 |
| F03 | salt2_lo5q | none | 0.000348561361 | 0.000348561361 | 0.000348561361 | 0.000348561361 | salt2_lo5q |
| F04 | salt2_hi5q | none | 0.000941944823 | 0.000941944823 | 0.000941944823 | 0.000941944823 | salt2_hi5q |
| F05 | salt2_lo10q | none | 0.000277566912 | 0.000277566912 | 0.000277566912 | 0.000277566912 | salt2_lo10q |
| F06 | salt2_hi10q | none | 0.000895629597 | 0.000895629597 | 0.000895629597 | 0.000895629597 | salt2_hi10q |
| F07 | salt4_lo10q | none | 0.000709479961 | 0.000709479961 | 0.000709479961 | 0.000709479961 | salt4_lo10q |
| F08 | salt4_hi10q | none | 0.00147948593 | 0.00147948593 | 0.00147948593 | 0.00147948593 | salt4_hi10q |

#### search_01 flow: source-defined groups [kg/s]

| Group | Required cases | Missing | Bias | MAE | RMSE | Max absolute | Max case |
|---|---|---|---|---|---|---|---|
| F01 | salt_1 | none | -0.000289388914 | 0.000289388914 | 0.000289388914 | 0.000289388914 | salt_1 |
| F02 | salt_2, salt_3, salt_4 | none | 0.000874872571 | 0.000874872571 | 0.000902320136 | 0.00116508307 | salt_4 |
| F03 | salt2_lo5q | none | 0.000348561361 | 0.000348561361 | 0.000348561361 | 0.000348561361 | salt2_lo5q |
| F04 | salt2_hi5q | none | 0.000941944823 | 0.000941944823 | 0.000941944823 | 0.000941944823 | salt2_hi5q |
| F05 | salt2_lo10q | none | 0.000277566912 | 0.000277566912 | 0.000277566912 | 0.000277566912 | salt2_lo10q |
| F06 | salt2_hi10q | none | 0.000895629597 | 0.000895629597 | 0.000895629597 | 0.000895629597 | salt2_hi10q |
| F07 | salt4_lo10q | none | 0.000709479961 | 0.000709479961 | 0.000709479961 | 0.000709479961 | salt4_lo10q |
| F08 | salt4_hi10q | none | 0.00147948593 | 0.00147948593 | 0.00147948593 | 0.00147948593 | salt4_hi10q |

#### search_02 flow: source-defined groups [kg/s]

| Group | Required cases | Missing | Bias | MAE | RMSE | Max absolute | Max case |
|---|---|---|---|---|---|---|---|
| F01 | salt_1 | none | -0.000289388914 | 0.000289388914 | 0.000289388914 | 0.000289388914 | salt_1 |
| F02 | salt_2, salt_3, salt_4 | none | 0.000874872571 | 0.000874872571 | 0.000902320136 | 0.00116508307 | salt_4 |
| F03 | salt2_lo5q | none | 0.000348561361 | 0.000348561361 | 0.000348561361 | 0.000348561361 | salt2_lo5q |
| F04 | salt2_hi5q | none | 0.000941944823 | 0.000941944823 | 0.000941944823 | 0.000941944823 | salt2_hi5q |
| F05 | salt2_lo10q | none | 0.000277566912 | 0.000277566912 | 0.000277566912 | 0.000277566912 | salt2_lo10q |
| F06 | salt2_hi10q | none | 0.000895629597 | 0.000895629597 | 0.000895629597 | 0.000895629597 | salt2_hi10q |
| F07 | salt4_lo10q | none | 0.000709479961 | 0.000709479961 | 0.000709479961 | 0.000709479961 | salt4_lo10q |
| F08 | salt4_hi10q | none | 0.00147948593 | 0.00147948593 | 0.00147948593 | 0.00147948593 | salt4_hi10q |

Repeated test rows are labelled views of the one accepted six-case execution, not three new tests. The single-case groups preserve their unresolved temporal support; the Salt2–4 group alone summarizes its admitted instantaneous training observations. Full source/group membership and maximum locations remain in [PRIMARY_FLOW_TABLE.json](data/PRIMARY_FLOW_TABLE.json).

### Individual temperature observation pairs

The original observations include transport-weighted temperatures, direct point-probe arithmetic means and reconstructed ray/core values. Their spatial support and temporal operation remain unchanged, as explained in the case/observation tables above. A native one-dimensional component temperature is not automatically an identical three-dimensional surface/profile observable. Pair IDs below are display labels in source order, not rankings; exact original observation IDs, coordinates/local position, reference operator/window and source pointers are in [PRIMARY_TEMPERATURE_TABLE.json](data/PRIMARY_TEMPERATURE_TABLE.json). Each label represents one expected support per lane, with its own missing reason, rather than a homogeneous pooled temperature sample.
| Pair ID | Case | Native component | Missing supports | search_00 deltaT [K] | search_01 deltaT [K] | search_02 deltaT [K] |
|---|---|---|---|---|---|---|
| T01 | salt_1 | pipe_00 | none | 2.50213385 | 2.50213385 | 2.50213385 |
| T02 | salt_1 | pipe_04 | none | 1.34086703 | 1.34086703 | 1.34086703 |
| T03 | salt_3 | pipe_17 | none | 5.28895297 | 5.28895297 | 5.28895297 |
| T04 | salt_3 | pipe_24 | none | 4.96154075 | 4.96154075 | 4.96154075 |
| T05 | salt_3 | pipe_10 | none | 4.84976104 | 4.84976104 | 4.84976104 |
| T06 | salt_3 | pipe_02_quartz | none | 4.5846448 | 4.5846448 | 4.5846448 |
| T07 | salt_2 | pipe_17 | none | 4.68689688 | 4.68689688 | 4.68689688 |
| T08 | salt_2 | pipe_24 | none | 4.36533737 | 4.36533737 | 4.36533737 |
| T09 | salt_2 | pipe_10 | none | 4.23920568 | 4.23920568 | 4.23920568 |
| T10 | salt_2 | pipe_02_quartz | none | 4.00537723 | 4.00537723 | 4.00537723 |
| T11 | salt_4 | pipe_17 | none | 5.55665276 | 5.55665276 | 5.55665276 |
| T12 | salt_4 | pipe_24 | none | 5.18752242 | 5.18752242 | 5.18752242 |
| T13 | salt_4 | pipe_10 | none | 5.09894124 | 5.09894124 | 5.09894124 |
| T14 | salt_4 | pipe_02_quartz | none | 4.76861565 | 4.76861565 | 4.76861565 |
| T15 | salt2_lo5q | pipe_00 | none | 7.34048037 | 7.34048037 | 7.34048037 |
| T16 | salt2_lo5q | pipe_04 | none | 5.87867915 | 5.87867915 | 5.87867915 |
| T17 | salt2_hi5q | pipe_00 | none | 12.8118591 | 12.8118591 | 12.8118591 |
| T18 | salt2_hi5q | pipe_04 | none | 11.2817326 | 11.2817326 | 11.2817326 |
| T19 | salt2_lo10q | pipe_00 | none | 6.77585643 | 6.77585643 | 6.77585643 |
| T20 | salt2_lo10q | pipe_04 | none | 5.46776392 | 5.46776392 | 5.46776392 |
| T21 | salt2_hi10q | pipe_00 | none | 11.464999 | 11.464999 | 11.464999 |
| T22 | salt2_hi10q | pipe_04 | none | 10.2434329 | 10.2434329 | 10.2434329 |
| T23 | salt4_lo10q | pipe_00 | none | 6.90563521 | 6.90563521 | 6.90563521 |
| T24 | salt4_lo10q | pipe_04 | none | 5.7746785 | 5.7746785 | 5.7746785 |
| T25 | salt4_hi10q | pipe_00 | none | 11.6418663 | 11.6418663 | 11.6418663 |
| T26 | salt4_hi10q | pipe_04 | none | 10.5498595 | 10.5498595 | 10.5498595 |

The table reports local, source-defined discrepancies rather than an overall thermal accuracy grade. Positive and negative values retain their sign, and no new cross-observation mean, RMSE, percentage or uncertainty band is inferred. Any repeated values are justified only by the accepted receiver/source ancestry preserved with each view. Local support, averaging and property/closure limitations remain part of interpretation.

### What the accepted scalar comparison establishes

These accepted saved-data calculations make the source-defined flow groups and individual temperature discrepancies available for all ten cases under the three primary labels. They do not assess independent cooler performance, wall/heat/pressure fidelity or experimental physical validity. Full path/pressure/wall-profile assessment remains open under its own evidence gates. Historical mixed objectives remain at their issued sources: the new result explicitly leaves their replacement unavailable. The secondary legacy results below remain historical context, not new primary pooled temperature scores.
