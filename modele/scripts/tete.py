# ============ TETE V18, etape 1 : volume seul (crane, visage, cou, oreilles), sections inclinees de sections.py
import json;import sections as sc
from sections import p2f,relief,PC
S_=.2258/276;PX=1086;it=np.interp
W3=lambda x,d,Y:np.array((x*S_,d*S_-.0156,1.502+(763-Y)*S_))
z_=np.array(json.load(open('sec38.json')));G0=sc.grille(z_[:-1]) # sections x points (x,d,Y), moitie gauche
def tour(h):return np.vstack([h,(h*np.array([-1,1,1]))[-2:0:-1]]) # demi-section -> anneau ferme
nf_=len(sc.RR)
R=[]
for h in G0:
    h=h.copy();h[:nf_,1]-=relief(h[:nf_,0],h[:nf_,2])*np.clip((1-sc.RR**2)*3,0,1);R.append(h)
# dessous de la machoire puis cou : l'anneau du menton rejoint une ellipse de cou, puis suit le dessin
NF=PC(p2f(np.array([735,745,755,768,780,792,802,812,822])),np.array([1048,1051,1056.5,1059,1062,1065,1066.5,1069,1071])-PX+1.3)
NW=PC([700,744,780,786,792,798,804,810,816,822,834],[41,39.8,39.6,40.2,41.6,44,47.2,52.4,59.5,70,83]) # largeur du dessin, evasee vers les epaules
_nb=PC(p2f(np.array([768,780,792,804,822])),np.array([1143,1146,1149.5,1151.5,1152.5])-PX-1.3)
nuque=lambda Y:np.where(np.asarray(Y)<p2f(774.),sc.BK(Y),_nb(np.clip(Y,p2f(768.),p2f(822.))))
def ncou(Ys_):
    o=[]
    for i,Y in enumerate(Ys_):
        a,b=float(NF(max(Y,741))),float(nuque(Y));c=(a+b)/2;w=float(NW(max(Y,700)))
        if i<nf_:r=sc.RR[i];o.append((w*r,c-(c-a)*math.sqrt(max(0,1-r*r)),Y))
        else:q=sc.AR[i-nf_];o.append((w*math.cos(q),c+(b-c)*math.sin(q),Y))
    return np.array(o)
n_h=R[-1].shape[0];u=np.linspace(0,1,n_h);JY=p2f(np.array([754.]))[0]
Y0=np.r_[JY+(737-JY)*sc.RR**2,737+(726-737)*np.sin(sc.AR)];N0=ncou(Y0);J=R[-1];rows=[J]
pf=PC([1001+1.3,1015,1030,1046,1056.5+1.3],p2f(np.array([757,755.5,750,745,755.]))) # profil du dessous
for t in(.10,.35,.65,.88):
    q=J+(N0-J)*t;w_=np.r_[np.zeros(nf_),np.sin(sc.AR)**3];q[:,1]+=w_*(sc.BK(q[:,2])-q[:,1]);k=np.r_[1-sc.RR**2,np.zeros(len(sc.AR))]**2;q[:,2]+=k*(float(pf(q[0,1]+PX))-q[0,2]);rows.append(q)
rows.append(N0)
# base : l'anneau d'epaules du corps (EPAULE, 36 sommets, 0 devant) est la cible ; le cou finit exactement dessus
ep=np.c_[EPAULE[:,0]/S_,(EPAULE[:,1]+.0156)/S_,763-(EPAULE[:,2]-1.502)/S_]
ix=np.r_[np.arcsin(np.clip(sc.RR,0,1))/(np.pi/2)*9,9+sc.AR/(np.pi/2)*9];EP=np.c_[[np.interp(ix,np.arange(19),ep[:19,q]) for q in range(3)]].T
for t in(.12,.26,.40,.52,.62,.70,.77,.83,.89,.95):
    q=ncou(Y0+(EP[:,2]-Y0)*t);m=np.clip((t-.45)/.55,0,1)**4;rows.append(q+(EP-q)*m)
rows=[tour(h) for h in rows]
# raccord derriere l'oreille : l'arriere de la machoire se fond dans la nuque (lissage local, avant et cotes intacts)
A3=np.array([h[:n_h] for h in R]+[h[:n_h] for h in rows[1:]]);nr=len(R);wa=np.r_[np.zeros(nf_),np.clip((np.sin(sc.AR)-.05)/.45,0,1)];wr=np.clip((np.arange(len(A3))-(nr-13))/5,0,1)*np.clip((nr+9-np.arange(len(A3)))/3,0,1);wf_=np.r_[.5*np.clip((np.arange(nf_)-(nf_-4))/3,0,1),np.ones(len(sc.AR))];sj=(np.arange(len(A3))>nr)[:,None] # sous la machoire, le lissage deborde un peu vers l'avant
WW=(wr[:,None]*np.where(sj,np.maximum(wa,wf_*.8)[None],wa[None]))[...,None]
for _ in range(60):
    B3=np.concatenate([A3,A3[:,-2:-1]*np.array([-1,1,1])],1);m_=A3.copy();m_[1:-1,1:]=(A3[:-2,1:]+A3[2:,1:]+B3[1:-1,:-2]+B3[1:-1,2:])/4;A3=A3+.6*WW*(m_-A3);A3[:,-1,0]=0
    k=WW[:,-1,0]>0;k&=np.arange(len(A3))<nr+7;A3[k,-1,1]=nuque(A3[k,-1,2])
# anneaux ajoutes entre nez et menton : ils ne servent qu'au milieu (levres), 3 px au plus
def sect(y):
    H,dw,be=sc.lire(z_[:-1]);a=np.c_[sc.coupe(y,sc.RR,H,dw,be)];a[:,1]-=relief(a[:,0],a[:,2])*np.clip((1-sc.RR**2)*3,0,1);return a
YL=list(sc.YF);A4=[];wt4=[];dmax=0
ab=np.r_[np.zeros(nf_),np.sin(sc.AR)];wt=[ab*np.clip((y-640)/123,0,1)*.7 for y in YL]
for i in range(nr):
    A4.append(A3[i]);wt4.append(wt[i])
    for y in(697,705.5,713,715.5,721.5,724,729.5,732):
        if i<nr-1 and YL[i]<y<YL[i+1]:
            t=(y-YL[i])/(YL[i+1]-YL[i]);n_=A3[i]*(1-t)+A3[i+1]*t;de=sect(y)-(sect(YL[i])*(1-t)+sect(YL[i+1])*t);l_=np.linalg.norm(de,axis=1,keepdims=True);de*=np.minimum(1,3/np.maximum(l_,1e-9))*np.clip((.80-sc.RR)/.25,0,1)[:,None]
            n_[:nf_]+=de;dmax=max(dmax,np.linalg.norm(de,axis=1).max());A4.append(n_);wt4.append(wt[i]*(1-t)+wt[i+1]*t)
print('levres : deplacement max %.2f px'%dmax)
A3=np.concatenate([np.array(A4),A3[nr:]]);nr=len(A4);wt=wt4
R=list(A3[:nr]);rows=[tour(h) for h in np.concatenate([A3[nr-1:nr],A3[nr:]])]
# un seul maillage tete + cou ; 'tip' = part de vraie normale dans le shader (0 visage, 1 cou), progressive derriere l'oreille
wt+=[np.maximum(t,1-ab) if n else np.maximum(.75,1-ab) for n,t in enumerate((.75,.85,.92,.97,1.))]+[np.ones(n_h)]*10
sym=lambda h:np.r_[h,h[-2:0:-1]]
v,f=grid([[W3(*p) for p in tour(h)] for h in R]+[[W3(*p) for p in h] for h in rows[1:]],True,True,False)
# couture : derniere rangee (54) -> anneau du corps (36), memes positions que le corps
n0_=2*n_h-2;a0=len(v)-n0_;b0=len(v);v=v+[np.array(p) for p in EPAULE];ia=np.r_[ix,36-ix[-2:0:-1],36.];i=j=0
while i<n0_ or j<36:
    if j>=36 or(i<n0_ and ia[i+1]<=j+1):f.append((a0+i,b0+j%36,a0+(i+1)%n0_)[::-1]);i+=1
    else:f.append((a0+i%n0_,b0+j,b0+(j+1)%36)[::-1]);j+=1
wt.append(None)
FB=BVHTree.FromPolygons([Vec(p) for p in v],f);TETE=(np.array(v),f,np.concatenate([sym(h) for h in wt[:-1]]+[np.ones(36)]))
def res(P,n):
    P=cr(P,8);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P[:,:2],axis=0),axis=1))];q=np.linspace(0,L[-1],n);return np.c_[[np.interp(q,L,P[:,i]) for i in range(P.shape[1])]].T
def lat(d,Y): # demi-largeur du crane a cette profondeur
    h=FB.ray_cast(Vec(W3(400,d,Y)),Vec((-1,0,0)))[0];return h[0]/S_ if h else 40.
# ombre du cou : V sous le menton, symetrique, peinte sur le maillage (rangees nr.. = dessous de machoire, nr+4 = pli)
C3=A3[:,:nf_+4].copy()
def sur(i,Y): # point de la colonne i a la hauteur Y, sous le pli
    c=C3[nr+4:,i];return np.array([it(Y,c[:,2],c[:,q]) for q in range(3)])
def peau(p,o):
    q=W3(*p);h_=FB.find_nearest(Vec(q));n=np.array(h_[1]);c=W3(0,20,p[2]);n=n if n@(q-c)>0 else -n;return q+n*o*S_
def voile(name,mat,cols,debut,bas,o,m=7):
    for s in(1,-1):
        G_=[]
        for i in cols:
            c=C3[nr-1:nr+4,i] if 0 else C3[nr-1:nr+5,i];u=np.linspace(debut(i),5,6);h_=[np.array([it(t,np.arange(6),c[:,q]) for q in range(3)]) for t in u];Yb=max(bas(i),c[5,2]+.05);h_+=[sur(i,Y) for Y in np.linspace(c[5,2],Yb,m)[1:]]
            G_.append([peau(p,o)*np.array((s,1,1)) for p in h_])
        v_,f_=grid(G_,False);add(name,v_,f_,mat,line=0)
rx=lambda i:abs(C3[nr+7,i,0])/39.
voile('Cou ombre','peau_o',range(nf_),lambda i:.35+4.65*np.clip((i-11)/6,0,1)**1.3,lambda i:C3[nr+4,i,2]+(786.5-34.5*rx(i)-C3[nr+4,i,2])*np.clip((nf_-1-i)/4,0,1),.45)
voile('Cou trait','trait',range(14),lambda i:3+2*np.clip((i-2)/5,0,1),lambda i:C3[nr+4,i,2]+(773.5-31*rx(i)-C3[nr+4,i,2])*np.clip((13-i)/5,0,1),.8,4)
# oreille validee par Louis (V19) : recopiee, plus recalculee. Source : oreille.py
import pickle
M.update(pickle.load(open('oreille_validee.pkl','rb')))
RECUL=.5 # recul de l'iris et du blanc lointains a 90 deg, en px
exec(open('yeux.py').read());exec(open('cles.py').read())
