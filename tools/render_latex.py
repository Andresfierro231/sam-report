#!/usr/bin/env python3
"""Small renderer for this report's controlled Markdown; preserves native math/tables."""
from pathlib import Path
import re,json,os,resource
os.sched_setaffinity(0,sorted(os.sched_getaffinity(0))[:4]);resource.setrlimit(resource.RLIMIT_AS,(4*1024**3,4*1024**3))
B=Path(__file__).resolve().parents[1];O=B
idx=json.loads((O/'SOURCE_INDEX.json').read_text())['entries'];ids={x['copy']:x['id'] for x in idx};ids.update({x['original']:x['id'] for x in idx})
def esc(t):
 maps={'\\':r'\textbackslash{}','&':r'\&','%':r'\%','$':r'\$','#':r'\#','_':r'\_\allowbreak ','{':r'\{','}':r'\}','~':r'\textasciitilde{}','^':r'\textasciicircum{}','−':r'\ensuremath{-}','–':'--','—':'---','β':r'\ensuremath{\beta}','η':r'\ensuremath{\eta}','ρ':r'\ensuremath{\rho}','μ':r'\ensuremath{\mu}','Σ':r'\ensuremath{\Sigma}','Δ':r'\ensuremath{\Delta}','≈':r'\ensuremath{\approx}','≤':r'\ensuremath{\le}','≥':r'\ensuremath{\ge}','∈':r'\ensuremath{\in}','²':r'\ensuremath{^2}','³':r'\ensuremath{^3}','⁴':r'\ensuremath{^4}','°':r'\ensuremath{^\circ}','’':"'",'‘':"'",'“':'``','”':"''",'→':r'\ensuremath{\to}','∞':r'\ensuremath{\infty}','±':r'\ensuremath{\pm}','×':r'\ensuremath{\times}','·':r'\ensuremath{\cdot}'}
 return ''.join(maps.get(c,c) for c in t)
def inline(t):
 pat=r'(`[^`]+`|\$[^$]+\$|\[[^\]]+\]\([^)]+\)|\*\*[^*]+\*\*)';out=[]
 for x in re.split(pat,t):
  if not x:continue
  if x.startswith('`'):
   out.append(r'\path{'+x[1:-1]+'}' if '/' in x or len(x)>50 else r'\texttt{'+esc(x[1:-1])+r'}')
  elif x.startswith('$'):out.append(x)
  elif x.startswith('**'):out.append(r'\textbf{'+esc(x[2:-2])+'}')
  elif re.fullmatch(r'\[[^\]]+\]\([^)]+\)',x):
   m=re.match(r'\[([^\]]+)\]\(([^)]+)\)',x);label,url=m.groups();key=ids.get(url)
   out.append(r'\href{'+url+'}{'+esc(label)+'}' if url.startswith('https://') else (esc(label)+f' [{key}]' if key else r'\href{https://github.com/Andresfierro231/sam-report/blob/main/'+url+'}{'+esc(label)+'}'))
  else:out.append(esc(x))
 return ''.join(out)
s=(O/'REPORT.md').read_text().splitlines();out=[];i=0
while i<len(s):
 l=s[i]
 if l.startswith('!['):
  m=re.fullmatch(r'!\[(.*)\]\(([^)]+)\)',l);caption,url=m.groups();pdf=str(Path(url).with_suffix('.pdf'))
  out.append(r'\begin{landscape}\begin{figure}[p]\centering\includegraphics[width=\linewidth,height=.76\textheight,keepaspectratio]{'+pdf+r'}\caption{'+inline(caption)+r'}\end{figure}\end{landscape}');i+=1;continue
 if l.startswith('```'):
  a=[];i+=1
  while i<len(s) and not s[i].startswith('```'):a.append(s[i]);i+=1
  out.append('\\begin{verbatim}\n'+'\n'.join(a)+'\n\\end{verbatim}');i+=1;continue
 if l.strip()=='$$':
  a=[];i+=1
  while i<len(s) and s[i].strip()!='$$':a.append(s[i]);i+=1
  out.append('\\[\n'+'\n'.join(a)+'\n\\]');i+=1;continue
 if l.startswith('|'):
  a=[]
  while i<len(s) and s[i].startswith('|'):
   row=[x.strip() for x in s[i].strip('|').split('|')]
   if not all(re.fullmatch('[-: ]+',x) for x in row):a.append(row)
   i+=1
  n=len(a[0]);assert all(len(x)==n for x in a),(n,a)
  # Wide quantitative tables use landscape, retaining normal readable type.
  wide=n>=6
  if wide:out.append(r'\begin{landscape}')
  if n==2:w=[.28,.66]
  elif n==3:w=[.24,.23,.45]
  elif n==6:w=[.16,.20,.12,.12,.14,.13]
  else:w=[.94/n]*n
  out.append(r'\begingroup\small\setlength{\tabcolsep}{3pt}\renewcommand{\arraystretch}{1.15}')
  w=[v/sum(w) for v in w]
  out.append(r'\begin{longtable}{'+''.join(r'>{\raggedright\arraybackslash}p{\dimexpr '+f'{v:.5f}'+r'\linewidth-6pt\relax}' for v in w)+'}')
  out.append(r'\toprule '+' & '.join(r'\textbf{'+inline(x)+'}' for x in a[0])+r' \\ \midrule\endfirsthead')
  out.append(r'\toprule '+' & '.join(r'\textbf{'+inline(x)+'}' for x in a[0])+r' \\ \midrule\endhead')
  for row in a[1:]:out.append(' & '.join(inline(x) for x in row)+r' \\')
  out.append(r'\bottomrule\end{longtable}\endgroup')
  if wide:out.append(r'\end{landscape}')
  continue
 if l.startswith('#'):
  m=re.match(r'(#+) (.*)',l);level=len(m[1]);title=m[2]
  if level==1:out.append(r'\maketitle\tableofcontents\clearpage')
  else:out.append('\\'+{2:'section',3:'subsection',4:'subsubsection'}.get(level,'paragraph')+'{'+inline(title)+'}')
 elif not l:out.append('')
 else:out.append(inline(l))
 i+=1
pre=r'''\documentclass[11pt]{article}
\usepackage[margin=22mm]{geometry}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{lmodern,amsmath,amssymb,longtable,booktabs,array,pdflscape,xurl,graphicx}
\usepackage[hidelinks]{hyperref}
\setlength{\parindent}{0pt}
\setlength{\parskip}{6pt}
\setlength{\emergencystretch}{4em}
\title{Thermal and hydraulic assessment of a retained SAM model against ten TAMU CFD cases}
\author{andresfierro231}
\date{December 17, 2026}
\begin{document}
'''
# Render a compact source directory; exact full paths/hashes remain in machine/readable companions.
out.append(r'\appendix\section{Source directory and exact-input companions}')
out.append('The portable package includes SOURCE\_INDEX.md and SOURCE\_INDEX.json with every original absolute path, copied path and SHA256. The entries below locate those copies. Each case directory includes its executed input, command, configuration and completion evidence. Preparation labels are historical and unchanged.')
for q in idx:
 out.append(r'\paragraph{'+q['id']+'} '+esc(q['role'])+r'\par\path{'+q['copy']+'}')
(O/'main.tex').write_text(pre+'\n'.join(out)+'\n\\end{document}\n')
print('Native LaTeX generated; sources',len(idx),'tables',sum('begin{longtable}' in x for x in out))

import hashlib,datetime
(O/"RENDER_RECEIPT.json").write_text(json.dumps({"utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),"REPORT_md_sha256":hashlib.sha256((O/"REPORT.md").read_bytes()).hexdigest(),"main_tex_sha256":hashlib.sha256((O/"main.tex").read_bytes()).hexdigest(),"producer_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest()},indent=2)+"\n")
