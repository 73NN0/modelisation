"""Mira V13 : corps en anneaux + tete + cheveux + armure. Geometrie seule."""
import numpy as np,math,bpy
from corps import *
from lib import *
P0,T0=load()
face=bpy.data.objects['Face'].data;face.calc_loop_triangles()
FV=np.array([v.co for v in face.vertices]);FF=[tuple(p.vertices) for p in face.polygons]
Q=warp(P0)
def bassin(Q):
    """fessiers, pli sous-fessier, sillon, bombe du pubis : volumes lisses"""
    Q=Q.copy();x,y,z=Q.T;ax=np.abs(x);tr=ax<.185
    bk=sm(y/.04)*tr;G=lambda v,c,w:np.exp(-((v-c)/w)**2)
    y+=bk*.011*G(ax,.072,.050)*sm((1.10-z)/.09)*sm((z-.948)/.020)
    y-=bk*.0085*G(z,.944+.16*np.maximum(0,ax-.045),.0085)*sm((.128-ax)/.055)*sm((ax-.008)/.012)
    y-=sm(-y/.02)*(z>.60)*(z<.72)*.0050*G(z,.662,.020)*G(ax,.100,.020)
    y-=bk*.015*G(x,0,.012)*sm((z-.965)/.02)*sm((1.09-z)/.035)
    y-=sm(-y/.03)*tr*.007*G(x,0,.026)*G(z,1.004,.024)
    # sillon vertebral, muscles du dos, fossettes, haut du sillon interfessier
    dos_=sm((z-1.095)/.03)*sm((1.44-z)/.04);y-=bk*dos_*.0085*G(x,0,.0115);y+=bk*dos_*.0030*G(ax,.030,.016)
    y-=bk*.0060*G(x,0,.0105)*sm((z-1.045)/.02)*sm((1.108-z)/.02);y-=bk*.0032*G(ax,.033,.010)*G(z,1.112,.011)
    # omoplates
    y+=bk*.0040*G(ax,.062,.022)*G(z,1.345,.035)
    # sillon entre les seins, pli dessous, ligne du ventre, bord des cotes, nombril
    fr=sm(-y/.03)*(ax<.115);y+=fr*.0135*G(x,0,.0135)*sm((z-1.285)/.02)*sm((1.405-z)/.05);y+=fr*.0085*G(ax,.050,.036)*G(z,1.264,.011)
    y+=fr*.0026*G(x,0,.0075)*sm((z-1.150)/.02)*sm((1.275-z)/.02);y+=fr*.0040*G(x,0,.0050)*G(z,1.183,.007)
    y+=fr*.0020*np.exp(-((z-(1.250-.55*(ax-.02)))/.007)**2)*sm((ax-.012)/.02)*sm((.075-ax)/.015)
    # coudes : pointe a l'arriere, creux a l'avant
    am=(ax>.128)&(z>1.0)&(z<1.32);cz=1.160;cxa=armx(np.array([1.088]))[0];y+=am*sm((y+.004)/.012)*.0090*G(z,cz,.0125)*G(ax,cxa,.013);y+=am*sm((-y+.004)/.012)*.0022*G(z,cz+.006,.012)
    return np.c_[x,y,z]
Q=bassin(Q);S=Surf(Q,T0)
zmap=lambda z:float(smooth_tab(np.array([z]),(0,0),(.12,.236),(.36,.485),(.515,.655),(.70,.80),(.842,.976),(.90,1.015),(.99,1.10),(1.10,1.215),(1.24,1.335),(1.30,1.388),(1.335,1.418),(1.38,1.45),(1.42,1.488),(1.5,1.568))[0])
# ============ CORPS
V=[];F=[]
def vadd(p):V.append(np.array(p,float));return len(V)-1
N=36;Zt=[zmap(q) for q in [.868,.888,.91,.935,.962,.99,1.018,1.046,1.073,1.10,1.127,1.153,1.178,1.203,1.226,1.25,1.274,1.298,1.322,1.345,1.366,1.386,1.41,1.435]]
g=[]
for zz in Zt:
    c=S.cut(zz);c=c[np.abs(c[:,0])<.02];yc=(c[:,1].min()+c[:,1].max())/2;row=[];lim=.103 if zz>zmap(1.2) else 9
    for j in range(N):
        a=2*math.pi*j/N;a-=.17*math.sin(2*a);d=(math.sin(a),-math.cos(a),0);h=S.ray((0,yc,zz),d)
        if abs(h[0])>lim:
            h=S.ray((np.sign(h[0])*lim*.93,yc,zz),(0,-np.sign(math.cos(a)) if abs(math.cos(a))>.01 else -1,0))
        row.append(vadd(h))
    g.append(row)
r0,r1=14,19;hole={1:(7,11),-1:(25,29)}
for i in range(len(Zt)-1):
    for j in range(N):
        if r0<=i<r1 and any(a<=j<b for a,b in hole.values()):continue
        k=(j+1)%N;F.append((g[i][j],g[i][k],g[i+1][k],g[i+1][j]))
def limb(loop,C,D,blend,rmax=9):
    n=len(loop);prev=loop;st=None;out=[]
    for i,(c,nr) in enumerate(zip(C,D)):
        c=np.array(c);nr=unit(np.array(nr,float));u=unit(np.cross(nr,(0,1,0)));v=np.cross(nr,u)
        if st is None:
            q=np.array([V[k] for k in loop])-c;st=np.unwrap(np.arctan2(q@v,q@u));sg=np.sign(st[-1]-st[0]);reg=st.mean()+sg*2*math.pi*(np.arange(n)-(n-1)/2)/n
        t=min(1,(i+1)/blend);ring=[]
        for a in st*(1-t)+reg*t:
            d=u*math.cos(a)+v*math.sin(a);h=S.ray(c,d);ring.append(vadd(h if h is not None and np.linalg.norm(h-c)<rmax else c+d*min(rmax,.035)))
        for j in range(n):k=(j+1)%n;F.append((prev[j],prev[k],ring[k],ring[j]))
        prev=ring;out.append(ring)
    return out
def legc(s,zz):
    c=S.cut(zz);c=c[(c[:,0]*s>.0005)&(np.abs(c[:,0])<.22)];return ((c[:,0].min()+c[:,0].max())/2,(c[:,1].min()+c[:,1].max())/2,zz)
bot=g[0];cro=[];yf,yb=V[bot[0]][1],V[bot[18]][1]
for t in(.75,.5,.25):
    y=yf+(yb-yf)*t;h=S.ray((0,y,1.03),(0,0,-1));cro.append(vadd(h if h is not None else (0,y,.978)))
for s in(1,-1):
    half=bot[:19] if s>0 else [bot[(-j)%N] for j in range(19)]
    zs=[.972,.964,.957,.951,.946,.940,.930,.912,.888,.862,.835];limb(half+cro,[legc(s,q) for q in zs],[(0,0,-1)]*11,6)
za_src=np.array([1.29,1.265,1.24,1.21,1.18,1.15,1.125,1.107,1.096,1.0875,1.079,1.069,1.052,1.04,1.02,1.0,.985,.972])
za=smooth_tab(za_src,(.78,.83),(.985,1.012),(1.05,1.115),(1.10,1.175),(1.24,1.33),(1.30,1.385),(1.34,1.415))
xa=armx(za_src);ya=smooth_tab(za_src,(.80,-.02),(1.0,-.012),(1.15,.006),(1.32,.008))
ax_=np.c_[xa,ya,za];tan=np.gradient(ax_,axis=0);tan[0]=(1,0,-.45);tan[1]=(.8,0,-.8)
for s,(a,b) in hole.items():
    lp=[g[r0][j] for j in range(a,b)]+[g[i][b] for i in range(r0,r1)]+[g[r1][j] for j in range(b,a,-1)]+[g[i][a] for i in range(r1,r0,-1)]
    m=np.array([s,1,1]);limb(lp,ax_*m,tan*m,5,.05)
V=np.array(V);adj=[set() for _ in V];cnt={}
for f in F:
    for i in range(4):
        a,b=f[i],f[(i+1)%4];adj[a].add(b);adj[b].add(a);e=(min(a,b),max(a,b));cnt[e]=cnt.get(e,0)+1
bord={v for e,c in cnt.items() if c==1 for v in e}
zone=[i for i in range(len(V)) if adj[i] and i not in bord and ((V[i][2]>1.30 and abs(V[i][0])>.05) or 0.965<V[i][2]<1.03 and V[i][1]<.05)]
for _ in range(40):
    W=V.copy()
    for i in zone:W[i]=S.near(V[i]*.5+.5*np.mean([V[j] for j in adj[i]],0))[0]
    V=W
used=np.unique(np.array(F));mp=-np.ones(len(V),int);mp[used]=np.arange(len(used))
add('Corps',V[used],[[mp[q] for q in f] for f in F],'peau')
# mains : index allonge dans l'axe du dos de la main, autres doigts replies vers la paume, pouce libre
for s in(1,-1):
    W0=ax_[-1]*np.array([s,1,1]);cw=S.cut(W0[2]+.004);cw=cw[cw[:,0]*s>.19];W0=np.array([(cw[:,0].min()+cw[:,0].max())/2,(cw[:,1].min()+cw[:,1].max())/2,W0[2]]);d=unit(np.array([s*.20,-.06,-1.]));w=np.array([-s*.30,-.95,0.]);w=unit(w-d*(w@d));n=np.cross(d,w);n=n if n[0]*s>0 else -n
    P_=lambda t,u,v:W0+d*t+w*u+n*v
    rows=[]
    for t,hw,ho,hi_,cu,cv in((-.014,.0138,.0126,.0126,0,0),(.004,.0148,.0130,.0130,0,0),(.018,.0176,.0135,.0165,.001,0),(.034,.0215,.0130,.0170,.001,0),(.050,.0235,.0120,.0140,0,.001),(.064,.0235,.0105,.0105,-.0005,.002),(.074,.0215,.0085,.0080,-.001,.003),(.080,.0180,.0055,.0050,-.001,.003)):
        rows.append([P_(t,cu+hw*math.cos(2*math.pi*k/14),cv+(ho if math.sin(2*math.pi*k/14)>0 else hi_)*math.sin(2*math.pi*k/14)) for k in range(14)])
    v,f=grid(rows,True,True,True);add('Main',v,f,'peau')
    def doigt(b,dr,ph,r,bends):
        """trois phalanges, pliure nette aux articulations"""
        p=np.array(b);dr=unit(dr);pts=[p-dr*.014];rr=[r*.96]
        for i,(L,a) in enumerate(zip(ph,bends)):
            dr=unit(dr*math.cos(a)-n*math.sin(a));k=1-.13*i
            pts+=[p+dr*.0015,p+dr*L*.5];rr+=[r*k*1.05,r*k*.93];p=p+dr*L
        pts+=[p-dr*.0045,p-dr*.0012,p+dr*.0012];rr+=[r*.60,r*.42,r*.12];tube('Doigt',pts,rr,'peau',6,up=tuple(w))
    for u,v0,ph,r,sp,bd in((.0165,.003,(.034,.022,.019),.0066,.10,(-.02,.16,.10)),(.0055,.004,(.037,.025,.020),.0068,.00,(.16,.30,.22)),(-.0055,.004,(.034,.023,.019),.0065,-.07,(.30,.42,.30)),(-.0155,.003,(.027,.018,.016),.0057,-.15,(.36,.50,.34))):doigt(P_(.073,u,v0),d+w*sp,ph,r,bd)
    doigt(P_(.022,.0125,-.0085),d*.90+w*.34-n*.24,(.026,.024,.019),.0078,(-.02,-.10,-.06))
def out(p,o):
    h,n=S.near(p)
    if (np.array(p)-h)@n<-.0001 and False:n=-n
    return h+n*o
def body(phi,z,o,yc=.0):
    """point du tronc a l'angle phi (0 devant, + vers sa gauche)"""
    a=math.radians(phi);h=S.ray((0,yc,z),(math.sin(a),-math.cos(a),0));n=S.near(h)[1];return h+n*o
HS=.66;HC=np.array([0,.012,1.4175]);HT=np.array([0,-.004,1.495])
Hq=lambda p:(np.array(p,float)-HC)*HS+HT+np.array([0,0,.004])
def lock(name,pts,m=3,th=.42,n=6,tip0=.62,polar=False):
    C=cr(np.array(pts,float),m);L=len(C);rows=[];tip=[]
    for i in range(L):
        p=C[i,:3];t=unit(C[min(i+1,L-1),:3]-C[max(i-1,0),:3]);o=p-np.array([0,.012,1.585]);o=o-t*(o@t);o=unit(o);sd=np.cross(o,t);w=max(C[i,3],.0008)
        rows.append([Hq(p+w*(sd*math.cos(2*math.pi*k/n)+o*th*math.sin(2*math.pi*k/n))) for k in range(n)]);tip+=[np.clip((i/(L-1)-tip0)/(1-tip0),0,1)]*n
    v,f=grid(rows,True,True,True);return add(name,v,f,'cheveux',True,tip)
def plate(name,pts,c,ex,ez,th,mat,sm_=False,dish=0):
    ex,ez=unit(np.array(ex,float)),unit(np.array(ez,float));n=unit(np.cross(ex,ez));p=[np.array(c)+ex*x+ez*z for x,z in pts];k=len(p)
    v=[q+n*(th) for q in p]+[q-n*th*.4 for q in p];return add(name,v,[tuple(range(k)),tuple(range(2*k-1,k-1,-1))]+[(i,i+k,(i+1)%k+k,(i+1)%k) for i in range(k)],mat,sm_,line=.7)
def keyhole(r,n=10):
    o=[(r*math.sin(t),r*math.cos(t)) for t in np.linspace(-2.5,2.5,n)];return o+[(r*1.0,-r*2.4),(-r*1.0,-r*2.4)]
def flat(name,pts,c,ex,ez,mat):add(name,[np.array(c)+np.array(ex)*x+np.array(ez)*z for x,z in pts],[tuple(range(len(pts)))],mat,line=0)

# V17 : tete refaite d'apres Planche-tete-Mira.png. Espace de noms a part, pour ne pas ecraser les variables du corps.
# Cheveux, queue et gouttes : a refaire (anciennes versions dans tete_mesh.py et build_v16.py)
# V20 : le moignon de cou du corps (3 anneaux du haut) est retire ; l'anneau d'epaules sert de couture
from collections import Counter
vC,fC=M['Corps'][:2];eg=Counter(tuple(sorted((t[i],t[(i+1)%len(t)]))) for t in fC for i in range(len(t)));bo={q for e,n in eg.items() if n==1 for q in e if vC[q][2]>1.3}
r1={q for t in fC if set(t)&bo for q in t}-bo;r2={q for t in fC if set(t)&r1 for q in t}-bo-r1;r1|=r2;r2={q for t in fC if set(t)&r2 for q in t}-bo-r1 # 3 anneaux de moignon, le suivant est celui des epaules
ea=sorted(r2,key=lambda q:math.atan2(vC[q][0],-(vC[q][1]-.0055))%(2*math.pi-1e-6));EPAULE=np.array([vC[q] for q in ea]);print('anneau epaules',len(ea),(EPAULE[[0,9,18,27]]*1000).round())
NS=dict(np=np,math=math,bpy=bpy,Vec=Vec,BVHTree=BVHTree,add=add,grid=grid,cr=cr,unit=unit,M=M,EPAULE=EPAULE);exec(open('tete.py').read(),NS)
def dos(x,z,o):
    h=S.ray((x,.5,z),(0,-1,0));h=S.near((x,.06,z))[0] if h is None else h;n=S.near(h)[1];return h+n*o
exec(open('armure.py').read())

def decal(name,pts,w,mat):
    P=cr(pts,3);L=len(P);A_=[];B_=[]
    for i in range(L):
        t=unit(P[min(i+1,L-1)]-P[max(i-1,0)]);q=np.array([-t[1],t[0]])*w*math.sin(math.pi*(i+.15)/(L-.7));A_.append(front(*(P[i]+q),.0016));B_.append(front(*(P[i]-q),.0016))
    v,f=grid([A_,B_],False);add(name,v,f,mat,line=0)
decal('Nombril',[(0,1.196),(0,1.183),(0,1.170)],.0032,'peau_o')
pass
for s in(1,-1):
    pass
    decal('Reflet ventre',[(s*.026,1.192),(s*.028,1.175),(s*.025,1.160)],.0034,'blanc_p')
    decal('Reflet cuisse',[(s*.093,.985),(s*.095,.945),(s*.094,.885)],.0058,'blanc_p')
def decalb(name,pts,w,mat):
    P=cr(pts,3);L=len(P);A_=[];B_=[]
    for i in range(L):
        t=unit(P[min(i+1,L-1)]-P[max(i-1,0)]);q=np.array([-t[1],t[0]])*w*math.sin(math.pi*(i+.25)/(L-.5))**.8;A_.append(dos(*(P[i]+q),.0024));B_.append(dos(*(P[i]-q),.0024))
    v,f=grid([A_,B_],False);add(name,v,f,mat,line=0)
decalb('Sillon',[(0,1.062),(0,1.072),(0,1.088)],.0013,'peau_f')
for s in(1,-1):
    decalb('Sillon',[(s*.004,1.076),(s*.012,1.084),(s*.022,1.094)],.0009,'peau_o')
    decal('Pli aine',[(s*.092,1.052),(s*.070,1.024),(s*.047,.996),(s*.030,.980)],.0011,'peau_o')
    decalb('Pli fessier',[(s*.0115,.9615),(s*.045,.9500),(s*.078,.9525),(s*.108,.962),(s*.126,.976)],.0019,'peau_f')
    decalb('Reflet fesse',[(s*.079,1.037),(s*.080,1.024),(s*.079,1.011)],.0100,'blanc_p')
ote=bo|r1;ga=[i for i in range(len(vC)) if i not in ote];nw_={q:i for i,q in enumerate(ga)};C_=list(M['Corps']);C_[0]=C_[0][ga];C_[1]=[tuple(nw_[q] for q in t) for t in fC if not set(t)&ote];M['Corps']=tuple(C_)
import pickle;pickle.dump(M,open('mira.pkl','wb'));pickle.dump(NS['CLE'],open('cles.pkl','wb'));print('triangles',sum(len(q)-2 for m in M.values() for q in m[1]))
tri=lambda f:sum(len(q)-2 for q in f)
from collections import Counter
C=Counter()
for k,(v,f,*_) in M.items():C[k.split('.')[0]]+=tri(f)
print(sum(C.values()),dict(C))
