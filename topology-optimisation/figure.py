import numpy as np, json, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.path import Path; from matplotlib.patches import PathPatch
import topopt as T, members as M
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':12})
ink='#22303c'; org='#d9713a'; grey='#c9ccd0'
fig,ax=plt.subplots(1,3,figsize=(16,6.4),facecolor='white')
H=180; nx,ny,u,v,so,vo=T.setup(H)
a=ax[0]; im=np.ones((nx,ny,3)); im[:]=(.90,.91,.92); im[so]=(.35,.42,.48); im[vo]=1
a.imshow(im.transpose(1,0,2),origin='lower',extent=(-80,80,0,H),interpolation='nearest')
for x in (-45,45): a.annotate('',(x,181),(x,205),arrowprops=dict(arrowstyle='-|>',lw=3,color=org))
a.text(0,199,'levels above',ha='center',color=org,weight='bold')
for x in (-25,-8,8,25): a.annotate('',(x,181),(x,192),arrowprops=dict(arrowstyle='-|>',lw=1.6,color=org))
a.annotate('',(-58,150),(-90,150),arrowprops=dict(arrowstyle='<|-|>',lw=2.5,color=org)); a.text(-88,158,'sway',ha='center',va='center',color=org,weight='bold')
a.text(0,90,'free to optimise',ha='center',color=ink); a.text(0,-13,'dark: must stay solid',ha='center',color=ink)
a.set_title('1  Space and loads',weight='bold',color=ink,pad=26)
a=ax[1]; d=np.load('leg_180.npz')['x']; a.imshow(1-d.T*.78,origin='lower',cmap='gray',vmin=0,vmax=1,extent=(-80,80,0,H)); a.set_title('2  Stiffest shape for 18 % of the plastic',weight='bold',color=ink,pad=26); a.text(0,-13,'140 iterations, 6 load cases',ha='center',color=ink)
a=ax[2]; g=M.leg(H); vs=[];cs=[]
for r in [g.exterior,*g.interiors]:
    p=np.array(r.coords); vs+=list(p); cs+=[Path.MOVETO]+[Path.LINETO]*(len(p)-2)+[Path.CLOSEPOLY]
a.add_patch(PathPatch(Path(vs,cs),fc=org,ec='none')); a.set_title('3  Redrawn as clean bars, checked again',weight='bold',color=ink,pad=26); a.text(0,-13,'then tested in 3D: buckling, creep, kicks',ha='center',color=ink)
for a in ax: a.set_xlim(-108,108); a.set_ylim(-18,206); a.set_aspect('equal'); a.axis('off')
plt.tight_layout(); plt.savefig('../renders/optimisation.png',dpi=110)
