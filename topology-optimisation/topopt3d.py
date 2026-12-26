"""3D topology optimisation of a flush corner leg (SIMP, 8-node bricks, 6 load cases), free form.

With no rule about its look this gives a lattice (corner_220.npz). See curve3d.py for the smooth leg.

The leg may only use the space a shelf can spare: two thin walls along the board's edges and a small
triangle in the corner. Its top is held by the board and its foot by the board below, so the leg bends
like the post of a portal frame when the rack sways. Both ends (the screwed flanges) stay solid.
Loads: 1 the weight above; 2, 3 sway along each edge; 4 sway along the diagonal; 5, 6 the bending that a
loaded board passes to the leg. The shape is mirrored about the corner's diagonal, so one part fits all
four corners.    python3 topopt3d.py [height mm] [fraction of the space to keep]"""
import sys, time, numpy as np, scipy.sparse as sp
from scipy.ndimage import convolve
from pypardiso import PyPardisoSolver
W, A = 88.0, 2.75                                  # wing length, brick size
WALL, TRI = 2, 46.0                                # walls: bricks thick; triangle x + y < TRI
def ke(nu=.36):
    g=1/np.sqrt(3); S=np.array([[-1,-1,-1],[1,-1,-1],[1,1,-1],[-1,1,-1],[-1,-1,1],[1,-1,1],[1,1,1],[-1,1,1]],float)
    l=nu/((1+nu)*(1-2*nu)); m=1/(2*(1+nu)); D=np.zeros((6,6)); D[:3,:3]=l; D[range(3),range(3)]+=2*m; D[range(3,6),range(3,6)]=m
    K=np.zeros((24,24))
    for p in S*g:
        d=np.stack([S[:,i]*np.prod([1+S[:,j]*p[j] for j in range(3) if j!=i],0)/8 for i in range(3)])*2/A
        B=np.zeros((6,24)); 
        for i in range(8):
            a,b,c=d[:,i]; B[:,3*i:3*i+3]=[[a,0,0],[0,b,0],[0,0,c],[b,a,0],[0,c,b],[c,0,a]]
        K+=B.T@D@B*(A/2)**3
    return K
def run(H,vf,iters=70,R=2.2):
    n=int(round(W/A)); nz=int(round(H/A)); c=(np.arange(n)+.5)*A
    X,Y=np.meshgrid(c,c,indexing='ij'); plan=(np.arange(n)[:,None]<WALL)|(np.arange(n)[None,:]<WALL)|(X+Y<TRI)
    lip=(np.minimum(X,Y)<19)&(X+Y<100)|(X+Y<TRI+14)
    dom=np.repeat(plan[:,:,None],nz,2); solid=np.zeros_like(dom)
    for k in (0,nz-1): dom[:,:,k]|=lip; solid[:,:,k]=lip                      # the two flanges
    idx=np.argwhere(dom); ne=len(idx); N=lambda i,j,k:(i*(n+1)+j)*(nz+1)+k
    i,j,k=idx.T; en=np.stack([N(i,j,k),N(i+1,j,k),N(i+1,j+1,k),N(i,j+1,k),N(i,j,k+1),N(i+1,j,k+1),N(i+1,j+1,k+1),N(i,j+1,k+1)],1)
    un,inv=np.unique(en,return_inverse=True); en=inv.reshape(en.shape); nn=len(un)
    P=np.stack([un//(nz+1)//(n+1),un//(nz+1)%(n+1),un%(nz+1)],1)*A
    ed=(en[:,:,None]*3+np.arange(3)).reshape(ne,24); KE=ke()
    top=np.where(P[:,2]>H-A/2)[0]; bot=P[:,2]<A/2; c0=np.array([25.,25.,H])     # rigid board: 6 motions
    # T maps [free nodes, 6 board motions] to all
    free=np.where(~bot&(P[:,2]<H-A/2))[0]; nf=len(free); r=[];co=[];v=[]
    r+=list((free[:,None]*3+np.arange(3)).ravel()); co+=list(range(3*nf)); v+=[1.]*(3*nf)
    for q in top:
        x,y,z=P[q]-c0
        for a,b,s in((0,0,1),(1,1,1),(2,2,1),(0,4,z),(0,5,-y),(1,3,-z),(1,5,x),(2,3,y),(2,4,-x)):
            r.append(3*q+a); co.append(3*nf+b); v.append(s)
    T=sp.csr_matrix((v,(r,co)),shape=(3*nn,3*nf+6)); nd=3*nf+6
    held=np.arange(3*nf+3,3*nf+6)                                              # board can't turn (cases 1-4)
    F=np.zeros((nd,6)); m=3*nf; F[m+2,0]=-275; F[m,1]=40; F[m+1,2]=40; F[m,3]=F[m+1,3]=28; F[m+3,4]=2500; F[m+4,5]=2500
    w=np.array([.6,1,1,1,.5,.5])
    g=np.full(dom.shape+(1,),-1)[...,0]; g[i,j,k]=np.arange(ne)
    rr=int(np.ceil(R)); G=np.stack(np.meshgrid(*[np.arange(-rr,rr+1)]*3,indexing='ij'),0); ker=np.maximum(0,R-np.sqrt((G**2).sum(0)))
    def grid(a): o=np.zeros(dom.shape); o[i,j,k]=a; return o
    Hs=convolve(dom.astype(float),ker,mode='constant')[i,j,k]
    fil=lambda a:convolve(grid(a),ker,mode='constant')[i,j,k]/Hs; adj=lambda a:convolve(grid(a/Hs),ker,mode='constant')[i,j,k]
    so=solid[i,j,k]; mir=g[j,i,k]; x=np.full(ne,vf); x[so]=1; beta=1.; nv=(~so).sum()
    I=np.repeat(ed,24,1).ravel(); J=np.tile(ed,(1,24)).ravel(); S1,S2=PyPardisoSolver(mtype=11),PyPardisoSolver(mtype=11); c00=None; t0=time.time()
    def phys(x):
        f=fil(x); d=np.tanh(beta/2)*2; p=(np.tanh(beta/2)+np.tanh(beta*(f-.5)))/d; q=beta*(1-np.tanh(beta*(f-.5))**2)/d
        return np.where(so,1,p),np.where(so,0,q)
    for it in range(iters):
        if it in(25,35,45,55): beta*=2
        p,dp=phys(x); E=1e-4+p**3*(1-1e-4)
        K=(T.T@sp.csr_matrix((np.kron(E,KE.ravel()),(I,J)),shape=(3*nn,)*2)@T).tocsr(); K.sort_indices()
        a=np.arange(3*nf+3); U=np.zeros((nd,6)); 
        U[a,:4]=S1.solve(K[:3*nf+3,:3*nf+3].tocsr(),F[a,:4]); U[:,4:]=S2.solve(K,F[:,4:])
        u=T@U; ce=np.stack([np.einsum('ij,jk,ik->i',u[ed,l],KE,u[ed,l]) for l in range(6)],1); cl=(E[:,None]*ce).sum(0)
        if c00 is None: c00=cl.copy()
        ww=w/c00; dc=-3*p**2*(ce*ww).sum(1)*dp; dc=adj((dc+dc[mir])/2); dv=adj(dp); lo,hi,mv=1e-12,1e9,.12 if beta<4 else .06
        while(hi-lo)/(hi+lo)>1e-3:
            mm=np.sqrt(lo*hi); xn=np.clip(x*np.sqrt(np.maximum(0,-dc)/np.maximum(1e-30,dv*mm)),np.maximum(0,x-mv),np.minimum(1,x+mv)); xn[so]=1
            lo,hi=(mm,hi) if phys(xn)[0][~so].sum()>vf*nv else (lo,mm)
        x=(xn+xn[mir])/2
        if it%10==0 or it==iters-1: print(it,'%.4f vol %.3f  %.0f s'%((cl*ww).sum(),p[~so].mean(),time.time()-t0),flush=True)
    p,_=phys(x); np.savez_compressed('corner_%d.npz'%H,x=grid(p),dom=dom,H=H,vf=vf,A=A); print('elements',ne,'dofs',nd,'compliance vs full space',np.round(cl,3))
if __name__=='__main__': run(float(sys.argv[1]),float(sys.argv[2]))
