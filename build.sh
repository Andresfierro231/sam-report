#!/bin/bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
module load texlive/2023
mkdir -p build
pdflatex --version | head -1 > build/compiler_version.txt
python3 - <<'PY'
import os,resource,subprocess,time,json,datetime
from pathlib import Path
os.sched_setaffinity(0, sorted(os.sched_getaffinity(0))[:4])
resource.setrlimit(resource.RLIMIT_AS,(4*1024**3,4*1024**3))
resource.setrlimit(resource.RLIMIT_CPU,(180,180))
import hashlib
render=json.loads(Path('RENDER_RECEIPT.json').read_text())
assert hashlib.sha256(Path('REPORT.md').read_bytes()).hexdigest()==render['REPORT_md_sha256'],'Stale Markdown render'
assert hashlib.sha256(Path('main.tex').read_bytes()).hexdigest()==render['main_tex_sha256'],'Stale LaTeX source'
figure=json.loads(Path('data/FIGURE_RECEIPT.json').read_text())
for name,sha in figure['artifacts'].items():
 assert hashlib.sha256(Path(name).read_bytes()).hexdigest()==sha,'Figure artifact identity mismatch'
t=time.monotonic()
with open('build/compiler.stdout','w') as f:
 r=subprocess.run(['latexmk','-pdf','-outdir=build','-interaction=nonstopmode','-halt-on-error','main.tex'],stdout=f,stderr=subprocess.STDOUT,timeout=180)
log=Path('build/main.log').read_text(errors='replace') if Path('build/main.log').exists() else ''
warnings=[x for x in log.splitlines() if any(k in x for k in ['Overfull','undefined','LaTeX Warning'])]
x={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'exit_code':r.returncode,'elapsed_wall_s':time.monotonic()-t,'actual_compiler':Path('build/compiler_version.txt').read_text().strip(),'warnings':warnings,'pdf':'build/main.pdf','visual_inspection':False,'valid_for_current_report':True,'REPORT_md_sha256':render['REPORT_md_sha256'],'main_tex_sha256':render['main_tex_sha256'],'scope':'Working paper compile only; no scientific validation'}
p=Path('BUILD_RECEIPT.json');tmp=p.with_suffix('.tmp');tmp.write_text(json.dumps(x,indent=2)+'\n');tmp.replace(p)

if r.returncode==0:
 import shutil;shutil.copy2('build/main.pdf','paper.pdf')
print(json.dumps(x,indent=2));raise SystemExit(r.returncode)
PY
