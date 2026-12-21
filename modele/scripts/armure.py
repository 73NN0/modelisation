A=lambda *a:np.array(a,float)
px=lambda X,Y:((X-1210)*K,(910-Y)*K)
# ---- foulard : col evase, ouvert devant, second pli en pointe (releve au pixel)
rows=[];nf=32
for hw,df,db,Yf,Ys_,Yb in((15,.036,.040,166,166,162),(25,.060,.058,161,157,153),(38,.092,.074,158,150.5,147),(39,.095,.076,159.2,151.8,148.2),(34.5,.088,.068,165,161,159),(31,.080,.062,168.5,166,165),(36,.092,.070,170.5,168.5,168),(36.5,.095,.071,176,171.5,171),(34,.090,.068,183,176,176),(27,.070,.056,188,179.5,180),(20,.050,.044,184,178,178)):
    row=[]
    for j in range(nf):
        a=2*math.pi*j/nf;c_,s_=math.cos(a),math.sin(a);x=hw*K*np.sign(s_)*abs(s_)**.95;y=-.004-(df*c_ if c_>0 else db*c_)
        Y=Ys_+((Yf-Ys_)*max(0,c_)**1.7 if c_>0 else (Yb-Ys_)*abs(c_)**1.5)+.9*math.sin(3*a+hw)*(hw>24);row.append((x,y,(910-Y)*K))
    rows.append(row)
v,f=grid(rows);add('Foulard',v,f,'rouge')
rows=[[(r*math.sin(a),.0-r*(1.07 if math.cos(a)>0 else 1.02)*math.cos(a),z) for a in np.linspace(0,2*np.pi,17)[:-1]] for r,z in((.0385,1.478),(.0365,1.499),(.0350,1.499))];v,f=grid(rows);add('Tour de cou',v,f,'noir')
# pan qui tombe dans le dos, a sa gauche
pts=cr([(.045,.082,1.455,.024),(.062,.112,1.40,.030),(.082,.128,1.30,.036),(.108,.135,1.18,.043),(.150,.140,1.03,.050),(.183,.135,.90,.050),(.205,.125,.77,.044),(.222,.115,.64,.034),(.232,.105,.55,.022)],4)
rows=[];L=len(pts)
for i,(x,y,z,w) in enumerate(pts):
    t=i/(L-1);row=[]
    for j in range(7):
        s_=j/3-1;rag=0
        if t>.72 and j in(0,6):rag=[.010,-.012,.002,-.016,.012,-.006,-.014,.006][(i*5+j)%8]*(t-.35)*1.2
        row.append((x+(w*.80+rag)*s_*.96,y+.015*math.sin(j*2.1+t*5)*(0.5+t*.7)+.012*s_,z-.03*abs(s_)*t+.012*s_))
    rows.append(row)
v,f=grid(rows,False);b=len(rows)-1
e=[(rows[-1][j][0]+.004,rows[-1][j][1],rows[-1][j][2]-d) for j,d in enumerate((.015,.085,.030,.135,.045,.075,.012))]
n0=len(v);v+=e;f+=[(b*7+j,b*7+j+1,n0+j+1,n0+j) for j in range(6)]
add('Pan',v,f,'rouge')
ball('Noeud',(.045,.088,1.452),.024,'rouge',8,(.9,.7,1.15))
# ---- cape courte
def cape(phi,t):
    """phi 0 devant, 180 dos ; t 0 col, 1 bas"""
    a=math.radians(phi);sx,cy=math.sin(a),-math.cos(a)
    side=abs(sx);back=max(0,cy)
    rx=.066+(.187-.066)*t**.80;ry=.070+(.118-.070)*t**.7
    z0=1.447;drop=.105*side**1.5+.112*back**1.4+.060*(1-side)*(cy<0)
    z=z0-drop*(t**1.55*.85+.15*t)
    return A(rx*sx*(1 if side>.3 else 1),.014+ry*cy+(.004 if cy>0 else 0),z)
ba=[8.5,17.1,24.9,33,41.6,50,58,68,78];ph=np.array(sorted([36,42,48,54,60,66,72,78,84,90,96]+[180-q for q in ba]+[180]+[180+q for q in ba]+[360-q for q in(36,42,48,54,60,66,72,78,84,90,96)]));rows=[]
for t in np.linspace(0,1,8):
    row=[]
    for i,p in enumerate(ph):
        q=cape(p,t)
        if t==1:
            zg=0
            if 100<p<260:q[2]=np.interp(abs(p-180),[0,8.5,17.1,24.9,41.6,58,70,80],[1.392,1.350,1.374,1.360,1.388,1.384,1.368,1.352])
            if abs(p-90)<8 or abs(p-270)<8:zg=-.014;q[0]*=1.05
            q[2]+=zg
        h,n=S.near(q);dd=(q-h)@n
        if dd<.009:q=h+n*.009
        row.append(q)
    rows.append(row)
Rr=np.array(rows);v,f=grid(rows,False);add('Cape','x' and v,[q[::-1] for q in f],'noir')
nrm=unit(np.cross(np.gradient(Rr,axis=1),np.gradient(Rr,axis=0)));cen=A(0,.014,1.36);nrm*=np.sign(((Rr-cen)*nrm).sum(-1,keepdims=True))
v,f=grid([list(r) for r in Rr[2:]-nrm[2:]*.004],False);add('Doublure',v,f,'rouge',line=0)
edge=[Rr[i,0] for i in range(1,8)]+[Rr[7,j] for j in range(1,len(ph))]+[Rr[i,-1] for i in range(6,0,-1)]
tube('Galon cape',edge,.0033,'or',4,up=(0,1,.3))
# ---- soutien-gorge d'armure
def front(x,z,o):
    h=S.ray((x,-.5,z),(0,1,0))
    if h is None:h=S.near((x,-.04,z))[0]
    n=S.near(h)[1];return h+n*o
bz=lambda X,Y:px(X,Y)
out_=[(1173,211),(1206,240),(1206,254),(1186,268),(1163,262),(1157,240),(1160,225)]
mid_=[(1177,222),(1200,242),(1198,250),(1184,259),(1168,254),(1164,240),(1166,228)]
PB=dict(a=(1172.5,212,.006),a1=(1189,220,.0075),b=(1204,237,.0055),b1=(1203,245.5,.0085),c=(1161.5,227.5,.0065),d=(1171.7,236.5,.0150),e=(1183.5,254,.0150),f=(1203,250.5,.0060),g=(1184,267.5,.0105),h=(1167.5,258.5,.0050),i=(1158,240,.0045),m=(1186,232,.0140),n=(1190,245,.0155))
for s in(1,-1):
    kk=list(PB);vv=[front(s*abs((PB[k][0]-1211.5)*K),(910-PB[k][1])*K,PB[k][2]) for k in kk];ix=kk.index
    fc=[('a','a1','m'),('a1','b','m'),('b','b1','m'),('b1','d','m'),('d','c','m'),('c','a','m'),('d','b1','n'),('b1','f','n'),('f','e','n'),('e','d','n'),('c','d','i'),('d','e','i'),('e','h','i'),('e','f','g'),('e','g','h')]
    add('Coque',vv,[tuple(ix(q) for q in (t if s<0 else t[::-1])) for t in fc],'plaque',False)
    def arete(ks,r,cl=False):
        P=[];q=ks+([ks[0]] if cl else [])
        for u,w_ in zip(q,q[1:]):
            for t in(0,.5):P.append(vv[ix(u)]*(1-t)+vv[ix(w_)]*t+A(0,-.0006,0))
        if not cl:P.append(vv[ix(q[-1])])
        tube('Galon coque',P,r,'or',4,cl)
    arete(['a','a1','b','b1','f','g','h','i','c'],.0026,True);arete(['c','d','b1'],.0016);arete(['d','e','f'],.0016);arete(['e','g'],.0014)
    # bretelle vers la nuque, boucle
    st=[front(s*.073,1.376,.007),front(s*.066,1.395,.006),front(s*.058,1.412,.007),A(s*.05,-.045,1.435)]
    tube('Bretelle',cr(st,3),.0050,'noir',4,flat=.4);tube('Boucle',[st[0]+A(s*u*.0095,-.004,w*.0095) for u,w in((-1,-1),(1,-1),(1,1),(-1,1))],.0022,'or',4,True)
    # dos
    b=[body(s*q,1.312-.004*math.sin(math.radians(q)),.004) for q in(70,85,100,115,130,145,160,172)]
    b2=[p+A(0,0,.013) for p in b];v,f=grid([b,b2],False);add('Bande dos',v,f if s<0 else [q[::-1] for q in f],'noir')
c=A(0,front(.030,(910-246)*K,.0045)[1],(910-246)*K)
plate('Medaillon',[(.0165*math.sin(t),.0215*math.cos(t)) for t in np.linspace(0,2*np.pi,13)[:-1]],c,(1,0,0),(0,0,1),.004,'or')
flat('Trou',keyhole(.0052),c+A(0,-.0046,.003),A(1,0,0),A(0,0,1),'trait')
p=body(180,1.318,.007);tube('Boucle dos',[p+A(u*.011,0,w*.010) for u,w in((-1,-1),(1,-1),(1,1),(-1,1))],.0023,'or',4,True)
# ---- ceintures : sangles epaisses de 26 mm
def ptab(T):
    p,z=zip(*sorted(T));p=np.array(p);z=np.array(z);return lambda q:float(np.interp((q+180)%360-180,p,z))
def lisse(f,w=14):return lambda q:np.mean([f(q+d) for d in(-w,-w/2,0,w/2,w)])
def sangle(zf,qs,ferme,name,o=.0025,ep=.0060,h=.013):
    rows=[]
    for q in qs:
        z=zf(q);k=.004*math.cos(math.radians(q)) ;hi=body(q,z+h,o);lo=body(q,z-h,o);m=unit((hi+lo)/2*A(1,1,0))
        rows.append([lo,lo+m*ep,hi+m*ep,hi])
    if ferme:rows.append(rows[0])
    for a_,b_ in((0,1),(1,2),(2,3)):v,f=grid([[r[a_],r[b_]] for r in rows],False);add(name,v,f,'cuir',True)
    if not ferme:add(name,rows[0]+rows[-1],[(3,2,1,0),(4,5,6,7)],'cuir',False)
z2=lisse(ptab([(-180,1.128),(-135,1.108),(-90,1.090),(-40,1.076),(0,1.102),(45,1.128),(90,1.150),(135,1.144),(180,1.128)]))
z1=lisse(ptab([(-180,1.10),(-125,1.108),(-85,1.142),(-45,1.128),(0,1.102),(40,1.084),(75,1.078),(180,1.078)]))
sangle(z1,np.arange(-120,76,9.75),False,'Ceinture');sangle(z2,np.arange(0,360,11.25),True,'Ceinture',o=.0070)
for q in(33,152): # passants
    p=[body(q+d,z2(q)+u*.0155,.0145) for d,u in((-3,-1),(3,-1),(3,1),(-3,1))];p2=[body(q+d,z2(q)+u*.0155,.004) for d,u in((-3,-1),(3,-1),(3,1),(-3,1))]
    add('Passant',p+p2,[(0,1,2,3),(4,7,6,5)]+[(i,i+4,(i+1)%4+4,(i+1)%4) for i in range(4)],'cuir_c',False,line=.7)
for q,zf,o in((-38,z1,.0092),(-27,z1,.0092),(22,z2,.0138),(48,z2,.0138),(196,z2,.0138),(216,z2,.0138),(236,z2,.0138)):p_=body(q,zf(q),o+.0008);e1=A(math.cos(math.radians(q)),math.sin(math.radians(q)),0);add('Oeillet',[p_+e1*.0021*math.cos(a)+A(0,0,.0021*math.sin(a)) for a in np.linspace(0,2*np.pi,7)[:-1]],[tuple(range(6))],'trait',line=0)
c=front(0,1.102,.0185)
v=[c+A(u*r,-d,w*r) for r,d in((.027,0),(.0225,.0045),(.0165,.0045),(.013,0)) for u,w in((0,-1),(1,0),(0,1),(-1,0))]
add('Boucle losange',v,[(i*4+j,i*4+(j+1)%4,i*4+4+(j+1)%4,i*4+4+j) for i in range(3) for j in range(4)],'or',False)
flat('Fond boucle',[(0,-.0165),(.0165,0),(0,.0165),(-.0165,0)],c+A(0,.0012,0),A(1,0,0),A(0,0,1),'cuir_f');tube('Ardillon',[c+A(-.004,-.002,.003),c+A(.004,-.004,.001)],.0017,'or',4)
# ---- bikini : la peau elle-meme, decoupee par une fonction de bord puis decalee
cv_,cf_=M['Corps'][0],M['Corps'][1];Nv=np.zeros_like(cv_)
me_=bpy.data.meshes.new('t');me_.from_pydata(cv_.tolist(),[],[list(q) for q in cf_]);import bmesh as _b
bm_=_b.new();bm_.from_mesh(me_);_b.ops.recalc_face_normals(bm_,faces=bm_.faces);bm_.normal_update();Nv=np.array([q.normal[:] for q in bm_.verts]);cf_=[tuple(q.index for q in f_.verts) for f_ in bm_.faces];bm_.free()
if sum(Nv[i]@(cv_[i]*A(1,1,0)) for i in range(0,len(cv_),7))<0:Nv=-Nv
fT=lambda x:min(1.022+.60*x,1.080);bT=lambda x:min(1.044+.40*x,1.080)
fL=lambda x:np.interp(x,[0,.0150,.0190,.026,.036,.046,.056,.0645,.075,.095,.12,.2],[.90,.90,.9810,.9890,1.000,1.013,1.028,1.041,1.052,1.060,1.064,1.066])
bL=lambda x:np.interp(x,[0,.0115,.0145,.0185,.028,.042,.057,.073,.089,.105,.12,.2],[.90,.90,.9660,.9740,.989,1.005,1.021,1.037,1.050,1.060,1.064,1.066])
def bord(p):
    x=abs(p[0]);t=float(sm((p[1]+.004)/.05+.5));top=fT(x)*(1-t)+bT(x)*t;leg=fL(x)*(1-t)+bL(x)*t;return top,leg
F_tissu=lambda p:min(bord(p)[0]-p[2],p[2]-bord(p)[1],p[2]-(zc_-.0050+.80*max(0,abs(p[0])-.0125)))
def F_or(p):
    top=bord(p)[0];h=.0135-.045*max(0,abs(p[0])-.0)*1.0;h=max(h,.0085);return min(top+h-p[2],p[2]-top+.0008,(.088-abs(p[0]))*.6)
def lisser(V_,fs,n):
    vo=[set() for _ in V_];c_={}
    for q in fs:
        for i in range(len(q)):a_,b_=q[i],q[(i+1)%len(q)];vo[a_].add(b_);vo[b_].add(a_);e=(min(a_,b_),max(a_,b_));c_[e]=c_.get(e,0)+1
    fx={i for e,k in c_.items() if k==1 for i in e}
    for _ in range(n):W=V_.copy();[W.__setitem__(i,V_[i]*.5+.5*np.mean([V_[j] for j in vo[i]],0)) for i in range(len(V_)) if i not in fx and vo[i]];V_=W
    return V_
zc_=[q[2] for q in cv_ if abs(q[0])<.006 and .955<q[2]<1.0 and abs(q[1])<.04];print('entrejambe',np.round(sorted(zc_)[:6],4));zc_=min(zc_)
def decoupe(name,F,o,mat,rim=None,lisse=True):
    T_=[]
    for q in cf_:
        P=cv_[list(q)]
        if P[:,2].min()>1.16 or P[:,2].max()<.93 or np.abs(P[:,0]).max()>.19:continue
        for t in((0,1,2),(0,2,3)):
            if len(q)>t[2]:T_.append([(cv_[q[i]],Nv[q[i]]) for i in t])
    for niv in range(2):
        n_=[]
        for t in T_:
            m_=[((t[i][0]+t[(i+1)%3][0])/2,(t[i][1]+t[(i+1)%3][1])/2) for i in range(3)];n_+=[[t[0],m_[0],m_[2]],[m_[0],t[1],m_[1]],[m_[2],m_[1],t[2]],[m_[0],m_[1],m_[2]]]
        T_=n_
    vs,ky,fs={},[],[]
    def vid(p,n):
        k=tuple(np.round(p,6))
        if k not in vs:vs[k]=len(ky);ky.append((p,n))
        return vs[k]
    for t in T_:
        fv=[F(p) for p,_ in t];po=[]
        for i in range(3):
            j=(i+1)%3
            if fv[i]>0:po.append(t[i])
            if (fv[i]>0)!=(fv[j]>0):u=fv[i]/(fv[i]-fv[j]);po.append((t[i][0]*(1-u)+t[j][0]*u,t[i][1]*(1-u)+t[j][1]*u))
        if len(po)>2:
            ids=[vid(*q) for q in po];ids=[q for i,q in enumerate(ids) if q!=ids[i-1]]
            if len(ids)>2:fs.append(tuple(ids))
    P=np.array([p for p,_ in ky]);Nn=unit(np.array([n for _,n in ky]));V_=np.array([(lambda h:p*.25+h*.75 if np.linalg.norm(h-p)<.004 else p)(S.near(p)[0]) for p in P])+Nn*o;V_=lisser(V_,fs,2);ed={}
    for q in fs:
        for i in range(len(q)):e=(q[i],q[(i+1)%len(q)]);ed[e]=1
    bd=[e for e in ed if (e[1],e[0]) not in ed];dehors=len(V_);idx={};V2=list(V_)
    for e in bd:
        for i in e:
            if i not in idx:idx[i]=len(V2);V2.append(P[i]-Nn[i]*.0012)
    fs2=list(fs)+[(e[1],e[0],idx[e[0]],idx[e[1]]) for e in bd];
    mt=bpy.data.meshes.new('b');mt.from_pydata([tuple(q) for q in V2],[],fs2);ob_=bpy.data.objects.new('b',mt);bpy.context.scene.collection.objects.link(ob_);dq=ob_.modifiers.new('d','DECIMATE');dq.ratio=min(1,950/max(1,sum(len(q)-2 for q in fs2)));ev=ob_.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()
    add(name,[q.co[:] for q in ev.vertices],[tuple(q.vertices) for q in ev.polygons],mat,lisse)
    # ourlet : suit la chaine de bord
    if rim:
        nx_={}
        for a_,b_ in bd:nx_.setdefault(a_,[]).append(b_)
        dg={k:len(v) for k,v in nx_.items() if len(v)>1};fin_=[b_ for _,b_ in bd if b_ not in nx_];print('BORD',len(bd),'embranchements',[(P[k]*1000).round(1).tolist() for k in dg][:8],'fins',len(fin_))
        vu=set()
        for st in list(nx_):
            if st in vu:continue
            ch=[st];vu.add(st)
            while nx_.get(ch[-1]) and nx_[ch[-1]][0] not in vu:ch.append(nx_[ch[-1]][0]);vu.add(ch[-1])
            print('chaine',len(ch),(P[ch[0]]*1000).round(1).tolist(),(P[ch[-1]]*1000).round(1).tolist())
            if len(ch)<30:continue
            C_=V_[ch];L_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.vstack([C_,C_[:1]]),axis=0),axis=1))];k_=max(12,int(L_[-1]/.013));u_=np.linspace(0,L_[-1],k_+1)[:-1];C2=np.vstack([C_,C_[:1]])
            tube('Ourlet culotte',np.c_[[np.interp(u_,L_,C2[:,q]) for q in range(3)]].T,.0013,rim,4,True)
    return V_
decoupe('Culotte',F_tissu,.0032,'tissu','noir');
for fa_,T_ in((1,fT),(-1,bT)): # galon : ruban en V pose sur le bord haut
    xs=np.r_[-np.linspace(.090,.009,8),0,np.linspace(.009,.090,8)];g_=front if fa_>0 else dos;a_,b_,c_=[],[],[]
    for x in xs:
        h=.0125-.045*abs(x);z=T_(abs(x));a_.append(g_(x,z-.0015,.0050));b_.append(g_(x,z+h*.45,.0085));c_.append(g_(x,z+h,.0035))
    v,f=grid([a_,b_,c_],False);add('Bande or',v,f,'or',True)
# ---- tassettes : deux plaques par hanche, de l'avant vers l'arriere
def tass(s,zt,zb,av,ar,o,fl,ph0,ph1):
    m=11;rows=[]
    for t in np.linspace(0,1,4):
        row=[]
        for i in range(m):
            u=i/(m-1);w=math.sin(math.pi*u)**.75
            q=(ph0+(ph1-ph0)*u)*(1-t)+(ph0+av+(ph1-ar-ph0-av)*u)*t
            zb_=zt-.026+(zb-(zt-.026))*w;z=zt+(zb_-zt)*t;p=body(s*q,max(z,1.0),o);n=unit(p*A(1,1,0));row.append(A(*(p+n*(fl*t*w))[:2],z))
        rows.append(row)
    R=np.array(rows);v,f=grid(rows,False);add('Tassette',v,f,'plaque',True)
    E=[R[0,j] for j in range(m)]+[R[i,-1] for i in(1,2,3)]+[R[3,j] for j in range(m-2,-1,-1)]+[R[i,0] for i in(2,1)]
    tube('Galon tassette',E,.0027,'or',3,True)
    for j in(1,m-2):p=R[1,j];ball('Rivet',p+unit(p*A(1,1,0))*.002,.0045,'or',6,(1,1,1))
    return R
for s in(1,-1):
    tass(s,1.080,.982,16,16,.0145,.012,34,146);tass(s,1.112,1.036,18,18,.0200,.010,38,144)
# ---- sacoche : dos plaque contre la tassette, suspendue a la ceinture
q0=50;n0=unit(A(math.sin(math.radians(40)),-math.cos(math.radians(40)),0));ex=A(-n0[1],n0[0],0);ex=ex if ex[0]>0 else -ex;up=A(0,0,1)
pt0=body(q0,1.055,.0265)
def sac(x,y,z):return pt0+ex*x+n0*y+up*z
prof_=[(-.0325,0),(-.0325,.026),(.0325,.026),(.0325,0)]
rows=[]
for z,k in((-.043,.90),(-.040,.97),(0,1.0),(.034,.97)):rows.append([sac(x*k,(y+.001)*(1.08 if z<0 else 1),z) for x,y in prof_])
v,f=grid(rows,True,True,True);add('Sacoche',v,f,'cuir',False)
# rabat : dessus puis pointe
rb=[(-.0345,-.001,.036),(.0345,-.001,.036),(.0345,.0285,.0375),(-.0345,.0285,.0375),(.0345,.0305,.008),(0,.0315,-.010),(-.0345,.0305,.008)]
v=[sac(*p) for p in rb]+[sac(p[0]*.97,p[1]-.004,p[2]-.004) for p in rb];n_=7
add('Rabat',v,[(0,1,2,3),(3,2,4,5,6),(1,8,9,2),(2,9,11,4),(4,11,12,5),(5,12,13,6),(6,13,10,3),(3,10,7,0),(7,10,9,8),(10,13,12,11,9)],'cuir_c',False)
ball('Bouton',sac(0,.0330,.004),.0055,'or',8)
for x in(-.0325,.0325):tube('Coin',[sac(x*.92,.0272,-.0435),sac(x*.99,.0272,-.036),sac(x*.80,.0278,-.0435)],.0022,'or',4)
for x in(-.020,.020): # pattes passees autour de la ceinture
    qx=q0+math.degrees(math.atan2(x,.135));zt=z2(qx)
    pe=body(qx,zt-.014,.0235);ph=body(qx,zt+.0150,.0175);pi=body(qx,zt+.0165,.0045);p0=sac(x,.004,.030);p00=sac(x,.004,-.005);P=[p00,p0,pe,(pe+ph)/2,ph,pi,body(qx,zt-.012,.0035)]
    L_=[p-ex*.0065 for p in P];R2=[p+ex*.0065 for p in P];Nn=n0*.0022
    v,f=grid([[a,b,b+Nn,a+Nn] for a,b in zip(L_,R2)],True,True,True);add('Patte',v,f,'cuir_c',False,line=.7)
    ball('Rivet patte',(pe+ph)/2+n0*.0035,.0032,'or',6)
for x,h,b_ in((-.022,.078,-.004),(-.010,.060,0),(.003,.070,.002),(.014,.064,.004)):
    a=sac(x,.010,.020);e_=sac(x+b_,.010,h);tube('Crochet',[a,(a+e_)/2,e_],.0021,'or',5);ball('Tete crochet',e_,.0042,'or',6)
# ---- bracelets : ajustes au poignet
for s in(1,-1):
    cs=ax_*A(s,1,1);i=len(ax_)-1;t=unit(cs[i]-cs[i-3]);c0=cs[i]-t*.030
    u=unit(np.cross(t,(0,1,0)));w=np.cross(u,t)
    def coupe(k,o,m=14): # section qui epouse l'avant-bras
        c=c0+t*k;r=[]
        for j in range(m):
            a=2*math.pi*j/m;h=S.ray(c,u*math.cos(a)+w*math.sin(a));r.append(np.linalg.norm(h-c) if h is not None and np.linalg.norm(h-c)<.04 else np.nan)
        r=np.array(r);r=np.where(np.isnan(r),np.nanmedian(r),r);r=(np.roll(r,1)+2*r+np.roll(r,-1))/4
        r=np.maximum(r,np.hypot(*0*np.zeros((2,1))) if 0 else r)+o
        return [c+(u*math.cos(2*math.pi*j/m)+w*math.sin(2*math.pi*j/m))*r[j] for j in range(m)]
    ks=(-.0265,-.013,0,.013,.0265);v,f=grid([coupe(k,.0050) for k in ks],True,False,False);add('Bracelet',v,f,'noir')
    for k in(-.0265,.0265):tube('Jonc',coupe(k,.0052,12),.0025,'or',4,True,up=tuple(t))
# ---- cuissardes : anneaux de la jambe, decales
for s in(1,-1):
    zs=[.868,.862,.83,.78,.73,.69,.67,.655,.64,.61,.56,.51,.46,.41,.36,.31,.28,.262,.248,.236]
    rows=[]
    for zz in zs:
        c=A(*legc(s,zz));row=[]
        for k in range(16):
            a=2*math.pi*k/16;d=A(math.cos(a),math.sin(a),0);h=S.ray(c,d);r=np.linalg.norm(h-c)
            o=.0055
            if zz<.29:o+=.004*math.sin(zz*260+math.cos(a)*1.3)
            row.append(c+d*(r+o))
        rows.append(row)
    ank=A(*legc(s,.236));yaw=math.radians(10)*s
    def ring(y,z,w,h,tilt,dx=0):
        o=[]
        for k in range(16):
            a=2*math.pi*k/16;u,v_=w*math.cos(a),h*math.sin(a) # v_ le long de l'avant-arriere bascule
            yy=y+v_*math.cos(tilt);zz=z-v_*math.sin(tilt)
            o.append(ank*A(1,0,0)+A(u*math.cos(yaw)-yy*math.sin(yaw),yy*math.cos(yaw)+u*math.sin(yaw),zz))
        return o
    for q in((.004,.205,.031,.036,.10),(.004,.175,.032,.041,.22),(-.004,.143,.033,.050,.45),(-.026,.112,.034,.054,.72),(-.058,.080,.036,.045,.95),(-.092,.052,.038,.034,1.10),(-.122,.034,.037,.0265,1.25),(-.150,.022,.030,.018,1.38),(-.176,.013,.019,.011,1.48),(-.200,.007,.006,.005,1.55)):rows.append(ring(*q))
    v,f=grid(rows,True,False,True);v=[A(p[0],p[1],max(p[2],.002)) for p in v];add('Cuissarde',v,f,'botte')
    hy=.040;c=lambda y,z:ank*A(1,0,0)+A(-y*math.sin(yaw),y,z)
    tube('Talon',[c(.018,.150),c(.034,.105),c(.044,.05),c(.046,.010),c(.046,.001)],(.024,.017,.0095,.0070,.0078),'botte',8,up=(0,1,0))
    # genouillere
    def leg(q,z,o):
        c=A(*legc(s,z));a=math.radians(q);d=A(math.sin(a),-math.cos(a),0);h=S.ray(c,d);return h+d*(o+.0055)
    band=[leg(q,.664+.004*math.cos(math.radians(q)),.003) for q in range(0,360,24)];tube('Jonc genou',band,.0050,'or',5,True)
    pc=leg(0,.664,.016);D=[leg(-34,.668,.004),leg(-12,.678,.007),leg(0,.700,.004),leg(12,.678,.007),leg(34,.668,.004),leg(12,.652,.007),leg(0,.618,.004),leg(-12,.652,.007)]
    add('Genouillere',D+[pc],[(i,(i+1)%8,8)[::-1] for i in range(8)],'or',False,line=.7)

    top=[A(*(np.array(q))) for q in rows[1]];tube('Ourlet',top,.0032,'noir',4,True)
