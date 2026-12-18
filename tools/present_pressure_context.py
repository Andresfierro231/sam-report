#!/usr/bin/env python3
"""Make the accepted corrected case context portable; no pressure evaluation.

Inputs: exact accepted/pressure_e2 context, disposition, copied result metadata,
and report import indexes. Output: PRESSURE_CASE_AND_SNAPSHOTS.md.
Run: python3 tools/present_pressure_context.py
All scientific source bodies remain unopened. Only included links are rewritten.
"""
from pathlib import Path
import hashlib
import json
import os
import re
import resource

os.sched_setaffinity(0, sorted(os.sched_getaffinity(0))[:4])
resource.setrlimit(resource.RLIMIT_AS, (4 * 1024**3, 4 * 1024**3))
R = Path(__file__).resolve().parents[1]
A = R / 'accepted/pressure_e2'
source = A / 'CASE_CONTEXT_CORRECTED.md'
assert hashlib.sha256(source.read_bytes()).hexdigest() == '63c24f4350cdc12d0414f97a6cd1f119f53d161a8e5965753bba0701fba25b50'
mapping = json.loads((A / 'MAPPING_DISPOSITION.json').read_text())
rows = json.loads((A / 'COPIED_RESULTS.json').read_text())['rows']
by_id = {x['case_id']: x for x in mapping['per_case_identity_reference_mapping']}
assert len(by_id) == 10 and {x['case_id'] for x in rows} == set(by_id)
links = {}
for name, key in [('SOURCE_INDEX.json', 'entries'), ('data/ACTUAL_RESULTS_IMPORT.json', 'imports'), ('data/PRESSURE_E2_IMPORT.json', 'imports')]:
    for entry in json.loads((R / name).read_text())[key]:
        links[entry['original']] = entry['copy']

intro = '''# Pressure cases and distinct archived snapshots before values

This portable companion follows the same author's additive corrected context,
not the original transposed Salt2/Salt3 context descriptions. Read it before the
static-Pa table in [PRESSURE_E2_DIAGNOSTIC.md](PRESSURE_E2_DIAGNOSTIC.md).
The [exact corrected source](accepted/pressure_e2/CASE_CONTEXT_CORRECTED.md),
[all-ten mapping disposition](accepted/pressure_e2/MAPPING_DISPOSITION.json),
and [coordinator verification](accepted/pressure_e2/PRESSURE_E2_CONTEXT_CORRECTION_VERIFICATION.json)
are preserved. The [original context](accepted/pressure_e2/CASE_CONTEXT.md),
original interpretation, copied table and accepted result remain unchanged.

The [MainSAM identity reconciliation](accepted/pressure_e2/SAM_PRESSURE_SNAPSHOT_IDENTITY_RECONCILIATION.json)
confirms all ten underlying frozen source-context/result joins by unique case ID,
including labels, nested contexts, worker/proof and response references. The original
result labels and scoped acceptance are unchanged. The additive corrected reader
context concerns derived descriptions, not a correction to the frozen source JSON
or accepted result.

The subsequent [human reader-context receiving](accepted/pressure_e2/SAM_PRESSURE_READER_CONTEXT_CORRECTION_RECEIVING.json)
checks all ten corrected headings and source/input/result associations. It confirms
that the earlier JSON-only reconciliation did not resolve the separate original
Markdown heading mismatch. This preferred corrected reader context is used before
the unchanged value table; original Markdown and numerical artifacts stay preserved.

Native source-list indexes and result-row indexes are locators, not case
identities. The table below copies the author's explicit case-ID mapping;
Salt3 is source index1/result row2 and Salt2 is source index2/result row1.
Salt3 retains snapshot7618, historical code0095a617 and both typed NULL direct
commitments; Salt2 retains snapshot7915 and its nonNULL direct commitments.
No pressure value, operator, datum or support was recomputed or changed.

Included source links below point into this report package. Other source bodies
remain original absolute pointer text, with their commitments in the issued
metadata; they were not reopened. Original source headers and model tables are
retained. Their omission wording states declared reduced-model assumptions:
selected fluid_conduction=false and dim_wall=1 do not independently qualify
the historical assembled axial-wall operator.

| Case | Native source-list locator | Accepted result locator | Archived snapshot | Original code contract prefix | Direct case-binding / mesh commitments |
|---|---|---|---|---|---|
'''
for row in rows:
    case = row['case_id']
    m = by_id[case]
    archived = m['archived_context']
    assert archived['case_id'] == case
    assert archived['snapshot_label'] == row['archived_snapshot_label']
    direct = ' / '.join('NULL' if archived[k] is None else archived[k][:12] for k in ['case_binding_sha256', 'mesh_metadata_sha256'])
    result_pointer = row['case_context_pointer'].removesuffix('/case_context_before_values')
    intro += f"| {case} | `{m['native_context']['pointer']}` | `{result_pointer}` | {archived['snapshot_label']} | `{archived['code_contract_sha256'][:12]}` | {direct} |\n"
intro += '\nFull hashes, exact input/CLI/completion identities, source versions and original limitations follow before the result table is used.\n\n'

def portable_link(match):
    label, target = match.groups()
    if target in links:
        return f'[{label}]({links[target]})'
    if target.startswith('/'):
        return f'{label}: `{target}` (original pointer; body not included here)'
    return match.group(0)

body = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', portable_link, source.read_text())
(R / 'PRESSURE_CASE_AND_SNAPSHOTS.md').write_text((intro + body).rstrip() + '\n')
print('Portable corrected pressure context written from explicit case IDs; no scientific arithmetic or source-body access')
