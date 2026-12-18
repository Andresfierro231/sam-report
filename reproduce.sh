#!/bin/bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
python3 tools/present_actual_scalars.py
python3 tools/present_native_accounting.py
python3 tools/present_pressure_context.py
python3 tools/assemble_paper.py
python3 tools/plot_heat_difference.py
python3 tools/render_latex.py
bash build.sh
python3 tools/verify_paper.py
