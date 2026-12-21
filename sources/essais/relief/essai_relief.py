"""Essai : garder le relief de la sculpture Tripo avec peu de triangles.

Depuis la racine du dépôt, avec sources/lourds/mira-tipo.glb en place :
    python3 sources/essais/relief/essai_relief.py
Demande numpy, scipy, opencv, pillow. Environ deux minutes. Écrit essai-relief.png ici.
"""
import json
import pathlib
import struct

import cv2
import numpy as np

ICI = pathlib.Path(__file__).resolve().parent
R = ICI.parents[2]

def load(f):
    b=open(f,'rb').read();n=struct.unpack('<I',b[12:16])[0];j=json.loads(b[20:20+n]);bin=b[20+n+8:]
    p=j['meshes'][0]['primitives'];V=[];T=[];off=0
    for q in p:
        def acc(i):
            a=j['accessors'][i];v=j['bufferViews'][a['bufferView']];o=v.get('byteOffset',0)+a.get('byteOffset',0)
            t={5126:'<f4',5125:'<u4',5123:'<u2'}[a['componentType']];c={'SCALAR':1,'VEC3':3}[a['type']]
            assert not v.get('byteStride') or v['byteStride']==12
            return np.frombuffer(bin,t,a['count']*c,o).reshape(-1,c)
        v=acc(q['attributes']['POSITION']);V.append(v);T.append(acc(q['indices']).reshape(-1,3).astype(int)+off);off+=len(v)
    return np.vstack(V).astype(float),np.vstack(T)
def rast(V,T,N,x0,x1,z0,z1,p):
    W=int(round((x1-x0)/p));H=int(round((z1-z0)/p));D=np.full((H,W),-9.);Q=np.zeros((H,W,3))
    a=V[T];u=(a[:,:,0]-x0)/p;v=(z1-a[:,:,1])/p;k=np.where((u.max(1)>0)&(u.min(1)<W)&(v.max(1)>0)&(v.min(1)<H))[0]
    for t in k:
        U,Y=u[t],v[t];X0,X1=max(0,int(np.ceil(U.min()-.5))),min(W-1,int(np.floor(U.max()-.5)));Y0,Y1=max(0,int(np.ceil(Y.min()-.5))),min(H-1,int(np.floor(Y.max()-.5)))
        if X1<X0 or Y1<Y0:continue
        q=(Y[1]-Y[2])*(U[0]-U[2])+(U[2]-U[1])*(Y[0]-Y[2])
        if abs(q)<1e-12:continue
        xx,yy=np.meshgrid(np.arange(X0,X1+1)+.5,np.arange(Y0,Y1+1)+.5)
        l=((Y[1]-Y[2])*(xx-U[2])+(U[2]-U[1])*(yy-Y[2]))/q;m=((Y[2]-Y[0])*(xx-U[2])+(U[0]-U[2])*(yy-Y[2]))/q;n=1-l-m
        z=l*a[t,0,2]+m*a[t,1,2]+n*a[t,2,2];s=D[Y0:Y1+1,X0:X1+1];ok=(l>=-1e-6)&(m>=-1e-6)&(n>=-1e-6)&(z>s);s[ok]=z[ok]
        nn=l[...,None]*N[T[t,0]]+m[...,None]*N[T[t,1]]+n[...,None]*N[T[t,2]];Q[Y0:Y1+1,X0:X1+1][ok]=nn[ok]
    return D,Q/np.maximum(np.linalg.norm(Q,axis=2,keepdims=True),1e-9)
def nor(V,T):
    # soude par position, puis moyenne pondérée par l'aire
    _,i=np.unique(np.round(V,6),axis=0,return_inverse=True);i=i.ravel();f=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]]);n=np.zeros((i.max()+1,3))
    for k in range(3):np.add.at(n,i[T[:,k]],f)
    n=n[i];return n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-12)
L=np.array([-.78,.3,.55]);L/=np.linalg.norm(L)
def gris(D,Q):
    o=np.clip(Q@L,0,1)*205+40;o[D<-5]=45;return o.astype(np.uint8)
def grille(xs,zs,D,Q,x0,z1,p):
    # sommets posés sur la sculpture ; deux façons de donner les normales
    X,Z=np.meshgrid(xs,zs);u=((X-x0)/p-.5).astype('f4');v=((z1-Z)/p-.5).astype('f4')
    d=cv2.remap(D.astype('f4'),u,v,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);q=cv2.remap(Q.astype('f4'),u,v,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    V=np.dstack([X,Z,d]).reshape(-1,3).astype(float);n,m=len(zs),len(xs);T=[]
    for i in range(n-1):
        for j in range(m-1):
            a=i*m+j;T+=[(a,a+1,a+m),(a+1,a+m+1,a+m)]
    return V,np.array(T),q.reshape(-1,3)
def serre(a,b,c,fin,gros,r):
    # pas fin près de c, qui grandit ensuite jusqu'au pas gros
    s=[c]
    for sg in(1,-1):
        x=c
        while a<x<b:
            t=min(1,abs(x-c)/r);x+=sg*(fin+(gros-fin)*t);s.append(min(max(x,a),b))
    return np.unique(np.round(s,6))
def glb(f,nom):
    b=open(f,'rb').read();n=struct.unpack('<I',b[12:16])[0];j=json.loads(b[20:20+n]);bb=b[28+n:];V=[];T=[];o=0
    for nd in j['nodes']:
        if nd.get('name')!=nom:continue
        for q in j['meshes'][nd['mesh']]['primitives']:
            def acc(i):
                a=j['accessors'][i];w=j['bufferViews'][a['bufferView']];return np.frombuffer(bb,{5126:'<f4',5125:'<u4',5123:'<u2'}[a['componentType']],a['count']*{'SCALAR':1,'VEC3':3}[a['type']],w.get('byteOffset',0)+a.get('byteOffset',0))
            v=acc(q['attributes']['POSITION']).reshape(-1,3);V.append(v);T.append(acc(q['indices']).reshape(-1,3).astype(int)+o);o+=len(v)
    return np.vstack(V).astype(float),np.vstack(T)

p=.0005  # un point mesuré tous les demi-millimètres
def norme(f):
    # met à 1,77 m, semelle à 0
    V,T=load(f);V=V*(1.77/np.ptp(V[:,1]));V[:,1]-=V[:,1].min();return V,T
_M={'HD':norme(R/'sources/lourds/mira-tipo.glb'),'25K':norme(R/'sources/tripo/mira-25000.glb'),'V21':glb(R/'modele/mira.glb','Corps')}
O={n:{k:rast(V,T,nor(V,T),*r,p) for k,(V,T) in _M.items()} for n,r in (('ventre',(-.10,.09,1.09,1.27)),('coude',(-.225,-.115,1.10,1.32)))}
from PIL import Image,ImageDraw,ImageFont
# Sans DejaVu sur la machine, la police par défaut de Pillow la remplace
def f(s,b=0):
    try:return ImageFont.truetype('DejaVuSans'+('-Bold' if b else '')+'.ttf',s)
    except OSError:return ImageFont.load_default(s)
from scipy.spatial import Delaunay
def suivi(D,Q,b,r,ntri,g):
    # part d'une grille large, puis ajoute chaque point là où la lumière est la plus fausse
    J=lambda P:(((P[:,0]-r[0])/p-.5).astype('f4')[None],((r[3]-P[:,1])/p-.5).astype('f4')[None])
    X,Y=np.meshgrid(np.linspace(b[0],b[1],round((b[1]-b[0])/g)+1),np.linspace(b[2],b[3],round((b[3]-b[2])/g)+1));P=np.c_[X.ravel(),Y.ravel()]
    c=lambda A:A[int(round((r[3]-b[3])/p)):int(round((r[3]-b[2])/p)),int(round((b[0]-r[0])/p)):int(round((b[1]-r[0])/p))]
    G=cv2.GaussianBlur(c(Q),(0,0),1.2)
    while 1:
        T=Delaunay(P).simplices;a,e=J(P);z=cv2.remap(D.astype('f4'),a,e,1).ravel();q=cv2.remap(Q.astype('f4'),a,e,1)[0];V=np.c_[P,z].astype(float)
        n=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]])[:,2];T[n<0]=T[n<0][:,::-1]
        if len(T)>=ntri:return V,T,q
        E=np.linalg.norm(rast(V,T,q,*b,p)[1]-G,axis=2);E=cv2.GaussianBlur(E,(0,0),2)
        for x,y in((P-[b[0],0])/p*[1,0]+(np.c_[P[:,1]*0,b[3]-P[:,1]])/p):cv2.circle(E,(int(x),int(y)),4,0,-1)
        i,j=np.unravel_index(E.argmax(),E.shape);P=np.vstack([P,[b[0]+(j+.5)*p,b[3]-(i+.5)*p]])
Z={'ventre':((-.10,.09,1.09,1.27),(-.068,.066,1.112,1.232),(-.0025,1.145),2.8),'coude':((-.225,-.115,1.10,1.32),(-.178,-.142,1.142,1.190),(-.163,1.167),7.8)}
W=5*385+20;I=Image.new('RGB',(W,1110),(252,246,236));d=ImageDraw.Draw(I);y=78
d.text((14,10),"Peut-on garder le relief de la sculpture avec peu de triangles ?",font=f(27,1),fill=(20,50,45))
d.text((14,46),"Même zone, même échelle, même lumière dans chaque ligne.",font=f(17),fill=(80,90,85))
for n,(r,b,c,s) in Z.items():
    D,Q=O[n]['HD'];cr=lambda A:A[int(round((r[3]-b[3])/p)):int(round((r[3]-b[2])/p)),int(round((b[0]-r[0])/p)):int(round((b[1]-r[0])/p))]
    V,T,q=grille(serre(b[0],b[1],c[0],.003,.015,.035),serre(b[2],b[3],c[1],.003,.015,.035),D,Q,r[0],r[3],p)
    A=suivi(D,Q,b,r,len(T),.018 if n=='ventre' else .009)
    im=[cr(gris(*O[n][k])) for k in('HD','25K','V21')]+[gris(*rast(V,T,nor(V,T),*b,p)),gris(*rast(A[0],A[1],A[2],*b,p))]
    if n=='coude':im[2]=None
    t=[l for l in({'ventre':('43 215','190','153'),'coude':('4 983','42','32')}[n])]+[str(len(T)),str(len(A[1]))]
    for k,(g,l) in enumerate(zip(im,['Sculpture HD','Tripo 25 000','Mira V21','Essai A : grille resserrée','Essai B : points sur les plis'])):
        if g is None:
            d.text((12+k*385,y),l,font=f(19,1),fill=(20,50,45));d.text((12+k*385,y+30),"bras placé autrement :\npas comparable ici",font=f(16),fill=(80,90,85));continue
        h=int(385*.985*g.shape[0]/g.shape[1]);g=cv2.resize(g,(375,min(h,520)) if h<=520 else (375,h),interpolation=cv2.INTER_CUBIC);I.paste(Image.fromarray(g).convert('RGB'),(12+k*385,y+52))
        d.text((12+k*385,y),l,font=f(19,1),fill=(20,50,45));d.text((12+k*385,y+25),t[k]+' triangles ici',font=f(16),fill=(80,90,85))
    y+=52+h+16
d.text((14,y),"Dépôts sur la vue de face seulement. B copie aussi la lumière de la sculpture. Ce n'est pas encore un modèle : ni anneaux raccordés, ni pliure testée.".replace('Dépôts','Points posés'),font=f(17),fill=(140,40,30))
I.crop((0,0,W,y+34)).save(ICI/'essai-relief.png');print(I.size,y)
