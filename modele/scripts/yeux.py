# ---- yeux V21 : tout l'oeil change avec l'angle (methode d'Astra, reportee ici a la source).
# Le meme oeil est construit dans cinq etats, avec les memes sommets ; une cle = un etat - la face.
#   face   : trace de face                         pr : oeil proche a 90 deg, trace du profil
#   tq     : oeil proche a 38 deg, trace dessine   loin, loin90 : oeil lointain a 38 et a 90 deg
from mathutils.geometry import delaunay_2d_cdt
from scipy.interpolate import RBFInterpolator
sm=lambda x:(lambda q:q*q*(3-2*q))(np.clip(x,0,1))
U3=lambda q:np.array(((np.array(q)[...,0])/S_,(np.array(q)[...,1]+.0156)/S_,763-(np.array(q)[...,2]-1.502)/S_)).T  # monde -> (x,d,Y)
P3=lambda q:np.array((q[...,0]*S_,q[...,1]*S_-.0156,1.502+(763-q[...,2])*S_)).T
VX=['face','tq','pr','loin','loin90'];AZ=dict(face=0,tq=38,pr=90,loin=0,loin90=0)
# tracés (abscisse de la vue, Y de face) : x de face | u a 38 deg | X du profil. Meme numero = meme point de l'oeil
TR_=dict(
 HI=dict(face=[(22.7,658),(27.5,653.5),(32,649),(36,646),(41,643.4),(48,641),(56.5,638.9),(63,638),(70.5,637.2)],
  tq=[(-34,660.7),(-30.8,653.6),(-26.3,648.4),(-22,645.3),(-16.5,643.2),(-9.5,641.6),(-1.8,639.9),(4.5,639.1),(11.7,638.5)],
  pr=[(1007,660.5),(1005.5,656),(1004.6,651),(1004.3,647.3),(1004.8,643.6),(1008.5,640.8),(1016.5,637.6),(1022,636.3),(1029,635.2)]),
 LO=dict(face=[(70.5,637.2),(69,641.8),(65.8,646.8),(62,651.2),(57.6,654.8),(53.4,657.2),(49,658.5),(43.5,659.1),(32.5,659.3),(26.5,659.3),(22.7,658)],
  tq=[(11.7,638.5),(10.4,643),(7.4,649),(3.6,653.7),(-.8,657.4),(-5,660),(-9.5,661.1),(-14.5,661.5),(-24.5,662),(-30.5,662.1),(-34,660.7)],
  pr=[(1029,635.2),(1027.6,640.3),(1024.6,647),(1021.3,652.6),(1017,657.5),(1013.3,660.3),(1011,661.6),(1009.5,662),(1008.3,662),(1007.5,661.5),(1007,660.5)]),
 A=dict(face=[(22,659),(25.5,652),(29,647),(33.5,642),(39.5,638.2),(47.5,635.2),(55.5,632.5),(62.5,630.3),(72.5,628.3),(82.5,626),(88.5,623.5),(93.5,621)],
  tq=[(-34.6,661.2),(-33.4,654.8),(-31,648.6),(-27,642.8),(-20.8,638.2),(-12.5,634.8),(-4,632),(3.5,630.1),(14,628.1),(26,625.5),(33,622.8),(39.2,620)],
  pr=[(998,650),(996.8,646.5),(997.2,642.8),(998.7,638.4),(1002.5,635.5),(1009,632.5),(1016,630.1),(1023,628),(1033,625.6),(1043,622.3),(1048.5,619.2),(1053.5,616.1)]),
 B=dict(face=[(22.9,658.2),(27.7,653.9),(32.2,649.4),(36.2,646.4),(41.1,643.8),(48,641.4),(56.5,639.3),(63,638.4),(71.5,637.6),(81.5,632.6),(87,627.3),(93.6,621.3)],
  tq=[(-33.8,661),(-30.6,654),(-26.1,648.8),(-21.8,645.7),(-16.4,643.6),(-9.5,642),(-1.8,640.3),(4.5,639.5),(12.5,639),(24,633.6),(31,627.6),(39.2,620.3)],
  pr=[(1000,650.5),(1001.5,648),(1003.5,646),(1004.7,644.9),(1006,642.8),(1010,640.6),(1016.5,638),(1022,636.7),(1030,635.8),(1039.5,630.5),(1045.5,624.2),(1053.6,616.4)]),
 C=dict(face=[(80.5,633.6),(79,635.8),(76.5,640),(73.5,645),(70,649.3),(66,652.8),(61.2,656.4),(55.5,659.2),(49,660.2),(40,660.1),(31,659.9)],
  tq=[(23.5,634.2),(21.8,636.2),(18.6,641.5),(15.2,647.7),(11.2,652),(6.5,655.8),(.5,658.9),(-5.5,661.6),(-12.5,662.6),(-20,662.8),(-29,662.6)],
  pr=[(1041,629.6),(1039,633),(1034,640.5),(1030,646.8),(1026,652),(1021.5,656.7),(1017,660.3),(1012.5,663),(1009,664.4),(1007.5,665.2),(1006.2,665.7)]),
 D=dict(face=[(70.3,636.6),(70.3,638),(68.8,641.8),(65.6,646.6),(61.8,651),(57.4,654.6),(53.2,657),(48.5,658.3),(43.5,659),(38,659.4),(31,659.6)],
  tq=[(11.5,638),(11.4,639.3),(10.2,643),(7.2,648.8),(3.4,653.4),(-.8,657),(-5.2,659.7),(-10,661),(-14.5,661.4),(-20,661.9),(-29,662.2)],
  pr=[(1028.8,634.6),(1029,636),(1027.4,640.2),(1024.4,646.8),(1021.1,652.2),(1016.9,657),(1013.1,660),(1010.3,661.7),(1009,662.4),(1007.8,663.8),(1006.1,665.6)]))
CILS=[ # trois en haut (aile), quatre petits en bas (tete) : racine, milieu, pointe
 dict(face=[(63,632.5),(68,628.8),(71,623.2)],tq=[(2.5,632.5),(7,629),(10.2,624.3)],pr=[(1020,630.5),(1024.5,627),(1027.5,622)]),
 dict(face=[(73.5,630.5),(78.5,626),(81.7,621.2)],tq=[(14,630),(20,625.5),(23.7,620.5)],pr=[(1033,628),(1037.5,622),(1040.5,616.4)]),
 dict(face=[(77,636),(81,636),(84.7,635)],tq=[(20,638),(23,638.6),(25.6,638.4)],pr=[(1038,634),(1041,633),(1043.3,631.6)]),
 dict(face=[(70,648),(72.5,649.3),(74.8,648.3)],tq=[(12,650.5),(14.5,651.5),(16.7,650.5)],pr=[(1027.5,649),(1029.8,649.3),(1031.7,647.8)]),
 dict(face=[(66,652),(68.3,654),(70,654.6)],tq=[(7.5,654.5),(9,656.5),(10.7,656.8)],pr=[(1023,653.8),(1024.3,655.6),(1025.8,655)]),
 dict(face=[(61,655.8),(63,657.4),(64.8,657.7)],tq=[(2,657.8),(3.7,659.6),(5.3,659.7)],pr=[(1018.5,658.2),(1019.6,660),(1021,660)]),
 dict(face=[(55.5,658.5),(57.4,660.4),(58.8,661)],tq=[(-4,660.4),(-2.4,662.2),(-1,662.6)],pr=[(1014,661.4),(1015,663),(1016.2,663.2)])]
LW=[(1.5,1.,.08),(1.7,1.,.08),(1.3,.8,.08),(.9,.55,.08),(.9,.5,.08),(.8,.45,.08),(.7,.4,.08)]
chute=lambda x:it(x,[15,22,46,70,94],[8,10.5,10,8.5,6]) # descente de l'oeil lointain, relevee a 38 deg
def tirer(B,az,u,Y,o):
    """pose sur la surface B un point vu a l'angle az, a l'abscisse u et la hauteur Y ; o = decalage le long de la normale"""
    a=math.radians(az);c,s=math.cos(a),math.sin(a);q=P3(np.array((u*c+400*s,u*s-400*c,Y)))
    h_,n,_,_=B.ray_cast(Vec(q),Vec((-s,c,0)))
    if h_ is None:return None
    n=np.array(n);n=n if n@np.array((s,-c,0))>0 else -n;h_=U3(np.array(h_));return h_+np.array((n[0],n[1],-n[2]))*o
fp=lambda x,Y,o:P3(tirer(FB,0,x,Y,o)) if x>=0 else P3(tirer(FB,0,-x,Y,o)*np.array((-1,1,1)))
prof=lambda x,Y:tirer(FB,0,x,Y,0)[1]
bord3={}
for q in('HI','LO'):
    f0=np.array([tirer(FB,0,x,Y,0) for x,Y in TR_[q]['face']]);bord3[q]=dict(face=f0)
    bord3[q]['tq']=np.array([tirer(FB,38,u,Y,0) for u,Y in TR_[q]['tq']])
    bord3[q]['pr']=np.array([(p[0],X-PX,Y) for p,(X,Y) in zip(f0,TR_[q]['pr'])])
    bord3[q]['loin']=np.array([tirer(FB,0,x,Y+chute(x),0) for x,Y in TR_[q]['face']]);bord3[q]['loin90']=bord3[q]['loin']
# deformation de la peau autour de l'oeil, lisse et nulle au-dela
ANC=[(5,620),(6,645),(6,668),(13,686),(35,694),(62,692),(84,680),(97,655),(99,630),(90,606),(62,602),(35,604),(14,606)]
c2=np.vstack([bord3['HI']['face'],bord3['LO']['face'][1:-1]])[:,[0,2]];DEF={}
for w in VX[1:]:
    de=np.vstack([bord3['HI'][w]-bord3['HI']['face'],(bord3['LO'][w]-bord3['LO']['face'])[1:-1]])
    DEF[w]=RBFInterpolator(np.vstack([c2,ANC]),np.vstack([de,np.zeros((len(ANC),3))]),kernel='linear',smoothing=0)
def deforme(q,w):
    """q : points (x>0,d,Y) ; w : etat"""
    q=np.array(q,float)
    if w=='face':return q
    m=sm((q[:,0]-5)/11)*sm((99-q[:,0])/13)*sm((q[:,2]-604)/18)*sm((694-q[:,2])/20)*sm((-22-q[:,1])/14);r=q.copy();k=m>0
    if k.any():r[k]+=DEF[w](q[k][:,[0,2]])*m[k][:,None]
    return r
V0=U3(np.array(TETE[0]));pos=V0[:,0]>0;PEAU={}
for w in VX:
    q=V0.copy();q[pos]=deforme(V0[pos],w);PEAU[w]=BVHTree.FromPolygons([Vec(p) for p in P3(q)],TETE[1])
# 1. ouverture : le visage est decoupe le long de l'amande, sans deplacer aucun sommet existant
ST_=lambda a:cr(np.array(a,float),4)
AM3={w:np.vstack([ST_(bord3['HI'][w]),ST_(bord3['LO'][w])[1:-1]]) for w in VX};AM=AM3['face'][:,[0,2]]
nh=len(ST_(bord3['HI']['face']))-1
def dedans(p,Q):
    x,y=p;c=False
    for a,b in zip(Q,np.roll(Q,1,0)):
        if (a[1]>y)!=(b[1]>y) and x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0]:c=not c
    return c
V_,F_,T_=TETE;V_=list(V_);T_=list(T_);F_=[tuple(t) for t in F_];RIM={}
px=lambda p:(p[0]/S_,763-(p[2]-1.502)/S_)
for s in(1,-1):
    Q=AM*np.array([s,1]);ok=[p[1]<-.045 for p in V_];P2=[px(p) for p in V_]
    pat=[t for t in F_ if all(ok[i] for i in t) and any(14<P2[i][0]*s<79 and 630<P2[i][1]<667 for i in t)];ps=set(pat);ids=sorted({i for t in pat for i in t});mp={q:i for i,q in enumerate(ids)};m0=len(ids)
    v2=[Vec(P2[i]) for i in ids]+[Vec(q) for q in Q];ed=[(m0+i,m0+(i+1)%len(Q)) for i in range(len(Q))]
    o=delaunay_2d_cdt(v2,ed,[[mp[i] for i in t] for t in pat],1,1e-5);nv=[]
    for p,og in zip(o[0],o[3]):
        g_=[q for q in og if q<m0]
        if g_:nv.append(ids[g_[0]])
        else:
            V_.append(fp(p[0],p[1],0));T_.append(0.);nv.append(len(V_)-1)
            # position le long de l'amande : le bord suivra exactement le trace de chaque vue
            pp_=np.array(p);A0,A1=Q,np.roll(Q,-1,0);t=np.clip(((pp_-A0)*(A1-A0)).sum(1)/((A1-A0)**2).sum(1),0,1);e_=np.linalg.norm(A0+(A1-A0)*t[:,None]-pp_,axis=1);i=int(e_.argmin())
            if e_[i]<.02:RIM[len(V_)-1]=(s,i,t[i])
    F_=[t for t in F_ if t not in ps]
    for t in o[2]:
        if not dedans(np.mean([o[0][i] for i in t],0),Q):F_.append(tuple(nv[i] for i in t))
VUES={} # nom -> {etat: sommets} ; COTE : +1 gauche de Mira, -1 droite, 0 les deux
def pose(name,f,mat,par,s,line=0,o=None):
    k=add(name,P3(par['face']*np.array((s,1,1))),f,mat,line=line);VUES[k]=(s,{w:P3(par[w]*np.array((s,1,1))) for w in VX});return k
VV=U3(np.array(V_));et={w:VV.copy() for w in VX}
for w in VX[1:]:
    for s in(1,-1):
        k=VV[:,0]*s>0;q=VV[k]*np.array((s,1,1));et[w][k]=deforme(q,w)*np.array((s,1,1))
for i,(s,j,t) in RIM.items():
    for w in VX[1:]:
        A_=AM3[w];de=(A_[j]+(A_[(j+1)%len(A_)]-A_[j])*t)-(AM3['face'][j]+(AM3['face'][(j+1)%len(A_)]-AM3['face'][j])*t);et[w][i]=VV[i]+de*np.array((s,1,1))
VISAGE_K=add('Visage',P3(VV),F_,'visage',True,T_,line=.75) # contour affine sur le visage
VUES[VISAGE_K]=(0,{w:P3(et[w]) for w in VX})
# ---- iris : disque plat, tourne de 18 deg vers l'exterieur
RI=13.1;PENX,PENY=.335,.12
def centre(w):
    """centre du disque (x,d,Y), juste derriere l'ouverture"""
    if w=='pr':return np.array((46.,1008.9-PX,649.3))
    cx,cy={'face':(46.2,646.5),'tq':(49.,648.7),'loin':(41.8,656.5),'loin90':(41.8,656.5)}[w]
    Q=AM3[w][:,[0,2]];best=-1e9
    for _ in range(5):
        best=-1e9
        for r in(.5,.8,1.):
            for a in np.linspace(0,2*np.pi,24):
                x,Y=cx+RI*r*math.cos(a),cy+RI*r*math.sin(a)
                if dedans((x,Y),Q):best=max(best,tirer(PEAU[w],0,x,Y,0)[1]-PENX*(x-cx)-PENY*(Y-cy))
        if w!='tq':break
        cx+=(-12.-(cx*math.cos(AZ38)+(best+.9)*math.sin(AZ38)))/math.cos(AZ38)*.7
    return np.array((cx,best+.9,cy))
AZ38=math.radians(38);CI={w:centre(w) for w in VX};CI['loin90']=CI['loin']+np.array((0.,RECUL,0.))
print('iris (x, X profil, Y) :',{w:(CI[w]+[0,PX,0]).round(1).tolist() for w in VX})
creux=lambda x:it(x,[22,30,42],[.7,1.6,2.9]) # retrait du blanc : faible au coin interne, pour ne pas montrer l'epaisseur
def dq(w,a,b,o):return CI[w]+np.array((a,PENX*a+PENY*b,b))+np.array((.32,-.95,0))*o
def blanc(w,x,Y,o=0):
    """coque blanche : la peau reculee, plus profonde derriere l'iris"""
    q=deforme(np.array([[x,prof(x,Y),Y]]),w)[0];q[1]+=creux(x)+(RECUL if w=='loin90' else 0);c=CI[w];a,b=q[0]-c[0],q[2]-c[2];g_=max(0,1-math.hypot(a/21,b/21)**4)
    q[1]=max(q[1],(c[1]+PENX*a+PENY*b+1.1)*g_+(1-g_)*q[1]);return q+np.array((.4,-.9,0))*o
hi_,lo_=ST_(TR_['HI']['face']),ST_(TR_['LO']['face'])[::-1];hY=lambda x:it(x,hi_[:,0],hi_[:,1]);lY=lambda x:it(x,lo_[:,0],lo_[:,1])
def bande2(name,mat,a,b,o,s,k=2,m=3):
    """bande entre deux traces, reprise dans chaque vue"""
    par={}
    for w in VX:
        w2='face' if w.startswith('loin') else w;A,B=cr(np.array(a[w2],float),m),cr(np.array(b[w2],float),m);x0=[cr(np.array(q['face'],float),m)[:,0] for q in(a,b)];R_=[]
        for i,(p,q) in enumerate(zip(A,B)):
            for j in range(k+1):R_.append(surface(w,p+(q-p)*j/k,x0[0][i]+(x0[1][i]-x0[0][i])*j/k,o,2.8*(1-j/k) if name=='Aile' else 0))
        par[w]=np.array(R_)
    n=len(A);pose(name,[(i*(k+1)+j,i*(k+1)+j+1,(i+1)*(k+1)+j+1,(i+1)*(k+1)+j) for i in range(n-1) for j in range(k)],mat,par,s)
def surface(w,p,x0,o,epais=0):
    if w.startswith('loin'):return tirer(PEAU[w],0,p[0],p[1]+chute(p[0])-(epais*it(x0,[30,45,75,90],[0,1,1,0])),o*.7)
    if w=='pr':
        h_=tirer(PEAU[w],90,p[0]-PX,p[1],o)
        if h_ is None or h_[0]<x0-14:h_=np.array((x0+o*.8,p[0]-PX,p[1]))
        return h_
    return tirer(PEAU[w],AZ[w],p[0],p[1],o)
def trait2(name,mat,P,wd,o,s,m=3):
    a,b={},{}
    for w in('face','tq','pr'):
        q=cr(np.c_[np.array(P[w],float),wd],m);t=unit(np.gradient(q[:,:2],axis=0));n=np.c_[-t[:,1],t[:,0]]*np.maximum(q[:,2:],.08);a[w],b[w]=(q[:,:2]+n),(q[:,:2]-n)
    bande2(name,mat,a,b,o,s,1,1)
def suit(name,mat,s,avant):
    """detail cree de face (pli) puis entraine par la peau"""
    k=[q for q in M if q not in avant]
    for q in k:VUES[q]=(s,{w:P3(deforme(U3(M[q][0])*np.array((s,1,1)),w)*np.array((s,1,1))) for w in VX})
def bande(name,mat,A,B,o,s=1,n=16,k=2):
    A,B=res(A,n),res(B,n);v,f=grid([[fp(s*(a[0]+(b[0]-a[0])*j/k),a[1]+(b[1]-a[1])*j/k,o) for j in range(k+1)] for a,b in zip(A,B)],False);add(name,v,f,mat,line=0)
def trait(name,mat,P,w,o,s=1,n=12):
    P=res(np.c_[P,w],n);t=unit(np.gradient(P[:,:2],axis=0));q=np.c_[-t[:,1],t[:,0]]*np.maximum(P[:,2:],.08)
    v,f=grid([[fp(s*(p[0]+z[0]),p[1]+z[1],o),fp(s*(p[0]-z[0]),p[1]-z[1],o)] for p,z in zip(P,q)],False);add(name,v,f,mat,line=0)
def cil(name,s,etats,l=.95,gros=dict(loin=1.5,loin90=1.75)):
    """cil en volume vers l'avant : etats[w] = (racine, pointe, cambrure Y), la racine est sous la peau"""
    par={}
    for w,(r,t,cb) in etats.items():
        r,t=np.array(r,float),np.array(t,float);l_=l*gros.get(w,1);mi=r+(t-r)*.55+np.array((0,0,cb));q=[]
        for c_,g_ in((r,1.),(mi,.62)):q+=[c_+np.array((a*l_*g_*.7,-a*l_*g_*.3,b*l_*g_)) for a,b in((-1,1),(1,1),(1,-1),(-1,-1))]
        par[w]=np.array(q+[t])
    pose(name,[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,8),(5,6,8),(6,7,8),(7,4,8)],'trait',par,s)
for s in(1,-1):
    xs=np.linspace(19,75,22);ny=7;G2=[(x,Y) for x in xs for Y in np.linspace(hY(np.clip(x,23,70.2))-3.2,lY(np.clip(x,23,70.2))+3,ny)]
    qf=[(i*ny+j,i*ny+j+1,(i+1)*ny+j+1,(i+1)*ny+j) for i in range(len(xs)-1) for j in range(ny-1)]
    pose('Blanc',qf,'blanc',{w:np.array([blanc(w,x,Y) for x,Y in G2]) for w in VX},s)
    # fond de peau : cache derriere le blanc, il affleure du cote lointain a 90 deg et ferme l'ouverture
    # fond lointain : 4,5 px derriere la peau a 38 deg, au ras vers 64 deg, puis bombe (cache par le nez). Il couvre l'iris vers 55 deg, quand le nez l'a deja masque
    par={w:np.array([blanc(w,x,Y,-1.3) for x,Y in G2]) for w in VX};bo=[sm(min(i%ny,ny-1-i%ny)/2)*sm(min(i//ny,21-i//ny)/4) for i in range(len(G2))]
    for w,r_ in(('loin',4.5),('loin90',-4.5)):par[w]=np.array([deforme(np.array([[x,prof(x,Y),Y]]),'loin')[0]+np.array((0,r_ if r_>0 else .6+(r_-.6)*b_*it(x,[24,40],[.5,1]),0)) for (x,Y),b_ in zip(G2,bo)])
    q=par['loin'];q[:,1]=np.maximum(q[:,1],CI['loin'][1]+PENX*np.clip(q[:,0]-CI['loin'][0],-RI,RI)+PENY*(q[:,2]-CI['loin'][2])+2.2)
    pose('Fond oeil',qf,'visage',par,s,line=.75)
    for x0,x1,h_ in((58.8,71.5,4.9),(24.5,36,2.)): # ombre portee de la paupiere, comme sur le dessin
        X=np.linspace(x0,x1,12);G2=[(x,Y) for x in X for Y in np.linspace(hY(x)-1.5,min(hY(x)+h_,lY(x)+1),3)]
        pose('Blanc ombre',[(i*3+j,i*3+j+1,(i+1)*3+j+1,(i+1)*3+j) for i in range(11) for j in range(2)],'blanc_o',{w:np.array([blanc(w,x,Y,.45) for x,Y in G2]) for w in VX},s)
    def forme(pts,mat,o):pose('Iris',[tuple(range(len(pts)))],mat,{w:np.array([dq(w,a,b,o) for a,b in pts]) for w in VX},s)
    def rond(rx,ry,ca,cb,n):return [(ca+rx*math.cos(a),cb+ry*math.sin(a)) for a in np.linspace(0,2*np.pi,n+1)[:-1]]
    r=RI-1.25;forme(rond(RI,RI,0,0,28),'iris_bord',0);forme(rond(r,r,0,0,28),'iris_b',.2)
    a0,a1=math.pi-.30,2*math.pi-.16;forme([(r*math.cos(a),r*math.sin(a)) for a in np.linspace(a0,a1,16)],'iris_h',.4)
    forme(rond(2.2,4.5,-.7,-.2,16),'pupille',.6);forme(rond(1.1,1.3,-2.6,-3.4,8),'blanc',.8)
    # paupiere : epaisseur de l'ouverture, bande du haut avec l'aile, bande du bas en biais
    n=len(AM);par={w:np.vstack([AM3[w],AM3[w]+np.c_[np.zeros(n),creux(AM[:,0])+.5,np.zeros(n)]]) for w in VX};fb=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
    pose('Paupiere bord',fb[:nh],'trait',par,s);pose('Paupiere bord',fb[nh:],'trait',par,s)
    bande2('Aile','trait',TR_['A'],TR_['B'],1.2,s);bande2('Paupiere','trait',TR_['C'],TR_['D'],.8,s,2)
    avant=set(M)
    bande('Pli','peau_o',[(22.6,650),(24,642),(29.5,635.5),(38,632.4)],[(23.4,651),(28.6,644.6),(35.5,639.4),(43,635.6)],.8,s,16,3)
    trait('Pli','trait_b',[(24.5,648.5),(30,639),(38.8,632.6),(52,628.8),(63,627.6)],[.08,.4,.42,.42,.08],1.1,s,18)
    suit('Pli','',s,avant)
    for nc,(P,w_) in enumerate(zip(CILS,LW)):trait2('Aile cil' if nc<3 else 'Cil','trait',P,w_,1.1,s)
    # cils vers l'avant : noirs sur noir de face, frange de profil, eventail au bord de l'oeil lointain
    for i in range(3):
        x,Y=((41,640.6),(50,636.8),(59,634.4))[i];b0=tirer(FB,0,x,Y,.2);t0=b0+np.array(((-1,0,2)[i],-(8,9,8)[i],(1.2,.6,.4)[i]))
        q=tirer(PEAU['tq'],38,(-15,-7,1)[i],(640,636.8,634.6)[i],.1);bt=q+np.array((1.2,-1.6,-.2))
        rp=np.array((26.,(1000.5,1000.5,1002)[i]-PX,(641.5,647,638.5)[i]));tp=np.array((26.,(988.5,988.8,994.)[i]-PX,(645.2,652,641.)[i]))
        xl=(60,66,69)[i];rl=tirer(PEAU['loin'],0,xl,(633.5,636.5,642)[i]+chute(xl),-1.2);tl=rl+np.array(((9.,11.,9.)[i],(-13.,-9.,-5.)[i],(-3.5,-.5,4.)[i]))
        r9=np.array(((24.,25.,27.)[i],-99.,(655.2,656.6,657.8)[i]));t9=np.array(((20.,20.,21.)[i],(968.6,971.,974.6)[i]-PX,(654.4,656.6,658.9)[i]))
        cil('Cil avant',s,dict(face=(b0,t0,-.6),tq=(q,bt,0),pr=(rp,tp,.6),loin=(rl,tl,.8),loin90=(r9,t9,.9)),(.95,1.05,.85)[i])
    bande('Sourcil','trait',[(16.6,635.2),(20.8,629),(27.2,623.7),(45.5,614),(55.5,608.4),(67,605.4),(81.5,605.9)],[(17,635.6),(25.5,630.6),(35.5,625),(48.8,616.6),(58.8,609.8),(67.3,606.6),(81.5,606.2)],.6,s,20,1)
# a 90 deg, ce qui reste de l'oeil lointain (bas de paupiere, epaisseur, plis) rentre dans la tete ; la paupiere du haut et les cils restent
for k,(s,e) in VUES.items():
    if k.split('.')[0] in('Paupiere','Paupiere bord','Cil','Pli') and s:e['loin90']=e['loin90']+np.array((-s*2*S_,9*S_,0))
def fp(x,Y,o): # pose d'origine (V20), pour que nez et bouche restent identiques
    p=W3(x,0,Y);h,n,_,_=FB.ray_cast(Vec((p[0],-1,p[2])),Vec((0,1,0)));n=np.array(n);n=n if n[1]<0 else -n;return np.array(h)+n*o*S_
# nez et bouche : traits V17 repris tels quels, provisoires
trait('Nez eclat','blanc_p',[(-3,679),(-3.2,686),(-1.8,691.5)],[.1,1.7,.3],.5)
trait('Narine','trait',[(-6.4,694.2),(-4.8,697),(-2.2,699.4)],[.1,1.0,.12],.5,1,6);trait('Narine','trait_b',[(3,697.8),(4.8,696.9),(6.4,697.4)],[.1,.6,.1],.5,1,6)
bande('Levre haut','levre',[(-15,718.6),(-9,716.8),(-3.6,715),(0,716.1),(3.6,715),(9.5,716.8),(16,718.6)],[(-15,719.2),(-9,718.8),(-3.5,718.3),(0,719),(3.5,718.3),(9.5,718.8),(16,719.2)],1.,1,20,4)
bande('Levre bas','levre',[(-14.5,719.4),(-9,718.9),(0,719),(9.5,718.9),(15.5,719.4)],[(-14.5,719.8),(-9,726.2),(0,730.2),(9.5,726.2),(15.5,719.8)],1.,1,20,7)
trait('Bouche','trait',[(-18.8,719.2),(-9,718.8),(-3.5,718.2),(0,719),(3.5,718.2),(9.5,718.6),(20,719)],[.35,.7,.55,.45,.55,.7,.3],1.4,1,22)
