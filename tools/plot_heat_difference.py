#!/usr/bin/env python3
"""Display issued signed heat differences. No field parsing, new scores or solver calls."""
from pathlib import Path
import os,resource,json,csv,hashlib,datetime
os.sched_setaffinity(0,sorted(os.sched_getaffinity(0))[:4]);resource.setrlimit(resource.RLIMIT_AS,(4*1024**3,4*1024**3))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
R=Path(__file__).resolve().parents[1];src=R/'sources/heat/SIGNED_HEAT_COMPARISON.csv'
rows=list(csv.DictReader(src.open()));scope=json.loads((R/'data/PAPER_SCOPE.json').read_text());cases=scope['training']+scope['retrospective_tests'];groups=json.loads((R/'data/COMPARISON_GROUPS.json').read_text())['groups']
assert len(rows)==200 and len(cases)==10 and len(groups)==20
lookup={(q['case_id'],q['path_kind'],q['group_id']):q for q in rows};assert len(lookup)==200
blocks=[]
for family in ['inner','caps']:
 gg=[q for q in groups if (q['path_kind']=='inner')==(family=='inner')]
 a=[]
 for c in cases:
  v=[]
  for g in gg:
   q=lookup[(c,g['path_kind'],g['group_id'])]
   assert q['SAM_sections']==g['SAM_sections'] and q['CFD_patches']==g['CFD_patches'],'per-case group map differs; require source review'
   v.append(float(q['Delta_SAM_minus_CFD_W']))
  a.append(v)
 blocks.append((gg,np.asarray(a)))
vmax=max(abs(float(q['Delta_SAM_minus_CFD_W'])) for q in rows)
plt.rcParams.update({'font.size':12,'axes.labelsize':14,'axes.titlesize':16,'xtick.labelsize':12,'ytick.labelsize':12,'svg.fonttype':'none'})
fig,axes=plt.subplots(1,2,figsize=(10,6),gridspec_kw={'width_ratios':[16,4]},constrained_layout=True,sharey=True)
fig.suptitle('Legacy lane: issued diagnostic differences',fontsize=16)
labels=['Salt1 [train]','Salt2 [train]','Salt3 [train]','Salt4 [train]','Salt2 -5% [test]','Salt2 +5% [test]','Salt2 -10% [test]','Salt2 +10% [test]','Salt4 -10% [test]','Salt4 +10% [test]']
for ax,(gg,a),title in zip(axes,blocks,['Inner-wall groups','Cap paths']):
 im=ax.imshow(a,aspect='auto',cmap='RdBu_r',vmin=-vmax,vmax=vmax,interpolation='nearest')
 ax.set_xticks(range(len(gg)));ax.set_xticklabels([q['display_id'] for q in gg],rotation=90)
 ax.set_yticks(range(10));ax.set_yticklabels(labels);ax.set_title(title);ax.set_xlabel('Issued comparison group');ax.axhline(3.5,color='black',linewidth=1.2)
cb=fig.colorbar(im,ax=axes,shrink=.88,pad=.02);cb.set_label('SAM minus CFD heat transfer [W]')
fig.canvas.draw();bbox=fig.bbox;outside=[]
for ax in list(axes)+[cb.ax]:
 for text in [ax.title,ax.xaxis.label,ax.yaxis.label]+ax.get_xticklabels()+ax.get_yticklabels():
  if not text.get_visible() or not text.get_text():continue
  t=text.get_window_extent(fig.canvas.get_renderer())
  if t.x0<bbox.x0-1 or t.y0<bbox.y0-1 or t.x1>bbox.x1+1 or t.y1>bbox.y1+1:outside.append(text.get_text())
assert not outside,('text outside canvas',outside)
(R/'figures').mkdir(exist_ok=True)
for ext in ['svg','pdf']:fig.savefig(R/f'figures/heat_difference.{ext}')
plt.close(fig)
receipt={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'source':str(src.relative_to(R)),'source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'producer_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'rows':200,'cases':cases,'source_lane':'SECONDARY legacy frozen ten-case context','display':'Existing signed Delta_SAM_minus_CFD_W only; no new scoring/field reduction','group_membership_equal_across_all_cases':True,'layout_outside_canvas':outside,'canvas_inches':[10,6],'matplotlib':matplotlib.__version__,'visual_inspection':False,'artifacts':{str((R/f'figures/heat_difference.{e}').relative_to(R)):hashlib.sha256((R/f'figures/heat_difference.{e}').read_bytes()).hexdigest() for e in ['svg','pdf']}}
(R/'data/FIGURE_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n');print('Issued heat differences plotted; 200 rows, all10 cases; text bounds pass; no visual inspection')
