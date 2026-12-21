import numpy as np,cv2
def rendre(P,F,ang,c,k,taille,fil=False,aa=2,lum=(-.45,-.65,.6),coul=(178,174,172),teinte=None,trait=(60,50,45)):
    """peintre + Lambert. c : pixel du point (0,0,0), k : px par unite. teinte : couleur par face"""
    w,h=taille;im=np.zeros((h*aa,w*aa,4),np.uint8);a=np.radians(ang);V=np.asarray(P,float).reshape(-1,3)
    u=V[:,0]*np.cos(a)+V[:,1]*np.sin(a);d=-V[:,0]*np.sin(a)+V[:,1]*np.cos(a);z=V[:,2]
    Q=np.c_[c[0]+u*k,c[1]-z*k]*aa;W=np.c_[u,d,z];L=np.array(lum)/np.linalg.norm(lum);T=[(f[0],f[1],f[2],f[-1]) for f in F];T=np.array(T)
    n=np.cross(W[T[:,2]]-W[T[:,0]],W[T[:,3]]-W[T[:,1]]);n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-12
    N=np.zeros_like(W);[np.add.at(N,T[:,i],n) for i in range(4)];N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
    for f in np.argsort(-W[T].mean(1)[:,1]):
        s=1 if n[f,1]<=0 else -1
        l=.35+.65*max(0,s*(n[f]@L if fil else N[T[f]].mean(0)@L));b=coul if teinte is None or teinte[f] is None else teinte[f]
        p=Q[list(F[f])].astype(np.int32);cc=tuple(int(min(255,q*l*1.25)) for q in b)
        cv2.fillPoly(im,[p],(*cc,255));cv2.polylines(im,[p],True,(*trait,255) if fil else (*cc,255),1,cv2.LINE_AA if fil else 8)
    return cv2.resize(im,(w,h),interpolation=cv2.INTER_AREA)
def poser(fond,im,al=1.):
    a=im[...,3:]/255.*al;return (fond*(1-a)+im[...,:3]*a).astype(np.uint8)
def tampon(P,F,ang,c,k,taille,teinte,aa=2,lum=(-.45,-.65,.6),coul=(178,174,172)):
    """vrai tampon de profondeur, pour deux surfaces presque confondues"""
    w,h=taille[0]*aa,taille[1]*aa;a=np.radians(ang);V=np.asarray(P,float);im=np.zeros((h,w,4),np.uint8);Z=np.full((h,w),1e9)
    W=np.c_[V[:,0]*np.cos(a)+V[:,1]*np.sin(a),-V[:,0]*np.sin(a)+V[:,1]*np.cos(a),V[:,2]];X=(c[0]+W[:,0]*k)*aa;Y=(c[1]-W[:,2]*k)*aa;L=np.array(lum)/np.linalg.norm(lum)
    T=[(f[0],f[i],f[i+1],n) for n,f in enumerate(F) for i in range(1,len(f)-1)];N=np.zeros_like(W);nn=[]
    for p,q,r,_ in T:
        n=np.cross(W[q]-W[p],W[r]-W[p]);nn.append(n);N[[p,q,r]]+=n
    N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-12
    for p,q,r,f in T:
        i=[p,q,r];x0,x1=max(0,int(X[i].min())),min(w-1,int(X[i].max())+1);y0,y1=max(0,int(Y[i].min())),min(h-1,int(Y[i].max())+1)
        D=(Y[q]-Y[r])*(X[p]-X[r])+(X[r]-X[q])*(Y[p]-Y[r])
        if x1<=x0 or y1<=y0 or abs(D)<1e-9:continue
        gy,gx=np.mgrid[y0:y1+1,x0:x1+1];A=((Y[q]-Y[r])*(gx-X[r])+(X[r]-X[q])*(gy-Y[r]))/D;B=((Y[r]-Y[p])*(gx-X[r])+(X[p]-X[r])*(gy-Y[r]))/D;C=1-A-B
        z=A*W[p,1]+B*W[q,1]+C*W[r,1];ok=(A>=0)&(B>=0)&(C>=0)&(z<Z[y0:y1+1,x0:x1+1])
        n=A[...,None]*N[p]+B[...,None]*N[q]+C[...,None]*N[r];l=n@L*np.where(n[...,1]>0,-1,1);l=(.35+.65*np.clip(l,0,1))*1.25
        co=np.array(teinte[f] or coul);Z[y0:y1+1,x0:x1+1][ok]=z[ok];im[y0:y1+1,x0:x1+1][ok]=np.c_[np.clip(co*l[ok][:,None],0,255),np.full(ok.sum(),255)]
    return cv2.resize(im,taille,interpolation=cv2.INTER_AREA)
