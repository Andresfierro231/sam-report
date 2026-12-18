## Issued native model heat and pressure accounting

### Case and source context before accounting values

Read the [complete native ledger case/model/input context](accepted/native_accounting/native_global_ledgers_v1/CASE_CONTEXT.md), [section context and original field definitions](accepted/native_accounting/native_sections_v1/README.md), and [primary executed case/input tables](PRIMARY_CASE_AND_INPUTS.md) before the values below. These records retain the original closures, geometry, properties, heating/cooling/ambient boundaries, initialization, steady mesh/solver controls, gates and exact execution sources for all ten cases. Original preparation headers remain historical; actual input/command/completion/receiving binds what ran.

The engineering question is where the retained native model places its heat and pressure contributions under those inputs. The [native accounting receiving](accepted/native_accounting/NATIVE_ACCOUNTING_RECEIVING.json) accepts literal issued accounting, not a new calculation, new score or matched CFD assessment. The complete package preserves 320 native component rows and ten original global ledgers, with source/cell hashes, equality checks, zeros, missing states and original flags. These counts are model accounting rows, not additional executions or independent tests. The accepted scalar comparisons above retain their separate flow/fluid-temperature scope.

The linked [bounded framing review](accepted/native_accounting/SAM_NATIVE_DIAGNOSTIC_FRAMING_REVIEW.json) covers explanatory portions of the source README and ACCOUNTING_GUIDE and reports no blocking finding within that documented read scope. Its remit excludes numerical equality checks, unread detailed case tables/scripts/cells, this publication revision and local CFD admission. The case/input routes, original flags and NULL pairing limits above remain controlling; matched PAPER003/004 comparisons remain open.

### Global exterior rejection includes cap heat

Thermal values below are watts. Specified solid power is an input, and signed supplied cooler power is negative for removal. GLOBAL exterior_heat_W already includes direct caps: it represents total modeled ambient rejection. SECTION exterior_heat_W instead denotes solid exterior transfer only, excluding caps. Adding cap heat to the GLOBAL exterior field would count it twice. Wall-to-fluid exchange is internal transfer, not another ambient loss. Seven physical cap surfaces remain four grouped model sinks; eleven folded sidewall paths already contribute through the reduced wall/exterior terms.

The first table copies prescribed powers and the issued GLOBAL ambient-rejection field. Values are the original serialized CSV cells; no sum, residual, share, ratio, maximum or grade is calculated or reformatted. Specified heating and signed cooler duty constrain steady total modeled rejection within the existing reduced balance gate, so matching that total is not independent heat-loss or cooler-capacity prediction.
| Case | Specified solid power [W] | Signed supplied cooler [W] | GLOBAL ambient rejection [W], caps included |
|---|---|---|---|
| salt_1 | 269.3 | -135.60317784657133 | 133.69841144667004 |
| salt_3 | 334.49999999999994 | -150.76963867346163 | 183.73318255475277 |
| salt_2 | 302.7 | -136.35073990558772 | 166.35195817339357 |
| salt_4 | 374.59999999999997 | -169.22681503750104 | 205.37577425779835 |
| salt2_lo5q | 289.4149999999999 | -129.5332029104 | 159.88455907314776 |
| salt2_hi5q | 315.985 | -143.16827690079998 | 172.81922565332746 |
| salt2_lo10q | 276.12999999999994 | -122.715665915 | 153.41665507218923 |
| salt2_hi10q | 329.26999999999987 | -149.98581389619997 | 179.28649594175548 |
| salt4_lo10q | 340.84 | -152.30413353359998 | 188.5386475550893 |
| salt4_hi10q | 408.36000000000104 | -186.14949654160006 | 222.21310724188925 |

The next table copies the separately recorded path terms. Its cap column is already included in the preceding GLOBAL total; its wall-to-fluid column is internal exchange. The columns are not instructions to add further removal to that total.
| Case | Solid exterior only [W] | Direct caps [W], included in GLOBAL | Internal wall-to-fluid [W] |
|---|---|---|---|
| salt_1 | 120.66804359458352 | 13.0303678520865 | 148.631958637465 |
| salt_3 | 166.42101514913662 | 17.31216740561616 | 168.07898553561952 |
| salt_2 | 150.68252203823056 | 15.669436135163023 | 152.01747809827089 |
| salt_4 | 185.9595755856696 | 19.41619867212875 | 188.64042534613517 |
| salt2_lo5q | 144.73919018778253 | 15.14536888536524 | 144.67580990617938 |
| salt2_hi5q | 156.6336818999119 | 16.18554375341558 | 159.35131829093604 |
| salt2_lo10q | 138.80386979529973 | 14.612785276889502 | 137.32613027111128 |
| salt2_hi10q | 162.59242341494667 | 16.69407252680881 | 166.67757683960352 |
| salt4_lo10q | 170.44182254139596 | 18.096825013693348 | 170.3981780109286 |
| salt4_hi10q | 201.52237730971723 | 20.69072993217203 | 206.8376244532098 |

All ten complete [global ledgers in JSON](accepted/native_accounting/native_global_ledgers_v1/GLOBAL_MODEL_LEDGERS.json) and [literal CSV](accepted/native_accounting/native_global_ledgers_v1/GLOBAL_MODEL_LEDGERS.csv) retain original reduced residuals, the producer-recorded section maximum, gate flags and source pointers. These are copied diagnostics; they are correlated accounting quantities, not independent physical conservation tests or full enthalpy/internal-energy/pressure-work/storage equivalence. Original CFD-match and physical-validation flags remain as issued, including false flags. Scalar receiving does not upgrade them.

### Component thermal and pressure fields

The full [section JSON](accepted/native_accounting/native_sections_v1/NATIVE_SECTION_TABLE.json) and [section CSV](accepted/native_accounting/native_sections_v1/NATIVE_SECTION_TABLE.csv) preserve every issued component row and its field states/cell provenance. Case and component keys locate records; no physical CFD match is inferred from their names. The [accounting guide](accepted/native_accounting/native_global_ledgers_v1/ACCOUNTING_GUIDE.md) defines original signs and units. The following preview is the first issued component record in source order, with its case identified before the values.

Case salt_1, native component pipe_00. Thermal fields are watts; section exterior excludes caps. A native zero can identify an absent modeled path and does not establish zero CFD transfer.

| Original SECTION field | Literal value [W] | Accounting meaning |
|---|---|---|
| sensible_advective_gain_W | -7.0766620523925825 | Issued fluid sensible-transport diagnostic. |
| solid_source_W | 0 | Specified solid generation in the component. |
| cooler_W | 0 | Signed supplied fluid cooling source. |
| exterior_heat_W | 7.076815584929096 | SECTION solid exterior only; direct caps excluded. |
| direct_endcap_heat_out_W | 0.0 | Grouped cap removal, separate at SECTION scope. |
| wall_to_fluid_W | -7.076815584740085 | Internal modeled wall-to-fluid exchange. |
| exterior_convection_W | 2.634633379733442 | Issued solid exterior convection. |
| exterior_radiation_W | 4.442182205195654 | Issued solid exterior radiation. |

Companion pressure fields use pascals along each native component coordinate. Static pressure at the component start minus its end can contain gravity and acceleration as well as resistance. The selected wall term is a model diagnostic; the reconstructed remainder is neither the assembled native weak residual nor qualified CFD irreversible loss. No global fitted loss is allocated over guessed physical sections. The same first issued component record provides the following literal pressure preview.
| Original native pressure field | Literal value [Pa] | Meaning and limit |
|---|---|---|
| pressure_drop_Pa | 5915.813514199224 | Static p(start) minus p(end). |
| gravity_along_flow_Pa | -5909.948273142695 | Signed integrated gravity term. |
| selected_effective_wall_pressure_Pa | 5.8652950900553655 | Selected effective distributed wall term. |
| advective_pressure_Pa | -7.14940300773877e-05 | Signed acceleration contribution. |
| equation_residual_Pa | 1.746050386935722e-05 | Copied reconstructed pressure remainder, not a new gate. |

### Unavailable CFD pairing and remaining scope

Physical32 CFD correspondence, paired CFD heat/pressure entries and a complete physical CFD energy ledger remain NULL with source reasons. The earlier legacy CFD group diagnostics stay in their separate source lane; they are not substituted for these native component records. This section does not create new diagnostic targets, resums, residuals, shares, ratios or grades, and does not complete the full scientific PAPER003/004 work. It makes already issued native bookkeeping accessible while preserving the unresolved physical matching and the accepted scalar reporting boundary.

The [exact import manifest](data/NATIVE_ACCOUNTING_IMPORT.json) pins the original artifacts, source-copy checks and case context. Source producer scripts are preserved for audit; the manuscript presentation script only selects literal CSV cells and never executes those producers or any numerical observer, property function or native solver.
