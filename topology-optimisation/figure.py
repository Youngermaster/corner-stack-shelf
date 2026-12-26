"""Draws the three steps of the optimisation. python3 figure.py"""
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from scipy.interpolate import CubicSpline
ink='#22303c'; org='#d9713a'; dk='#2f3237'
fig,ax=plt.subplots(1,3,figsize=(15,7.2),facecolor='white')
def dress(a,t,s,ylab=False):
    a.set_xlim(-8,96); a.set_ylim(-4,224); a.set_aspect('equal'); a.set_title(t,fontweight='bold',color=ink,fontsize=15,pad=12); a.set_xlabel(s,color=ink,fontsize=12,labelpad=10); a.set_xticks([]); a.set_yticks([])
    for q in a.spines.values(): q.set_visible(False)
d=np.load('corner_220.npz')['x'][0]; ax[0].imshow(1-d.T*.8,origin='lower',cmap='gray',vmin=0,vmax=1,extent=(0,88,0,220)); dress(ax[0],'1  No rules: a lattice','Stiff, but busy to look at')
c=np.load('curve_220.npz'); z,e=c['z'],c['e']; a=ax[1]; a.fill_betweenx(z,0,e,color=dk,lw=0); a.plot([30,30],[0,220],ls=(0,(5,4)),color=org,lw=2.2); a.annotate('straight leg,\nsame weight',(30,192),(48,176),color=org,fontsize=12,arrowprops=dict(arrowstyle='-',color=org)); a.text(37,108,'24 mm wide\nin the middle',fontsize=12,color=ink,va='center'); a.text(42,14,'36 mm wide\nat the ends',fontsize=12,color=ink,va='center')
dress(a,'2  One rule: no windows','28 % less sway than the straight leg')
ds=[(6,66),(13,56),(23,47),(36,39.5),(56,33.5),(80,30),(110,28)]; zz=np.array([q[0] for q in ds]+[220-q[0] for q in ds[-2::-1]]); ee=np.array([q[1] for q in ds]+[q[1] for q in ds[-2::-1]]); s=np.linspace(6,214,300); f=CubicSpline(zz,ee)(s); a=ax[2]
a.fill_betweenx(np.r_[0,6,s,214,220],0,np.r_[66,66,f,66,66],color=dk,lw=0); a.annotate('lips for\nthe screws',(62,212),(72,186),color=org,fontsize=12,arrowprops=dict(arrowstyle='-',color=org)); dress(a,'3  The finished leg','A little wider, for years of load')
plt.tight_layout(); plt.savefig('optimisation.png',dpi=110)
