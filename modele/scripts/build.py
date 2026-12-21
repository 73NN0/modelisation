"""Mira V13 : corps en anneaux + tete + cheveux + armure. Geometrie seule."""
import numpy as np,math,bpy
from corps import *
from lib import *
P0,T0=load()
face=bpy.data.objects['Face'].data;face.calc_loop_triangles()
FV=np.array([v.co for v in face.vertices]);FF=[tuple(p.vertices) for p in face.polygons]
Q=warp(P0);S=Surf(Q,T0)
zmap=lambda z:float(smooth_tab(np.array([z]),(0,0),(.12,.236),(.36,.485),(.515,.655),(.70,.80),(.842,.965),(.90,1.015),(.99,1.10),(1.10,1.215),(1.24,1.335),(1.30,1.388),(1.335,1.418),(1.38,1.45),(1.42,1.488),(1.5,1.568))[0])
# ============ CORPS
V=[];F=[]
def vadd(p):V.append(np.array(p,float));return len(V)-1
N=28;Zt=[zmap(q) for q in [.868,.888,.91,.935,.962,.99,1.018,1.046,1.073,1.10,1.127,1.153,1.178,1.203,1.226,1.25,1.274,1.298,1.322,1.345,1.366,1.386,1.41,1.435]]
g=[]
for zz in Zt:
    c=S.cut(zz);c=c[np.abs(c[:,0])<.02];yc=(c[:,1].min()+c[:,1].max())/2;row=[];lim=.103 if zz>zmap(1.2) else 9
    for j in range(N):
        a=2*math.pi*j/N;d=(math.sin(a),-math.cos(a),0);h=S.ray((0,yc,zz),d)
        if abs(h[0])>lim:
            h=S.ray((np.sign(h[0])*lim*.93,yc,zz),(0,-np.sign(math.cos(a)) if abs(math.cos(a))>.01 else -1,0))
        row.append(vadd(h))
    g.append(row)
r0,r1=14,19;hole={1:(5,9),-1:(19,23)}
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
bot=g[0];cro=[];yf,yb=V[bot[0]][1],V[bot[14]][1]
for t in(.75,.5,.25):
    y=yf+(yb-yf)*t;h=S.ray((0,y,1.02),(0,0,-1));cro.append(vadd(h if h is not None else (0,y,.966)))
for s in(1,-1):
    half=bot[:15] if s>0 else [bot[(-j)%N] for j in range(15)]
    zs=[.95,.93,.905,.88,.855,.835];limb(half+cro,[legc(s,q) for q in zs],[(0,0,-1)]*6,5)
za_src=np.array([1.29,1.265,1.24,1.21,1.18,1.15,1.12,1.10,1.08,1.06,1.04,1.02,1.0,.985,.972])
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
zone=[i for i in range(len(V)) if adj[i] and i not in bord and ((V[i][2]>1.30 and abs(V[i][0])>.05) or .90<V[i][2]<1.03)]
for _ in range(40):
    W=V.copy()
    for i in zone:W[i]=S.near(V[i]*.5+.5*np.mean([V[j] for j in adj[i]],0))[0]
    V=W
used=np.unique(np.array(F));mp=-np.ones(len(V),int);mp[used]=np.arange(len(used))
add('Corps',V[used],[[mp[q] for q in f] for f in F],'peau')
# mains : V12, reduites
for s in(1,-1):
    k=(Q[:,2]<1.03)&(Q[:,2]>.70)&(Q[:,0]*s>.19);t=T0[k[T0].all(1)];u=np.unique(t);mp=-np.ones(len(Q),int);mp[u]=np.arange(len(u))
    me=bpy.data.meshes.new('h');me.from_pydata(Q[u].tolist(),[],mp[t].tolist());o=bpy.data.objects.new('h',me);bpy.context.scene.collection.objects.link(o)
    d=o.modifiers.new('d','DECIMATE');d.ratio=min(1,900/len(t));e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()
    add('Main',[v.co[:] for v in e.vertices],[tuple(p.vertices) for p in e.polygons],'peau')
def out(p,o):
    h,n=S.near(p)
    if (np.array(p)-h)@n<-.0001 and False:n=-n
    return h+n*o
def body(phi,z,o,yc=.0):
    """point du tronc a l'angle phi (0 devant, + vers sa gauche)"""
    a=math.radians(phi);h=S.ray((0,yc,z),(math.sin(a),-math.cos(a),0));n=S.near(h)[1];return h+n*o
# ============ TETE
HS=.66;HC=np.array([0,.012,1.4175]);HT=np.array([0,-.004,1.505])
H=lambda p:(np.array(p,float)-HC)*HS+HT
fz=FV.copy()
add('Visage',H(fz),FF,'visage')
FB=BVHTree.FromPolygons([Vec(p) for p in FV],FF)
def fp(x,z,o):
    h=FB.ray_cast(Vec((x,-1,z)),Vec((0,1,0)))[0];return H((x,(h.y if h else -.10)-o,z))
def rib(name,mat,xs,lo,hi,o,k=2):
    rows=[[fp(x,a+(b-a)*i/k,o) for i in range(k+1)] for x,a,b in zip(xs,lo,hi)];v,f=grid(rows,False);add(name,v,f,mat,line=0)
def disc(name,mat,x,z,w,h,o,n=12,clip=None):
    p=[]
    for i in range(n):
        X=x+w*math.cos(2*math.pi*i/n);Z=z+h*math.sin(2*math.pi*i/n);p.append(fp(X,Z,o))
    add(name,p,[tuple(range(n))],mat,line=0)
for s in(1,-1):
    t=np.linspace(0,1,17);X=.024+.072*t;base=1.5435+.0235*t
    top=base+.0165*np.sin(np.pi*t)**.75;low=base-.0195*np.sin(np.pi*t**1.05)**.9
    rib('Oeil blanc','blanc',s*X,low,top,.0015);rib('Oeil ombre','blanc_o',s*X,top-.0075*np.sin(np.pi*t),top,.0025,1)
    def iris(r,rh,cz,mat,o,x0=.0585,ch=None):
        xs=np.linspace(x0-r,x0+r,13);d=rh*np.sqrt(np.clip(1-((xs-x0)/r)**2,0,1));lo=np.maximum(cz-d,np.interp(xs,X,low));hi=np.minimum(cz+d,np.interp(xs,X,top));hi=np.maximum(hi,lo);rib('Iris',mat,s*xs,lo,hi,o)
    iris(.0205,.0235,1.556,'iris_bord',.0032);iris(.0182,.021,1.556,'iris_h',.0042);iris(.0172,.0145,1.5475,'iris_b',.0052);iris(.0045,.0165,1.5555,'pupille',.0062)
    disc('Eclat','blanc',s*.0585-.006,1.5655,.0042,.0045,.0085,8);disc('Eclat2','iris_c',s*.0585+.004,1.5455,.0055,.003,.0072,8)
    # paupiere, cils, sourcil
    th=.0035+.0065*np.sin(np.pi*t*.8)
    Xl=np.r_[X,.104,.112];rib('Paupiere','trait',s*Xl,np.r_[top-.001,1.5695,1.583],np.r_[top+th,1.5805,1.583],.009,1)
    rib('Bas oeil','trait',s*X[7:],low[7:]-.0022*np.linspace(.2,1,10),low[7:]+.0003,.008,1)
    rib('Pli','peau_o',s*X[3:],(top+th+.0045)[3:],(top+th+.0062)[3:],.004,1)
    xb=np.linspace(.016,.108,11);u=(xb-.016)/.092;zb=1.588+.030*u-.012*u**3+.004*np.sin(np.pi*u);rib('Sourcil','trait',s*xb,zb-.0042*(1-u)**.6,zb+.0032*(1-u)**.6,.006,1)
xm=np.linspace(-.027,.031,15);u=(xm+.027)/.058;zm=1.4655+.0055*u**2-.002*np.sin(np.pi*u)
rib('Bouche','trait_b',xm,zm-.0017*np.sin(np.pi*u)-.0003,zm+.0012*np.sin(np.pi*u)+.0003,.003,1)
xl=np.linspace(-.014,.017,9);u=(xl+.014)/.031;rib('Levre','peau_o',xl,1.4585-.0032*np.sin(np.pi*u),1.4585+.0012*np.sin(np.pi*u),.002,1)
rib('Nez','peau_o',np.linspace(-.006,.006,5),[1.4905]*5,1.4905+.003*np.sin(np.pi*np.linspace(0,1,5)),.0015,1)
# ============ CHEVEUX (repere tete V12, metres)
def hp(ph,z,k):
    a=math.radians(ph);R=math.sqrt(max(0,1-((z-1.60)/.183)**2)) if z>1.60 else 1;return np.array([k*.143*R*math.sin(a),.012-k*.166*R*math.cos(a),z])
def lock(name,pts,m=3,th=.42,n=8,tip0=.62,polar=True):
    A=np.array([[*(hp(p[0],p[1],p[2]) if polar else p[:3]),p[-1]] for p in pts]);C=cr(A,m);L=len(C);rows=[];tip=[]
    for i in range(L):
        p=C[i,:3];t=unit(C[min(i+1,L-1),:3]-C[max(i-1,0),:3]);o=p-np.array([0,.012,1.585]);o=o-t*(o@t);o=unit(o);sd=np.cross(o,t);w=max(C[i,3],.0008)
        rows.append([H(p+w*(sd*math.cos(2*math.pi*k/n)+o*th*math.sin(2*math.pi*k/n)*(1.15 if k==n//4 else 1))) for k in range(n)]);tip+=[np.clip((i/(L-1)-tip0)/(1-tip0),0,1)]*n
    v,f=grid(rows,True,True,True);return add(name,v,f,'cheveux',True,tip)
# calotte
rows=[];tp=[]
for z in(1.475,1.49,1.515,1.56,1.62,1.67,1.71,1.745,1.768,1.780):
    r=[]
    for j in range(24):
        ph=j*15;b=min(ph,360-ph);zz=max(z,np.interp(b,[0,40,62,80,110,180],[1.675,1.665,1.61,1.55,1.51,1.475]));r.append(H(hp(ph,zz,1.045)));tp.append(0)
    rows.append(r)
v,f=grid(rows,True,False,True);add('Calotte',v,f,'calotte',True,tp)
R=(35,1.772,1.0,.022)
fr=[[R,(12,1.768,1.06,.042),(-24,1.722,1.12,.050),(-46,1.655,1.18,.044),(-55,1.59,1.23,.032),(-52,1.535,1.27,.018),(-46,1.495,1.28,.001)],
 [R,(24,1.76,1.07,.032),(4,1.725,1.13,.042),(-14,1.675,1.19,.038),(-25,1.63,1.22,.025),(-28,1.59,1.23,.012),(-27,1.562,1.22,.001)],
 [R,(-2,1.778,1.06,.045),(-48,1.742,1.12,.054),(-72,1.665,1.22,.050),(-78,1.575,1.36,.040),(-73,1.49,1.48,.026),(-62,1.425,1.52,.013),(-54,1.385,1.48,.001)],
 [R,(-35,1.782,1.06,.045),(-88,1.742,1.12,.054),(-101,1.65,1.24,.048),(-100,1.55,1.42,.036),(-93,1.475,1.58,.021),(-86,1.45,1.74,.001)],
 [R,(-15,1.780,1.07,.040),(-62,1.735,1.15,.044),(-86,1.64,1.29,.036),(-88,1.53,1.42,.026),(-80,1.44,1.50,.013),(-72,1.39,1.50,.001)],
 [R,(28,1.752,1.08,.018),(13,1.705,1.15,.021),(3,1.66,1.20,.016),(-3,1.615,1.21,.001)],
 [R,(45,1.752,1.06,.036),(54,1.70,1.11,.042),(63,1.62,1.15,.036),(64,1.55,1.19,.026),(58,1.49,1.21,.014),(50,1.455,1.20,.001)],
 [R,(62,1.75,1.06,.040),(84,1.68,1.12,.046),(90,1.58,1.19,.040),(86,1.50,1.27,.025),(75,1.435,1.34,.001)],
 [R,(38,1.758,1.05,.030),(32,1.725,1.09,.030),(37,1.69,1.11,.022),(44,1.66,1.12,.001)]]
for i,p in enumerate(fr):lock('Meche avant',p,th=.36,tip0=.86 if i in(1,5,8) else .62)
ln=[1.41,1.47,1.395,1.45,1.40,1.46,1.385,1.44,1.41]
for i in range(9):
    ph=103+i*19.5;o=i%2;k=1.09+.055*o;d=(-9,7,-6,10,-8,6,-10,8,9)[i]
    lock('Meche arriere',[(80 if ph<180 else -20,1.779,1.02,.026),(ph*.75+22 if ph<180 else ph*1.01,1.755,1.06,.040),(ph,1.69,k,.045),(ph+d*.2,1.60,k+.05,.044),(ph+d*.7,1.51,k+.09,.030),(ph+d*1.8,ln[i],k+.15,.001)],tip0=.6,th=.36)
# queue haute : S du dessin
qx=lambda X,Y:((X-1210)*.002985,1.4175+(149-Y)*.002985)
def tail(pts,**k):lock('Queue',[(*[qx(X,Y)[0],y,qx(X,Y)[1]],w) for X,Y,y,w in pts],polar=False,**k)
tail([(1232,42,.02,.030),(1240,30,.03,.045),(1258,23,.045,.058),(1280,32,.06,.064),(1298,56,.07,.066),(1306,88,.07,.064),(1298,120,.06,.058),(1284,148,.045,.050),(1280,172,.035,.042),(1294,192,.03,.036),(1305,212,.035,.022),(1296,232,.04,.001)],m=4,th=.62,n=10,tip0=.38)
tail([(1236,40,-.01,.018),(1256,32,.0,.030),(1282,46,.01,.036),(1303,76,.02,.036),(1311,108,.025,.030),(1302,136,.02,.024),(1306,152,.015,.014),(1318,150,.012,.001)],m=3,th=.7,tip0=.45)
tail([(1238,36,.06,.018),(1262,28,.08,.032),(1292,44,.10,.034),(1314,82,.11,.034),(1318,112,.10,.026),(1309,142,.09,.02),(1296,176,.08,.016),(1284,205,.075,.001)],m=3,th=.7,tip0=.42)
a=np.linspace(0,2*np.pi,11)[:-1];c=np.array([.078,.02,1.755]);d=unit(np.array([.45,.1,.9]));u=unit(np.cross(d,(0,1,0)));w=np.cross(d,u)
tube('Attache',[H(c+.031*(u*math.cos(q)+w*math.sin(q))) for q in a],.0055,'or',5,True)
# barrette serrure
def plate(name,pts,c,ex,ez,th,mat,sm_=False,dish=0):
    ex,ez=unit(np.array(ex,float)),unit(np.array(ez,float));n=unit(np.cross(ex,ez));p=[np.array(c)+ex*x+ez*z for x,z in pts];k=len(p)
    v=[q+n*(th) for q in p]+[q-n*th*.4 for q in p];return add(name,v,[tuple(range(k)),tuple(range(2*k-1,k-1,-1))]+[(i,i+k,(i+1)%k+k,(i+1)%k) for i in range(k)],mat,sm_,line=.7)
def keyhole(r,n=10):
    o=[(r*math.sin(t),r*math.cos(t)) for t in np.linspace(-2.5,2.5,n)];return o+[(r*1.0,-r*2.4),(-r*1.0,-r*2.4)]
cp=hp(42,1.672,1.34);nx=unit(np.array([math.cos(math.radians(38)),math.sin(math.radians(38)),-.12]));nz=unit(np.array([.1,.0,1.]))
nn=unit(np.cross(nx,nz))
plate('Barrette',keyhole(.024),H(cp),nx,nz,.0035,'or')
c2=H(cp)+nn*.0042
def flat(name,pts,c,ex,ez,mat):add(name,[np.array(c)+np.array(ex)*x+np.array(ez)*z for x,z in pts],[tuple(range(len(pts)))],mat,line=0)
M['Barrette']=(( M['Barrette'][0]-H(cp))*np.array([.66]*3)+H(cp),*M['Barrette'][1:])
flat('Trou',keyhole(.0066),c2-nn*.0012,nx,nz,'trait')
# gouttes
for X,Y,r in((1318,42,.010),(1323,98,.012),(1318,118,.006),(1302,236,.008),(1124,146,.012),(1133,157,.006),(1136,100,.006)):
    ball('Goutte',((X-1210)*K,.0,(910-Y)*K),r,'goutte',10,(1,1,1.12))
exec(open('armure.py').read())

def decal(name,pts,w,mat):
    P=cr(pts,3);L=len(P);A_=[];B_=[]
    for i in range(L):
        t=unit(P[min(i+1,L-1)]-P[max(i-1,0)]);q=np.array([-t[1],t[0]])*w*math.sin(math.pi*(i+.15)/(L-.7));A_.append(front(*(P[i]+q),.0016));B_.append(front(*(P[i]-q),.0016))
    v,f=grid([A_,B_],False);add(name,v,f,mat,line=0)
decal('Nombril',[(0,1.196),(0,1.183),(0,1.170)],.0032,'peau_o')
decal('Ventre',[(0,1.262),(0,1.24),(0,1.215)],.0011,'peau_o')
for s in(1,-1):
    decal('Cotes',[(s*.052,1.262),(s*.040,1.252),(s*.026,1.258)],.0016,'peau_o');decal('Aine',[(s*.098,1.098),(s*.086,1.070),(s*.07,1.053)],.0014,'peau_o') if 0 else None
    decal('Reflet ventre',[(s*.026,1.192),(s*.028,1.175),(s*.025,1.160)],.0034,'blanc_p')
    decal('Reflet cuisse',[(s*.093,.985),(s*.095,.945),(s*.094,.885)],.0058,'blanc_p')
import pickle;pickle.dump(M,open('mira.pkl','wb'))
tri=lambda f:sum(len(q)-2 for q in f)
from collections import Counter
C=Counter()
for k,(v,f,*_) in M.items():C[k.split('.')[0]]+=tri(f)
print(sum(C.values()),dict(C))
