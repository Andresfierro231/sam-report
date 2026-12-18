#!/usr/bin/env python3
"""Literal CSV cell presentation only; never execute source copy producers or recompute accounting."""
from pathlib import Path
import csv,json,hashlib,os,resource
os.sched_setaffinity(0,sorted(os.sched_getaffinity(0))[:4]);resource.setrlimit(resource.RLIMIT_AS,(4*1024**3,4*1024**3))
R=Path(__file__).resolve().parents[1];A=R/'accepted/native_accounting';G=A/'native_global_ledgers_v1';S=A/'native_sections_v1'
g=list(csv.DictReader((G/'GLOBAL_MODEL_LEDGERS.csv').open()));sections=list(csv.DictReader((S/'NATIVE_SECTION_TABLE.csv').open()));assert len(g)==10 and len(sections)==320

def table(head,rows):
 return '\n'.join(['| '+' | '.join(head)+' |','|'+'|'.join(['---']*len(head))+'|']+['| '+' | '.join(str(v).replace('|',';').replace('\n',' ') for v in row)+' |' for row in rows])+'\n'
text='''## Issued native model heat and pressure accounting

### Case and source context before accounting values

Read the [complete native ledger case/model/input context](accepted/native_accounting/native_global_ledgers_v1/CASE_CONTEXT.md), [section context and original field definitions](accepted/native_accounting/native_sections_v1/README.md), and [primary executed case/input tables](PRIMARY_CASE_AND_INPUTS.md) before the values below. These records retain the original closures, geometry, properties, heating/cooling/ambient boundaries, initialization, steady mesh/solver controls, gates and exact execution sources for all ten cases. Original preparation headers remain historical; actual input/command/completion/receiving binds what ran.

The engineering question is where the retained native model places its heat and pressure contributions under those inputs. The [native accounting receiving](accepted/native_accounting/NATIVE_ACCOUNTING_RECEIVING.json) accepts literal issued accounting, not a new calculation, new score or matched CFD assessment. The complete package preserves 320 native component rows and ten original global ledgers, with source/cell hashes, equality checks, zeros, missing states and original flags. These counts are model accounting rows, not additional executions or independent tests. The accepted scalar comparisons above retain their separate flow/fluid-temperature scope.

The linked [bounded framing review](accepted/native_accounting/SAM_NATIVE_DIAGNOSTIC_FRAMING_REVIEW.json) covers explanatory portions of the source README and ACCOUNTING_GUIDE and reports no blocking finding within that documented read scope. Its remit excludes numerical equality checks, unread detailed case tables/scripts/cells, this publication revision and local CFD admission. The case/input routes, original flags and NULL pairing limits above remain controlling; matched PAPER003/004 comparisons remain open.

### Global exterior rejection includes cap heat

Thermal values below are watts. Specified solid power is an input, and signed supplied cooler power is negative for removal. GLOBAL exterior_heat_W already includes direct caps: it represents total modeled ambient rejection. SECTION exterior_heat_W instead denotes solid exterior transfer only, excluding caps. Adding cap heat to the GLOBAL exterior field would count it twice. Wall-to-fluid exchange is internal transfer, not another ambient loss. Seven physical cap surfaces remain four grouped model sinks; eleven folded sidewall paths already contribute through the reduced wall/exterior terms.

The first table copies prescribed powers and the issued GLOBAL ambient-rejection field. Values are the original serialized CSV cells; no sum, residual, share, ratio, maximum or grade is calculated or reformatted. Specified heating and signed cooler duty constrain steady total modeled rejection within the existing reduced balance gate, so matching that total is not independent heat-loss or cooler-capacity prediction.
'''
text+=table(['Case','Specified solid power [W]','Signed supplied cooler [W]','GLOBAL ambient rejection [W], caps included'],[[v['case_id'],v['specified_solid_power_W'],v['specified_cooler_W'],v['exterior_heat_W']] for v in g])
text+='''
The next table copies the separately recorded path terms. Its cap column is already included in the preceding GLOBAL total; its wall-to-fluid column is internal exchange. The columns are not instructions to add further removal to that total.
'''
text+=table(['Case','Solid exterior only [W]','Direct caps [W], included in GLOBAL','Internal wall-to-fluid [W]'],[[v['case_id'],v['solid_exterior_heat_W'],v['direct_endcap_heat_out_W'],v['wall_to_fluid_W']] for v in g])
text+='''
All ten complete [global ledgers in JSON](accepted/native_accounting/native_global_ledgers_v1/GLOBAL_MODEL_LEDGERS.json) and [literal CSV](accepted/native_accounting/native_global_ledgers_v1/GLOBAL_MODEL_LEDGERS.csv) retain original reduced residuals, the producer-recorded section maximum, gate flags and source pointers. These are copied diagnostics; they are correlated accounting quantities, not independent physical conservation tests or full enthalpy/internal-energy/pressure-work/storage equivalence. Original CFD-match and physical-validation flags remain as issued, including false flags. Scalar receiving does not upgrade them.

### Component thermal and pressure fields

The full [section JSON](accepted/native_accounting/native_sections_v1/NATIVE_SECTION_TABLE.json) and [section CSV](accepted/native_accounting/native_sections_v1/NATIVE_SECTION_TABLE.csv) preserve every issued component row and its field states/cell provenance. Case and component keys locate records; no physical CFD match is inferred from their names. The [accounting guide](accepted/native_accounting/native_global_ledgers_v1/ACCOUNTING_GUIDE.md) defines original signs and units. The following preview is the first issued component record in source order, with its case identified before the values.
'''
v=sections[0];text+='\nCase '+v['case_id']+', native component '+v['native_model_section']+'. Thermal fields are watts; section exterior excludes caps. A native zero can identify an absent modeled path and does not establish zero CFD transfer.\n\n'
heat=[('sensible_advective_gain_W','Issued fluid sensible-transport diagnostic.'),('solid_source_W','Specified solid generation in the component.'),('cooler_W','Signed supplied fluid cooling source.'),('exterior_heat_W','SECTION solid exterior only; direct caps excluded.'),('direct_endcap_heat_out_W','Grouped cap removal, separate at SECTION scope.'),('wall_to_fluid_W','Internal modeled wall-to-fluid exchange.'),('exterior_convection_W','Issued solid exterior convection.'),('exterior_radiation_W','Issued solid exterior radiation.')]
text+=table(['Original SECTION field','Literal value [W]','Accounting meaning'],[[k,v[k],meaning] for k,meaning in heat])
text+='''
Companion pressure fields use pascals along each native component coordinate. Static pressure at the component start minus its end can contain gravity and acceleration as well as resistance. The selected wall term is a model diagnostic; the reconstructed remainder is neither the assembled native weak residual nor qualified CFD irreversible loss. No global fitted loss is allocated over guessed physical sections. The same first issued component record provides the following literal pressure preview.
'''
pressure=[('pressure_drop_Pa','Static p(start) minus p(end).'),('gravity_along_flow_Pa','Signed integrated gravity term.'),('selected_effective_wall_pressure_Pa','Selected effective distributed wall term.'),('advective_pressure_Pa','Signed acceleration contribution.'),('equation_residual_Pa','Copied reconstructed pressure remainder, not a new gate.')]
text+=table(['Original native pressure field','Literal value [Pa]','Meaning and limit'],[[k,v[k],meaning] for k,meaning in pressure])
text+='''
### Unavailable CFD pairing and remaining scope

Physical32 CFD correspondence, paired CFD heat/pressure entries and a complete physical CFD energy ledger remain NULL with source reasons. The earlier legacy CFD group diagnostics stay in their separate source lane; they are not substituted for these native component records. This section does not create new diagnostic targets, resums, residuals, shares, ratios or grades, and does not complete the full scientific PAPER003/004 work. It makes already issued native bookkeeping accessible while preserving the unresolved physical matching and the accepted scalar reporting boundary.

The [exact import manifest](data/NATIVE_ACCOUNTING_IMPORT.json) pins the original artifacts, source-copy checks and case context. Source producer scripts are preserved for audit; the manuscript presentation script only selects literal CSV cells and never executes those producers or any numerical observer, property function or native solver.
'''
(R/'NATIVE_MODEL_ACCOUNTING.md').write_text(text)
(R/'data/NATIVE_ACCOUNTING_PRESENTATION.json').write_text(json.dumps({'section_csv_sha256':hashlib.sha256((S/'NATIVE_SECTION_TABLE.csv').read_bytes()).hexdigest(),'global_csv_sha256':hashlib.sha256((G/'GLOBAL_MODEL_LEDGERS.csv').read_bytes()).hexdigest(),'preview_case':v['case_id'],'preview_component':v['native_model_section'],'global_rows':10,'section_rows':320,'numeric_strings_reformatted':False,'sums_residuals_shares_ratios_maxima_or_grades_calculated':False,'source_producers_executed':False,'source_cells_preserved':True},indent=2)+'\n')
print('Issued native accounting presented with literal CSV strings only; no new math')
