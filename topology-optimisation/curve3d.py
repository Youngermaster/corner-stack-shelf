"""3D topology optimisation of the smooth corner leg.

Same space, loads and supports as topopt3d.py, with one manufacturing rule: each wing is solid from the
corner outwards, with no windows (a "draw direction" rule, as for a casting). What is left to choose is how
far the wing reaches at every height, so the optimiser finds that curve for a fixed amount of plastic.
python3 curve3d.py [height mm] [average reach mm]"""
import sys, time, numpy as np, scipy.sparse as sp
from scipy.ndimage import gaussian_filter1d
from pypardiso import PyPardisoSolver
A=2.25; n=39; W=n*A; WALL=2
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
def run(H,mean,iters=40,emin=15.):
    nz=int(round(H/A)); H=nz*A; c=(np.arange(n)+.5)*A; X,Y=np.meshgrid(c,c,indexing='ij')
    plan=(np.arange(n)[:,None]<WALL)|(np.arange(n)[None,:]<WALL); lip=(np.minimum(X,Y)<19)&(X+Y<100)|(X+Y<60)
    dom=np.repeat(plan[:,:,None],nz,2)|((X+Y<17)[:,:,None]); solid=np.repeat((X+Y<17)[:,:,None],nz,2)      # small fillet inside the corner
    for k in(0,1,nz-2,nz-1): dom[:,:,k]|=lip; solid[:,:,k]=lip
    i,j,k=np.argwhere(dom).T; ne=len(i); N=lambda i,j,k:(i*(n+1)+j)*(nz+1)+k; so=solid[i,j,k]; U_=np.maximum(X,Y)[i,j]
    en=np.stack([N(i,j,k),N(i+1,j,k),N(i+1,j+1,k),N(i,j+1,k),N(i,j,k+1),N(i+1,j,k+1),N(i+1,j+1,k+1),N(i,j+1,k+1)],1)
    un,inv=np.unique(en,return_inverse=True); en=inv.reshape(en.shape); nn=len(un); P=np.stack([un//(nz+1)//(n+1),un//(nz+1)%(n+1),un%(nz+1)],1)*A
    ed=(en[:,:,None]*3+np.arange(3)).reshape(ne,24); KE=ke(); T_=P[:,2]>H-A/2; top=np.where(T_)[0]; free=np.where((P[:,2]>A/2)&~T_)[0]; nf=len(free); c0=np.array([25.,25.,H])
    r=list((free[:,None]*3+np.arange(3)).ravel()); co=list(range(3*nf)); v=[1.]*(3*nf)
    for q in top:
        x,y,z=P[q]-c0
        for a,b,s in((0,0,1),(1,1,1),(2,2,1),(0,4,z),(0,5,-y),(1,3,-z),(1,5,x),(2,3,y),(2,4,-x)): r.append(3*q+a); co.append(3*nf+b); v.append(s)
    T=sp.csr_matrix((v,(r,co)),shape=(3*nn,3*nf+6)); nd=3*nf+6; m=3*nf
    F=np.zeros((nd,6)); F[m+2,0]=-275; F[m,1]=40; F[m+1,2]=40; F[m,3]=F[m+1,3]=28; F[m+3,4]=2500; F[m+4,5]=2500; w=np.array([.4,1,1,1,.7,.7])
    I=np.repeat(ed,24,1).ravel(); J=np.tile(ed,(1,24)).ravel(); S1,S2=PyPardisoSolver(mtype=11),PyPardisoSolver(mtype=11); e=np.full(nz,mean); c00=None; t0=time.time(); hist=[]
    for it in range(iters):
        sw=2.2 if it<20 else 1.4; es=gaussian_filter1d(e,2.5,mode='nearest'); q=1/(1+np.exp(np.clip((U_-es[k])/sw,-40,40))); p=np.where(so,1,q); dq=np.where(so,0,q*(1-q)/sw); E=1e-4+p**3
        K=(T.T@sp.csr_matrix((np.kron(E,KE.ravel()),(I,J)),shape=(3*nn,)*2)@T).tocsr(); K.sort_indices(); a=np.arange(m+3); U=np.zeros((nd,6)); U[a,:4]=S1.solve(K[:m+3,:m+3].tocsr(),F[a,:4]); U[:,4:]=S2.solve(K,F[:,4:])
        u=T@U; ce=np.stack([np.einsum('ij,jk,ik->i',u[ed,l],KE,u[ed,l]) for l in range(6)],1); cl=(E[:,None]*ce).sum(0); c00=cl.copy() if c00 is None else c00
        g=np.bincount(k,(3*p**2*(ce*w/c00).sum(1))*dq,nz); g[:2]=g[2]; g[-2:]=g[-3]          # the flanges themselves are fixed, so they give no signal
        g=gaussian_filter1d(g,2.5,mode='nearest'); g=(g+g[::-1])/2
        lo,hi=1e-12,1e6
        while (hi-lo)/(hi+lo)>1e-5:
            mm=np.sqrt(lo*hi); f=np.clip(e*(g/mm)**.35,np.maximum(emin,e-4),np.minimum(W,e+4)); lo,hi=(mm,hi) if f.mean()>mean else (lo,mm)
        hist.append((cl/c00*w).sum()); e=f
        if it%8==0 or it==iters-1: print(it,'%.4f'%hist[-1],'ends %.0f mid %.0f'%(e[2],e[nz//2]),'%.0f s'%(time.time()-t0),flush=True)
    np.savez('curve_%d.npz'%round(H),z=(np.arange(nz)+.5)*A,e=gaussian_filter1d(e,2.5,mode='nearest'),hist=hist); print('against a straight wing of the same weight:',np.round(cl/c00,3)); print([(round(a),round(b)) for a,b in zip((np.arange(nz)+.5)*A,e)][::6])
if __name__=='__main__': run(float(sys.argv[1]),float(sys.argv[2]))
