"""3D check of a finished leg, for a corner or for the middle of a long edge (needs numpy, scipy, trimesh, shapely, and
pypardiso where it exists: without it, use bricks of 2 mm or more).

The STL is cut into small bricks (incompatible-mode elements, so thin walls bend correctly). The foot is fixed to the board
below. The board above is far stiffer than a leg, so the top moves as one piece: it can sink and it can sway, but it stays
level. All the legs can sway together, so nothing else props the rack.   python3 check3d.py leg.stl [load N] [brick mm]

Loads, for 80 kg on the lowest legs: a corner leg of a four-leg rack 275 N, a middle leg 345 N. Both are 1.4 times its share.

Plastic (from the stress tool of Claude's 3D Builds): stiffness and strength left after 10 years at 35 C: PETG 32 % and 19 %,
PLA 10 % and 4.3 %. Strength between layers 19 MPa (PETG); 25 MPa is assumed for PLA. Along the layers it is about twice that."""
import sys, numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla, trimesh, shapely
try:
    from pypardiso import PyPardisoSolver
except ImportError:                       # no MKL here (a Mac with an M chip): SciPy's own solver, slower and hungrier
    class PyPardisoSolver:
        def __init__(self, mtype=11): self.lu = None
        def solve(self, K, F):
            if self.lu is None: self.lu = sla.splu(K.tocsc(), permc_spec="MMD_AT_PLUS_A", diag_pivot_thresh=0.0, options=dict(SymmetricMode=True))
            return self.lu.solve(np.asarray(F, float))
MAT={'PETG':(1900.,19.,.32,.19),'PLA+':(2800.,25.,.10,.043)}
def shape(p):
    S=np.array([[-1,-1,-1],[1,-1,-1],[1,1,-1],[-1,1,-1],[-1,-1,1],[1,-1,1],[1,1,1],[-1,1,1]],float)
    return np.stack([S[:,i]*np.prod([1+S[:,j]*p[j] for j in range(3) if j!=i],0)/8 for i in range(3)])
def Bm(d):
    B=np.zeros((6,3*d.shape[1]))
    for i in range(d.shape[1]): a,b,c=d[:,i]; B[:,3*i:3*i+3]=[[a,0,0],[0,b,0],[0,0,c],[b,a,0],[0,c,b],[c,0,a]]
    return B
def elem(h,nu=.36):
    l=nu/((1+nu)*(1-2*nu)); m=1/(2*(1+nu)); D=np.zeros((6,6)); D[:3,:3]=l; D[range(3),range(3)]+=2*m; D[range(3,6),range(3,6)]=m
    g=1/np.sqrt(3); G=[np.array([a,b,c])*g for a in(-1,1) for b in(-1,1) for c in(-1,1)]; s=2/h; V=(h/2)**3
    K=np.zeros((33,33)); M=np.zeros((3,3,8,8))
    for p in G:
        d=shape(p)*s; B=np.hstack([Bm(d),Bm(np.diag(-2*p)*s)]); K+=B.T@D@B*V
        M+=np.einsum('ai,bj->abij',d,d)*V
    C=np.linalg.solve(K[24:,24:],K[24:,:24]); B0=np.hstack([Bm(shape(np.zeros(3))*s),np.zeros((6,9))])
    S=np.stack([D@(Bm(shape(p)*s)-Bm(np.diag(-2*p)*s)@C) for p in G]); return K[:24,:24]-K[:24,24:]@C,M,S,D@Bm(shape(np.zeros(3))*s)
def main(f,W=275.,h=1.4):
    m=trimesh.load(f); m.apply_translation(-m.bounds[0]); H=m.bounds[1][2]; nx,ny=(int(np.ceil(v/h-1e-6)) for v in m.bounds[1][:2]); middle=abs(m.bounds[1][0]-m.bounds[1][1])>10; mx=m.bounds[1][0]/2 if middle else 10.; nz=int(round(H/h)); hz=H/nz
    X,Y=np.meshgrid((np.arange(nx)+.5)*h,(np.arange(ny)+.5)*h,indexing='ij'); occ=np.zeros((nx,ny,nz),bool)
    for k in range(nz):
        s=m.section(plane_origin=[0,0,(k+.5)*hz],plane_normal=[0,0,1]); q,T=s.to_2D(to_2D=np.array([[1,0,0,0],[0,1,0,0],[0,0,1,-(k+.5)*hz],[0,0,0,1.]])) if hasattr(s,'to_2D') else s.to_planar()
        g=shapely.unary_union(q.polygons_full); occ[:,:,k]=shapely.contains_xy(g,X.ravel(),Y.ravel()).reshape(X.shape)
    lab=__import__('scipy.ndimage',fromlist=['label']).label(occ); occ=lab[0]==np.argmax(np.bincount(lab[0].ravel())[1:])+1
    i,j,k=np.argwhere(occ).T; ne=len(i); n1=ny+1; N=lambda i,j,k:(i*n1+j)*(nz+1)+k
    en=np.stack([N(i,j,k),N(i+1,j,k),N(i+1,j+1,k),N(i,j+1,k),N(i,j,k+1),N(i+1,j,k+1),N(i+1,j+1,k+1),N(i,j+1,k+1)],1); un,inv=np.unique(en,return_inverse=True); en=inv.reshape(en.shape); nn=len(un)
    P=np.stack([un//(nz+1)//n1*h,un//(nz+1)%n1*h,un%(nz+1)*hz],1); K0,M,Sg,_=elem(h); ed=(en[:,:,None]*3+np.arange(3)).reshape(ne,24)
    top=np.where(un%(nz+1)==nz)[0]; free=np.where((un%(nz+1)>0)&(un%(nz+1)<nz))[0]; nf=len(free)
    cx=np.average(P[top],0,None)
    r=np.r_[(free[:,None]*3+np.arange(3)).ravel(),(top[:,None]*3+np.arange(3)).ravel()]; co=np.r_[np.arange(3*nf),np.tile(3*nf+np.arange(3),len(top))]; T=sp.csr_matrix((np.ones(len(r)),(r,co)),shape=(3*nn,3*nf+3))
    I=np.repeat(ed,24,1).ravel(); J=np.tile(ed,(1,24)).ravel(); K=(T.T@sp.csr_matrix((np.tile(K0.ravel(),ne),(I,J)),shape=(3*nn,)*2)@T).tocsr(); K.sort_indices()
    S=PyPardisoSolver(mtype=11); nd=3*nf+3; F=np.zeros((nd,5)); F[-1,0]=-W; F[-3,1]=50; F[-3,2]=F[-2,2]=50/2**.5
    mid=free[(abs(P[free,2]-H/2)<8)&(P[free,1]<1e-6)&(abs(P[free,0]-mx)<10)]; ix={q:a for a,q in enumerate(free)}
    for q in mid: F[3*ix[q]+1,3]=80/len(mid)
    u=T@S.solve(K,F); st=np.einsum('gab,ebl->egal',Sg,u[ed]); inside=((k+.5)*hz>6)&((k+.5)*hz<H-6)
    def worst(a,lim=6):   # peel between layers, and along them, away from the two clamped faces
        sel=((k+.5)*hz>lim)&((k+.5)*hz<H-lim); a=a[sel]; zz=np.percentile(a[...,2].ravel(),99.98); vm=np.sqrt(((a[...,0]-a[...,1])**2+(a[...,1]-a[...,2])**2+(a[...,2]-a[...,0])**2)/2+3*(a[...,3:]**2).sum(-1)); e=np.unravel_index(np.argmax(a[...,2]),a.shape[:2])[0]; return zz,np.percentile(vm,99.98),((k[sel][e]+.5)*hz)
    print(f.split('/')[-1],'bricks',ne,'volume %.1f cm3'%(ne*h*h*hz/1e3),'%.0f g solid PETG'%(ne*h*h*hz*1.27e-3))
    sm=st.mean(1)[:,:,0]; sig=np.zeros((ne,3,3)); 
    for a,(p,q) in enumerate(((0,0),(1,1),(2,2),(0,1),(1,2),(0,2))): sig[:,p,q]=sig[:,q,p]=sm[:,a]
    kg=np.einsum('eab,abij->eij',sig,M); a=np.repeat(en,8,1).ravel(); b=np.tile(en,(1,8)).ravel(); g1=sp.csr_matrix((kg.ravel(),(a,b)),shape=(nn,nn)); Kg=(T.T@sp.kron(g1,sp.eye(3))@T).tocsr()
    op=sla.LinearOperator((nd,nd),matvec=lambda v:S.solve(K,-(Kg@v))); lam=np.sort(1/np.real(sla.eigs(op,k=4,which='LR',return_eigenvectors=False)))
    w0=worst(st[...,0]); w1=worst(st[...,0],2.5)
    for name,(E,sy,kE,kS) in MAT.items():
        z1,v1,h1=worst(st[...,0]+st[...,1]); z2,v2,_=worst(st[...,0]+st[...,2]); z3,v3,h3=worst(st[...,0]*100/W+st[...,3])
        print(' %s, %.0f N on the leg'%(name,W)); print('   10 years at 35 C: buckling factor %.1f, stress %.1f MPa -> factor %.1f'%(lam[0]*E*kE,w0[1],2*sy*kS/w0[1])); print('   10 years at 35 C, layers pulled apart: %.2f MPa -> factor %.1f (at %.0f mm)'%(w1[0],sy*kS/w1[0],w1[2]))
        print('   + 50 N push along an edge: %.1f mm, between layers %.1f MPa -> %.1f, along %.1f -> %.1f (at %.0f mm)'%((abs(u[top,0]).max(0)[1] if 0 else abs(u[3*top[0],1]))/E,z1,sy/z1,v1,2*sy/v1,h1))
        print('   + 50 N push on the diagonal: between layers %.1f MPa -> %.1f'%(z2,sy/z2)); print('   80 N kick at mid height: between layers %.1f MPa -> %.1f, along %.1f -> %.1f'%(z3,sy/z3,v3,2*sy/v3))
    print(' lowest buckling loads (E = 1):',lam)
    if 'rear' in f and 'left' in f:       # one wall screw holds 222 N: its washer (16 mm, 5.2 mm hole) presses on the boss, both ends of the leg held by the boards
        Kf=K[:3*nf,:3*nf]; q=P[free]; rr=np.hypot(q[:,1]-17,q[:,2]-(H-33)); ring=[a for a in range(nf) if 2.6<rr[a]<8 and abs(q[a,0]-12)<h*.75]
        F=np.zeros((3*nf,1)); F[[3*a for a in ring],0]=-222/len(ring); u=np.zeros((3*nn,1)); g=(free[:,None]*3+np.arange(3)).ravel(); u[g]=PyPardisoSolver(mtype=11).solve(Kf,F)
        z,v,hh=worst(np.einsum('gab,ebl->egal',Sg,u[ed])[...,0]); print(' 222 N on the wall screw, on %d nodes: between layers %.1f MPa -> %.1f, along %.1f -> %.1f (at %.0f mm)'%(len(ring),z,19/z,v,38/v,hh))
if __name__=='__main__': main(sys.argv[1],*(float(a) for a in sys.argv[2:]))
