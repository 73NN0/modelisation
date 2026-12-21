"""Tete V18, volume seul : sections inclinees.
Chaque section relie un point du profil avant (F) a un point du profil arriere (B), plus haut : elle penche vers l'avant.
Le profil est donc impose. Seules la largeur et la forme laterale sont ajustees, sur la face et le trois quarts."""
import numpy as np,math,cv2,json,os,sys
from scipy.optimize import least_squares
from scipy.interpolate import PchipInterpolator as PC
PL=os.environ.get('PLANCHE','sources/Planche-tete-Mira.png')
it=np.interp;AX=244.5;PX=1086
p2f=lambda Y:it(Y,[489,643,757,830],[487,650,763,836]);q2f=lambda Y:it(Y,[490,642,759,830],[487,650,763,834])
f2p=lambda Y:it(Y,[487,650,763,836],[489,643,757,830]);f2q=lambda Y:it(Y,[487,650,763,834],[490,642,759,830])
_d=cv2.imread(PL);_m=np.abs(_d.astype(int)-np.median(_d[440:470].reshape(-1,3),0)).max(2)>40
def bord(a,b,Y):q=np.where(_m[int(round(float(Y))),a:b])[0];return q[0]+a,q[-1]+a
TR=1.3 # demi-trait : on vise le milieu du contour dessine
# ---- cibles, en Y de face
Yc=np.arange(496,763,3.)
face=np.array([(bord(100,400,Y)[1]-bord(100,400,Y)[0])/2-TR if Y<626 else it(Y,[626,640,650,662,680,690,702,708,714,720,726,732,737,745,750,756,760,763],[101.5,97,93,87,79.5,76,72,69,65.5,61,55.5,49,43,31.5,24,15,8,0])-TR for Y in Yc])
def g3(Y):
    y=float(f2q(Y));return it(y,[630,657,672],[551.,560,561])+TR if 628<y<672 else bord(500,800,y)[0]+TR
tqg=np.array([g3(Y) for Y in Yc]);tqd=np.array([bord(500,800,f2q(Y))[1]-TR if Y<628 else np.nan for Y in Yc])
# ---- profil impose : avant de base (sans nez ni levres), arriere
ys=np.arange(492,613,5);yb=np.arange(492,691,5)
pv=lambda Y,k:bord(930,1260,Y)[k]-PX+(TR if k==0 else -TR)
def rac(Y,v,c):# parabole au sommet
    f=PC(Y,(np.array(v,float)-c)**2);return lambda y:np.sqrt(np.maximum(f(np.clip(y,Y[0],Y[-1])),0))
FR_=PC(np.r_[p2f(ys),p2f(np.array([619,626,633,640,648,660,672,684,696,711,720,732,740,748,753,756]))],np.r_[[pv(Y,0) for Y in ys],np.array([968,970.5,974,977.8,980.5,981.5,981.5,981,980.5,982,985,989.8,991.4,991.6,994,999])-PX+TR])
top=rac(np.r_[487,p2f(ys)],np.r_[7,[pv(Y,0) for Y in ys]],7)
FR=lambda Y:np.where(Y<530,7-top(Y),FR_(np.maximum(Y,492)))
BK_=PC(np.r_[p2f(yb),p2f(np.array([700,710,722,735,750,765,780,792,800,808]))],np.r_[[pv(Y,1) for Y in yb],np.array([1155.5,1149,1144,1141.5,1141,1142.5,1146,1150,1154,1158.5])-PX-TR])
topb=rac(np.r_[487,p2f(yb[:12])],np.r_[7,[pv(Y,1) for Y in yb[:12]]],7)
BK=lambda Y:np.where(Y<530,7+topb(Y),BK_(np.maximum(Y,492)))
# reliefs du milieu : nez et levres, etroits (ils n'elargissent plus toute la section)
NZ=PC(p2f(np.array([640,652,660,666,672,678,682,685,689,693,697,701,703.,706,709,711.5,714,717,720,723,727,732])),[0,0,3.5,8,13,18.6,21.9,23.4,19.8,14.3,9.3,7.2,7.2,7.6,8.0,5.6,.8,.3,1.8,3.4,1.8,.2])
def relief(x,Y):
    ax=np.abs(x);nw=it(Y,p2f(np.array([655,672,686,697,702,712,722])),[5.5,6.5,8.2,8.5,9,15,14]);b=NZ(np.clip(Y,645,737))*np.exp(-(ax/nw)**1.9)
    G=lambda v,c,s:np.exp(-((v-c)/s)**2)
    return b-5.5*G(ax,27,11)*G(Y,647,11)      # orbite legere, cote nez : n'atteint pas le contour
# ---- parametres des sections, donnes selon le Y du point avant
KY=np.array([487,545,600,632,655,680,705,728,748,763.]);KR=np.array([.2,.4,.6,.8,.93])
ell=(1-KR**2)**.5
tri=np.array([.955,.835,.68,.47,.26]) # cotes creuses vers l'avant
mel=np.array([0,0,.1,.5,.8,1,1,1,1,1.])[:,None];H0=ell*(1-mel)+tri*mel
YB=PC([487,560,600,650,690,720,745,763],[487,556,590,627,655,675,685,690]);YS=PC([487,560,600,650,690,720,745,763],[487,558,594,638,668,685,695,701])
DS=PC([487,560,650,763],[7,10,10,2]);LS=PC([487]+list(Yc[Yc<760]),np.r_[0,face[Yc<760]**2])
WL=lambda Y:np.sqrt(np.maximum(LS(np.minimum(Y,757)),0))
def lire(p):
    n=len(KY);return p[:n*5].reshape(n,5),p[n*5:n*6],p[n*6:n*6+3]
def coupe(Yf,r,H,dw,be,av=None):
    """demi-section avant : r=x/w de 0 a 1 -> x,d,Y"""
    h=np.array([float(PC(KY,H[:,k])(Yf)) for k in range(5)]);w=WL(YS(Yf))*(1+float(PC(KY,dw)(Yf)))
    f=PC(np.r_[-.2,0,KR,1],np.r_[h[0],1,h,0]) ;hh=np.where(r<=0,1,f(r));q=1-hh
    # V19 : au-dela de R0, la courbe finit parallele au cote du crane (plus de cassure avec l'arriere). r<R0 inchange
    k=r>R0
    if k.any():
        q0=1-float(f(R0));m=-float(f(R0,1));cq=min(.96,q0+m*(1-R0));t=(np.arcsin(r[k])-math.asin(R0))/(math.pi/2-math.asin(R0));r=r.copy();q=q.copy()
        r[k]=(1-t)**2*R0+2*t*(1-t)+t*t;q[k]=(1-t)**2*q0+2*t*(1-t)*cq+t*t
    b=float(it(Yf,[680,712,740,763],[0,be[0],be[1],be[2]]));fr=q*(1-b)+b*q**5
    dF=FR(Yf);dS=DS(Yf);return w*r,dF+(dS-dF)*q,Yf+(YS(Yf)-Yf)*fr
def arriere(Yf,a,dw):
    w=WL(YS(Yf))*(1+float(PC(KY,dw)(Yf)));dS=DS(Yf);q=np.sin(a);return w*np.cos(a),dS+(BK(YB(Yf))-dS)*q,YS(Yf)+(YB(Yf)-YS(Yf))*q
R0=.86
RR=np.sin(np.linspace(0,1,18)*np.pi/2);AR=np.linspace(0,np.pi/2,11)[1:]
YF=np.r_[487.4,489,492,497,504,513,524,537,551,566,581,596,609,621,632,642,652,662,672,682,692,701,710,719,727,735,742,749,755,759.5,763]
def grille(p):
    H,dw,be=lire(p);o=[]
    for y in YF:
        a=coupe(y,RR,H,dw,be);b=arriere(y,AR,dw);o.append(np.c_[np.r_[a[0],b[0]],np.r_[a[1],b[1]],np.r_[a[2],b[2]]])
    return np.array(o)
def silh(P,az,Y):
    """bord gauche et droit de la silhouette, par ligne, moities miroir comprises"""
    c,s=math.cos(az),math.sin(az);U=[P[...,0]*c+P[...,1]*s,-P[...,0]*c+P[...,1]*s];lo=np.full(len(Y),1e3);hi=-lo;Z=P[...,2]
    for u in U:
        for A,B in((np.s_[:-1],np.s_[1:]),(np.s_[:,:-1],np.s_[:,1:])):
            z0,z1,u0,u1=[q.ravel() for q in(Z[A],Z[B],u[A],u[B])]
            t=(Y[:,None]-z0)/np.where(abs(z1-z0)<1e-6,1e-6,z1-z0);v=np.where((t>=0)&(t<=1),u0+(u1-u0)*t,np.nan)
            lo=np.fmin(lo,np.nanmin(np.c_[v,np.full(len(Y),1e3)],1));hi=np.fmax(hi,np.nanmax(np.c_[v,np.full(len(Y),-1e3)],1))
    return lo,hi
def ajuste(deg):
    az=math.radians(deg);p0=np.r_[H0.ravel(),np.zeros(len(KY)),.25,.4,.5]
    def res(z,brut=False):
        p,x0=z[:-1],z[-1]*100;P=grille(p);_,h0=silh(P,0,Yc);l,h=silh(P,az,Yc);e1=h0-face;e2=l+x0-tqg;e3=(h+x0-tqd);e3=e3[~np.isnan(e3)]
        if brut:return e1,e2,e3
        H,dw,be=lire(p);dH=H-H0;M=np.c_[np.ones(len(KY)),H,np.zeros(len(KY))]
        return np.r_[e1,e2*1.2,e3*.7,dH.ravel()*6,np.diff(dH,axis=0).ravel()*14,np.diff(M,2,axis=1).ravel()*11,np.maximum(0,np.diff(M,axis=1)+.02).ravel()*200,dw*60,np.diff(dw)*60,(be-[.25,.4,.5])*6]
    s=least_squares(res,np.r_[p0,6.575],max_nfev=14,x_scale=np.r_[np.full(50,.05),np.full(10,.02),np.full(3,.2),.03]);return s.x,res(s.x,True)
if __name__=='__main__':
    # reperes places sur le modele (profil + face), vus de trois quarts : (x, d, X du dessin)
    rep=dict(nez=(0,-128,571.7),bouche=(1,-108,602),menton=(0,-92,600),iris_proche=(46,-78,645),iris_loin=(-46,-78,571.7),oreille=(103,26,740),cou=(0,18,683.5))
    best=None
    for deg in [float(q) for q in sys.argv[1:]]:
        z,(a,b,c)=ajuste(deg);x0=z[-1]*100;t=math.radians(deg)
        R={k:round(x*math.cos(t)+d*math.sin(t)+x0-X,1) for k,(x,d,X) in rep.items()}
        rm=lambda e:f'{np.sqrt((e**2).mean()):.1f}/{abs(e).max():.1f}'
        print(deg,'x0 %.1f'%x0,'| rms/max face',rm(a),'3q avant',rm(b),'3q arriere',rm(c),'| reperes',R)
        json.dump(list(z),open(f'sec{int(deg)}.json','w'))
