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
    y+=bk*.011*G(ax,.072,.050)*sm((1.10-z)/.09)*sm((z-.946)/.044)
    y-=bk*.013*G(z,.942,.017)*G(ax,.062,.055)
    y-=bk*.015*G(x,0,.012)*sm((z-.965)/.02)*sm((1.09-z)/.035)
    y-=sm(-y/.03)*tr*.007*G(x,0,.026)*G(z,1.004,.024)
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
        a=2*math.pi*j/N;d=(math.sin(a),-math.cos(a),0);h=S.ray((0,yc,zz),d)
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
    zs=[.972,.962,.952,.942,.930,.912,.888,.862,.835];limb(half+cro,[legc(s,q) for q in zs],[(0,0,-1)]*9,6)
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
zone=[i for i in range(len(V)) if adj[i] and i not in bord and ((V[i][2]>1.30 and abs(V[i][0])>.05) or 0.965<V[i][2]<1.03 and V[i][1]<.05)]
for _ in range(40):
    W=V.copy()
    for i in zone:W[i]=S.near(V[i]*.5+.5*np.mean([V[j] for j in adj[i]],0))[0]
    V=W
used=np.unique(np.array(F));mp=-np.ones(len(V),int);mp[used]=np.arange(len(used))
add('Corps',V[used],[[mp[q] for q in f] for f in F],'peau')
# mains : paume, quatre doigts, pouce
for s in(1,-1):
    W0=ax_[-1]*np.array([s,1,1]);d=unit(np.array([s*.17,-.05,-1.]));w=unit(np.array([-s*.58,-.81,0.]));w=unit(w-d*(w@d));n=np.cross(d,w);n=n if n[0]*s>0 else -n # n : dos de la main
    P_=lambda t,u,v:W0+d*t+w*u+n*v
    rows=[]
    for t,hw,ht,cu in((-.012,.0165,.0150,0),(.004,.0165,.0142,0),(.020,.0185,.0135,.001),(.040,.0235,.0130,.002),(.060,.0250,.0115,.001),(.074,.0240,.0098,0),(.081,.0205,.0070,0)):
        rows.append([P_(t,cu+hw*math.cos(2*math.pi*k/12),ht*math.sin(2*math.pi*k/12)*(1 if math.sin(2*math.pi*k/12)>0 else .85)) for k in range(12)])
    v,f=grid(rows,True,True,True);add('Main',v,f,'peau')
    def doigt(b,dr,L,r,curl,m=5):
        p=np.array(b);dr=unit(dr);pts=[p-dr*.012];rr=[r*.95]
        for i in range(m):
            pts.append(p.copy());rr.append(r*(1-.115*i));a=curl*(1+.4*i);dr=unit(dr*math.cos(a)-n*math.sin(a));p=p+dr*L/m
        pts+=[p-dr*.003,p+dr*.0015];rr+=[r*.42,r*.12];tube('Doigt',pts,rr,'peau',7,up=tuple(w))
    for u,L,r,sp,cu in((.0170,.074,.0068,.14,.05),(.0058,.082,.0070,.03,.10),(-.0058,.076,.0067,-.09,.16),(-.0160,.060,.0059,-.22,.22)):doigt(P_(.076,u,0),d+w*sp,L,r,cu)
    doigt(P_(.026,.0145,-.004),d*.90+w*.46-n*.16,.054,.0078,.04,4)
def out(p,o):
    h,n=S.near(p)
    if (np.array(p)-h)@n<-.0001 and False:n=-n
    return h+n*o
def body(phi,z,o,yc=.0):
    """point du tronc a l'angle phi (0 devant, + vers sa gauche)"""
    a=math.radians(phi);h=S.ray((0,yc,z),(math.sin(a),-math.cos(a),0));n=S.near(h)[1];return h+n*o
# ============ TETE
HS=.66;HC=np.array([0,.012,1.4175]);HT=np.array([0,-.004,1.495])
def H(p):
    p=np.array(p,float);z=p[...,2];p[...,2]=np.where(z>1.64,1.64+(z-1.64)*.80,z);return (p-HC)*HS+HT
Hq=lambda p:(np.array(p,float)-HC)*HS+HT+np.array([0,0,.004])
fz=FV.copy()
# largeur du visage relevee sur le dessin (demi-largeur par niveau)
fe=np.array([d.vertices[:] for d in face.edges])
def demi(z):
    a,b=FV[fe[:,0]],FV[fe[:,1]];q=(a[:,2]<z)!=(b[:,2]<z);a,b=a[q],b[q];return np.abs(a[:,0]+(b[:,0]-a[:,0])*(z-a[:,2])/(b[:,2]-a[:,2])).max()
hz=np.linspace(1.4195,1.742,70);hw=np.array([demi(q) for q in hz])
# joues pleines jusqu'a la machoire, puis menton arrondi
ci=np.interp(hz,[1.4175,1.4215,1.429,1.438,1.447,1.456,1.465,1.4727,1.486,1.50,1.52,1.54,1.57,1.60,1.66,1.75],[.0065,.0140,.0240,.0350,.0455,.0550,.0632,.0692,.0765,.0820,.0875,.0905,.0925,.0960,.103,.10])
k_=np.clip(ci/hw,.12,1.25);k_=np.convolve(np.pad(k_,1,'edge'),[.25,.5,.25],'valid')
fz[:,0]*=np.interp(FV[:,2],hz,k_)
# relief du visage : maillage plus fin au centre, puis profil front-nez-levres-menton
import bmesh
bm=bmesh.new();vs=[bm.verts.new(p) for p in fz];[bm.faces.new([vs[i] for i in f]) for f in FF];bm.normal_update()
ce=[e for e in bm.edges if all(abs(v.co.x)<.027 and 1.438<v.co.z<1.532 and v.co.y<-.04 for v in e.verts)]
bmesh.ops.subdivide_edges(bm,edges=ce,cuts=1,use_grid_fill=True);bmesh.ops.triangulate(bm,faces=[f for f in bm.faces if len(f.verts)>4]);bm.verts.index_update()
fz=np.array([v.co[:] for v in bm.verts]);FF=[tuple(v.index for v in f.verts) for f in bm.faces];bm.free()
def relief(P):
    P=P.copy();x,y,z=P.T;fr=sm((-y-.03)/.05);G=lambda v,c,w:np.exp(-((v-c)/w)**2)
    zt=np.array([1.4890,1.4940,1.5010,1.507,1.520,1.535,1.550,1.562]);pr=np.array([0,.0055,.0092,.0072,.0030,-.0012,-.0048,-.0010]);nez=np.interp(z,zt,pr)
    lw=np.interp(z,[1.489,1.499,1.515,1.55],[.0075,.0072,.0060,.0110])
    y=y-fr*nez*np.exp(-(np.abs(x)/lw)**1.8)
    bo=G(x,0,.020);y=y-fr*bo*(.0040*G(z,1.4672,.0042)+.0048*G(z,1.4585,.0046)-.0028*G(z,1.4632,.0016)-.0030*G(z,1.4490,.0055))-fr*G(x,0,.016)*.0050*G(z,1.4315,.0085)
    y=y+fr*.0045*G(np.abs(x),.050,.022)*G(z,1.542,.016) # creux de l'orbite
    z=np.where(z<1.54,1.54-(1.54-z)*1.055,z);return np.c_[x,y,z]
fz=relief(fz);FV=fz.copy()
kf=[f for f in FF if not all(FV[i][1]>.045 and FV[i][2]>1.47 for i in f)] # l'arriere du crane est cache par les cheveux
uq=sorted({i for f in kf for i in f});mq={i:j for j,i in enumerate(uq)};add('Visage',H(fz[uq]),[[mq[i] for i in f] for f in kf],'visage')
FB=BVHTree.FromPolygons([Vec(p) for p in FV],FF)
def fp(x,z,o):
    if 1.525<z<1.60 and abs(x)>.015:x+=math.copysign(.0025,x) # un oeil de large entre les deux yeux
    z=1.54-(1.54-z)*1.055 if z<1.54 else z
    h=FB.ray_cast(Vec((x,-1,z)),Vec((0,1,0)))[0];return H((x,(h.y if h else -.10)-o,z))
def rib(name,mat,xs,lo,hi,o,k=2):
    rows=[[fp(x,a+(b-a)*i/k,o) for i in range(k+1)] for x,a,b in zip(xs,lo,hi)];v,f=grid(rows,False);add(name,v,f,mat,line=0)
def disc(name,mat,x,z,w,h,o,n=12,clip=None):
    p=[]
    for i in range(n):
        X=x+w*math.cos(2*math.pi*i/n);Z=z+h*math.sin(2*math.pi*i/n);p.append(fp(X,Z,o))
    add(name,p,[tuple(range(n))],mat,line=0)
U=lambda X,Y:((X-440)*.000315,1.4175+(690-Y)*.000315) # pixels du gros plan du visage
def trait(name,mat,pts,w,o,mir=1):
    """trait effile suivant la surface : points (x,z), demi-largeurs"""
    P=cr([(*p,q) for p,q in zip(pts,w)],4);L=len(P);a_,b_=[],[]
    for i in range(L):
        t=P[min(i+1,L-1),:2]-P[max(i-1,0),:2];t=t/np.linalg.norm(t);q=np.array([-t[1],t[0]])*max(P[i,2],.00012);a_.append(fp(mir*(P[i,0]+q[0]),P[i,1]+q[1],o));b_.append(fp(mir*(P[i,0]-q[0]),P[i,1]-q[1],o))
    v,f=grid([a_,b_],False);add(name,v,f,mat,line=0)
for s in(1,-1):
    # contour de l'oeil : paupiere haute tendue, bas arrondi, coin externe releve
    X=np.linspace(.0235,.0805,19);u=(X-.0235)/.057
    top=np.interp(u,[0,.12,.3,.5,.7,.88,1],[1.5375,1.5424,1.5466,1.5494,1.5515,1.5526,1.5524]);top=np.convolve(np.pad(top,1,'edge'),[.25,.5,.25],'valid')
    low=np.interp(u,[0,.12,.3,.5,.7,.88,1],[1.5367,1.5333,1.5300,1.5288,1.5312,1.5398,1.5516]);low=np.convolve(np.pad(low,1,'edge'),[.25,.5,.25],'valid')
    rib('Oeil blanc','blanc',s*X,low,top,.0015);rib('Oeil ombre','blanc_o',s*X,np.maximum(low,top-.0046),top,.0024,1)
    def iris(r,rh,cz,mat,o,x0=.0505):
        xs=np.linspace(x0-r,x0+r,15);d=rh*np.sqrt(np.clip(1-((xs-x0)/r)**2,0,1));lo=np.maximum(cz-d,np.interp(xs,X,low));hi=np.minimum(cz+d,np.interp(xs,X,top));rib('Iris',mat,s*xs,lo,np.maximum(hi,lo),o)
    iris(.0124,.0146,1.5412,'iris_bord',.0032);iris(.0111,.0132,1.5412,'iris_h',.0041);iris(.0106,.0098,1.5375,'iris_b',.0050);iris(.0074,.0044,1.5330,'iris_c',.0057);iris(.0024,.0092,1.5418,'pupille',.0065)
    disc('Eclat','blanc',s*.0505-.0044,1.5455,.0024,.0026,.0088,8)
    # trait de paupiere : fin dedans, epais dehors, pointe en aile
    trait('Paupiere','trait',[(.0205,1.5345),(.0275,1.5432),(.039,1.5492),(.052,1.5524),(.066,1.5543),(.078,1.5546),(.0895,1.5590),(.0985,1.5645)],[.0004,.0012,.0019,.0025,.0031,.0034,.0018,.0001],.0092,s)
    trait('Cil','trait',[(.074,1.5552),(.0815,1.5605),(.0860,1.5655)],[.0021,.0012,.0001],.0095,s)
    trait('Cil','trait',[(.080,1.5530),(.0880,1.5545),(.0940,1.5570)],[.0019,.0010,.0001],.0095,s)
    trait('Bas oeil','trait',[(.040,1.5290),(.052,1.5278),(.064,1.5302),(.0745,1.5385),(.0825,1.5528)],[.0001,.0005,.0007,.0011,.0016],.0080,s)
    trait('Pli','peau_o',[(.028,1.5505),(.041,1.5572),(.056,1.5606),(.070,1.5615)],[.0001,.0006,.0007,.0001],.0045,s)
    # sourcil en goutte : tete ronde a l'interieur, pointe a l'exterieur
    trait('Sourcil','trait',[(.0215,1.5683),(.0245,1.5700),(.0345,1.5757),(.0480,1.5820),(.0640,1.5858),(.0820,1.5850)],[.0010,.0030,.0029,.0021,.0012,.0001],.0060,s)
# nez : eclat et narines
trait('Nez eclat','blanc_p',[(-.001,1.5090),(-.0012,1.5040),(-.0008,1.5000)],[.0002,.0013,.0002],.0015)
for x_ in(-.0050,.0042):trait('Narine','trait_b',[(x_-.0013,1.4888),(x_,1.4895),(x_+.0013,1.4888)],[.0002,.0007,.0002],.0015)
# bouche : arc en M, coin gauche releve, levres teintees
ml=[(-.0235,1.4640),(-.0165,1.4622),(-.0070,1.4640),(0,1.4622),(.0075,1.4640),(.0175,1.4630),(.0275,1.4682)]
M_=cr(ml,4);xx=M_[:,0];zz=M_[:,1];q=(xx+.0235)/.051;ep=np.sin(np.pi*np.clip(q,0,1))
rib('Levre haut','levre',xx,zz,zz+.0042*ep**.8-.0012*np.exp(-(xx/.0035)**2),.0018,1);rib('Levre bas','levre',xx,zz-.0072*ep**1.3,zz,.0018,2)
trait('Bouche','trait',ml,[.0002,.0009,.0007,.0005,.0007,.0010,.0002],.0032)
trait('Levre eclat','blanc_p',[(.001,1.4592),(.005,1.4588),(.0088,1.4596)],[.0001,.0009,.0001],.0030)
trait('Levre ombre','peau_o',[(-.0065,1.4520),(.0005,1.4508),(.0075,1.4520)],[.0001,.0009,.0001],.0016)
# ============ CHEVEUX (repere tete V12, metres)
def hp(ph,z,k):
    a=math.radians(ph);R=math.sqrt(max(0,1-((z-1.60)/.183)**2)) if z>1.60 else 1;return np.array([k*.143*R*math.sin(a),.012-k*.166*R*math.cos(a),z])
def lock(name,pts,m=3,th=.42,n=6,tip0=.62,polar=True):
    A=np.array([[*(hp(p[0],p[1],p[2]) if polar else p[:3]),p[-1]] for p in pts]);C=cr(A,m);L=len(C);rows=[];tip=[]
    for i in range(L):
        p=C[i,:3];t=unit(C[min(i+1,L-1),:3]-C[max(i-1,0),:3]);o=p-np.array([0,.012,1.585]);o=o-t*(o@t);o=unit(o);sd=np.cross(o,t);w=max(C[i,3],.0008)
        rows.append([(H if polar else Hq)(p+w*(sd*math.cos(2*math.pi*k/n)+o*th*math.sin(2*math.pi*k/n)*(1))) for k in range(n)]);tip+=[np.clip((i/(L-1)-tip0)/(1-tip0),0,1)]*n
    v,f=grid(rows,True,True,True);return add(name,v,f,'cheveux',True,tip)
# calotte
rows=[];tp=[]
for z in(1.475,1.49,1.515,1.56,1.62,1.67,1.71,1.745,1.768,1.780):
    r=[]
    for j in range(24):
        ph=j*15;b=min(ph,360-ph);zz=max(z,np.interp(b,[0,40,62,80,110,180],[1.675,1.668,1.64,1.585,1.53,1.475]));r.append(H(hp(ph,zz,1.045)));tp.append(0)
    rows.append(r)
v,f=grid(rows,True,False,True);add('Calotte',v,f,'calotte',True,tp)
R=(35,1.772,1.0,.022)
fr=[[R,(14,1.768,1.06,.040),(-12,1.725,1.12,.048),(-33,1.665,1.18,.043),(-50,1.61,1.24,.030),(-61,1.57,1.29,.016),(-70,1.54,1.33,.001)],
 [R,(27,1.758,1.07,.028),(17,1.71,1.14,.034),(11,1.655,1.20,.030),(4,1.600,1.23,.022),(-3,1.553,1.23,.011),(-8,1.515,1.22,.001)],
 [R,(-2,1.778,1.06,.045),(-48,1.742,1.12,.054),(-72,1.665,1.22,.050),(-78,1.575,1.36,.040),(-73,1.49,1.48,.026),(-62,1.425,1.52,.013),(-54,1.385,1.48,.001)],
 [R,(-35,1.782,1.06,.045),(-88,1.742,1.12,.054),(-101,1.65,1.24,.048),(-100,1.55,1.42,.036),(-93,1.475,1.58,.021),(-86,1.45,1.74,.001)],
 [R,(-15,1.780,1.07,.040),(-62,1.735,1.15,.044),(-86,1.64,1.29,.036),(-88,1.53,1.42,.026),(-80,1.44,1.50,.013),(-72,1.39,1.50,.001)],
 [R,(22,1.756,1.08,.026),(0,1.705,1.15,.030),(-13,1.65,1.20,.024),(-22,1.61,1.22,.012),(-27,1.582,1.22,.001)],
 [R,(45,1.752,1.06,.036),(54,1.70,1.11,.042),(63,1.62,1.15,.036),(64,1.55,1.19,.026),(58,1.49,1.21,.014),(50,1.455,1.20,.001)],
 [R,(62,1.75,1.06,.040),(84,1.68,1.12,.046),(90,1.58,1.19,.040),(86,1.50,1.27,.025),(75,1.435,1.34,.001)],
 [R,(38,1.758,1.05,.030),(32,1.725,1.09,.030),(37,1.69,1.11,.022),(44,1.66,1.12,.001)]]
for i,p in enumerate(fr):lock('Meche avant',p,th=.36,tip0=.86 if i in(1,5,8) else .62)
for s in(1,-1): # meches fines contre les joues, pointes claires
    # devant l'oreille : la premiere borde la joue et resserre le visage
    lock('Meche joue',[(s*50,1.715,1.08,.024),(s*53,1.655,1.04,.030),(s*55,1.590,1.00,.027),(s*56,1.530,.98,.022),(s*52,1.488,.97,.012),(s*44,1.468,.96,.001)],m=2,tip0=.62,th=.30)
    for ph,ze,k,w,o in((70,1.438,.98,.027,9),(86,1.425,1.06,.031,-6),(101,1.448,1.09,.030,5)):
        lock('Meche joue',[(s*ph*.9,1.70,1.04,.022),(s*ph,1.63,k+.02,w),(s*ph,1.55,k+.03,w*.95),(s*(ph+o*.4),1.495,k+.07,w*.62),(s*(ph+o),ze,k+.17,.001)],m=2,tip0=.45,th=.34)
ln=[1.41,1.47,1.395,1.45,1.40,1.46,1.385,1.44,1.41]
for i in range(9):
    ph=103+i*19.5;o=i%2;k=1.09+.055*o;d=(-9,7,-6,10,-8,6,-10,8,9)[i]
    lock('Meche arriere',[(80 if ph<180 else -20,1.779,1.02,.026),(ph*.75+22 if ph<180 else ph*1.01,1.755,1.06,.040),(ph,1.69,k,.045),(ph+d*.2,1.60,k+.05,.044),(ph+d*.7,1.51,k+.09,.030),(ph+d*1.8,ln[i],k+.15,.001)],m=2,tip0=.6,th=.36)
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
    ball('Goutte',((X-1210)*K,.0,(910-Y)*K),r,'goutte',8,(1,1,1.12))
def dos(x,z,o):
    h=S.ray((x,.5,z),(0,-1,0));h=S.near((x,.06,z))[0] if h is None else h;n=S.near(h)[1];return h+n*o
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
import pickle;pickle.dump(M,open('mira.pkl','wb'))
tri=lambda f:sum(len(q)-2 for q in f)
from collections import Counter
C=Counter()
for k,(v,f,*_) in M.items():C[k.split('.')[0]]+=tri(f)
print(sum(C.values()),dict(C))
