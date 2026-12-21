import sys,rendu,pickle,math;from rendu import *
import sections as sc
from poids import applique
S_=.2258/276;d=sc._d;bg=tuple(float(q) for q in np.median(d[440:470].reshape(-1,3),0));smp=int(sys.argv[1]);N=int(sys.argv[2]);TOUT=dict(rendu.M);CLE=pickle.load(open('cles.pkl','rb'));H=330.;Y0=652
def modele(a):
    R=applique(TOUT,CLE,a);rendu.M.clear()
    for k,e in TOUT.items():
        if k in CLE or k.split('.')[0] in('Corps','Oreille','Pli oreille','Cou ombre','Cou trait','Nez eclat','Narine','Levre haut','Levre bas','Bouche'):q=list(e);q[0]=R[k];rendu.M[k]=tuple(q)
    return shoot('_v',a,(0,-.0156,1.502+(763-Y0)*S_),H*S_,(N,N),smp=smp,ligne=.0017,bg=bg)
def dessin(a):
    x0,mp={0:(244.5,lambda y:y),38:(656.8,sc.f2q),90:(1086,sc.f2p)}[a];yy,xx=np.mgrid[0:N,0:N].astype(np.float32);U=(xx+.5)*H/N-H/2;V=(yy+.5)*H/N-H/2+Y0
    r=cv2.remap(d,U+np.float32(x0),mp(V).astype(np.float32),cv2.INTER_CUBIC,borderValue=bg);r[V<484.5]=bg;return r
AN=[0,20,38,55,72,90];w=400;UC={0:0,20:-8,38:-25,55:-40,72:-52,90:-62}
def loupe(i,a,mir=False): # bande des yeux
    c=UC[abs(a)]*(1 if a>=0 else -1)*(-1 if mir else 1);L=190.;h=96.;p=lambda q:int(round(q*N/H));x=p(c+H/2-L/2);y=p(642-Y0+H/2-h/2);b=np.full((N,3*N,3),bg,np.uint8);b[:,N:2*N]=i;return cv2.resize(b[y:y+p(h),N+x:N+x+p(L)],(w,int(w*h/L)),interpolation=cv2.INTER_AREA)
R={a:modele(a) for a in AN+[-q for q in AN[1:]]};R[-0.0]=R[0];D={a:dessin(a) for a in(0,38,90)};vide=np.full((w,w,3),bg,np.uint8);hl=int(w*96/190.);ve=vide[:hl];pt=lambda i:cv2.resize(i,(w,w),interpolation=cv2.INTER_AREA)
L=[]
for s in(1,-1):
    dr=lambda a:D[a] if s>0 else D[a][:,::-1]
    L+=[np.hstack([pt(dr(a)) if a in D else vide for a in AN]),np.hstack([pt(R[s*a]) for a in AN]),np.hstack([loupe(dr(a),s*a) if a in D else ve for a in AN]),np.hstack([loupe(R[s*a],s*a) for a in AN])]
o=np.vstack(L);y=0
for n,l in enumerate(L):
    for j,a in enumerate(AN):
        if n%4==1:cv2.putText(o,f'{"+" if n<4 and a else "-" if a else ""}{a} deg',(j*w+10,y+24),0,.6,(60,60,60),2,cv2.LINE_AA)
        if n%4 in(0,2) and a in D:cv2.putText(o,'dessin'+(' (miroir)' if n>=4 else ''),(j*w+10,y+20),0,.5,(60,60,60),1,cv2.LINE_AA)
    y+=l.shape[0]
cv2.putText(o,'Camera a la gauche de Mira',(1*w+10,30),0,.6,(60,60,60),2,cv2.LINE_AA);cv2.putText(o,'Camera a sa droite',(1*w+10,30+o.shape[0]//2),0,.6,(60,60,60),2,cv2.LINE_AA)
cv2.imwrite('Mira-V21-regard.png',o)
if len(sys.argv)>3:cv2.imwrite('vu.png',np.vstack([L[0],L[1],L[2],L[3]]))
