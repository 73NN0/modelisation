A=lambda *a:np.array(a,float)
px=lambda X,Y:((X-1210)*K,(910-Y)*K)
# ---- foulard : col a plis
rows=[]
for z,r,q in((1.500,.054,0),(1.508,.064,.3),(1.500,.074,.5),(1.482,.073,.6),(1.474,.068,.9),(1.470,.080,1.1),(1.452,.084,1.3),(1.440,.076,1.5),(1.436,.083,1.9),(1.420,.082,2.1),(1.408,.066,2.3)):
    row=[]
    for j in range(24):
        a=2*math.pi*j/24;fr_=max(0,math.cos(a));row.append(((r+.003*math.sin(3*a+q*3))*math.sin(a),.012-(r*.98+.002*math.sin(2*a+q*4))*math.cos(a),z-.017*fr_**3*(1510-z*1000+20)/110+.0055*math.sin(2*a+q*2.4)))
    rows.append(row)
v,f=grid(rows);add('Foulard',v,f,'rouge')
# pan qui tombe dans le dos, a sa gauche
pts=cr([(.045,.082,1.455,.024),(.062,.112,1.40,.030),(.082,.128,1.30,.036),(.108,.135,1.18,.043),(.150,.140,1.03,.050),(.183,.135,.90,.050),(.205,.125,.77,.044),(.222,.115,.64,.034),(.232,.105,.55,.022)],4)
rows=[];L=len(pts)
for i,(x,y,z,w) in enumerate(pts):
    t=i/(L-1);row=[]
    for j in range(7):
        s_=j/3-1;rag=0
        if t>.72 and j in(0,6):rag=(.013*((i*7+j)%3)-.010)*(t-.2)*1.3
        row.append((x+(w+rag)*s_*.96,y+.010*math.sin(j*1.9+t*7)*(0.4+t)+.012*s_,z-.03*abs(s_)*t+.012*s_))
    rows.append(row)
v,f=grid(rows,False);b=len(rows)-1
e=[(rows[-1][j][0]+.004,rows[-1][j][1],rows[-1][j][2]-d) for j,d in enumerate((.02,.07,.03,.10,.035,.06,.01))]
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
ph=np.linspace(36,324,41);rows=[]
for t in np.linspace(0,1,8):
    row=[]
    for i,p in enumerate(ph):
        q=cape(p,t)
        if t==1:
            zg=(1 if i%2 else -1)*.007 if 100<p<260 else 0
            if abs(p-90)<8 or abs(p-270)<8:zg=-.014;q[0]*=1.05
            q[2]+=zg
        h,n=S.near(q);dd=(q-h)@n
        if dd<.009:q=h+n*.009
        row.append(q)
    rows.append(row)
Rr=np.array(rows);v,f=grid(rows,False);add('Cape','x' and v,[q[::-1] for q in f],'noir')
nrm=unit(np.cross(np.gradient(Rr,axis=1),np.gradient(Rr,axis=0)));cen=A(0,.014,1.36);nrm*=np.sign(((Rr-cen)*nrm).sum(-1,keepdims=True))
v,f=grid([list(r) for r in Rr[2:]-nrm[2:]*.004],False);add('Doublure',v,f,'rouge',line=0)
edge=[Rr[i,0] for i in range(1,8)]+[Rr[7,j] for j in range(1,41)]+[Rr[i,40] for i in range(6,0,-1)]
tube('Galon cape',edge,.0033,'or',4,up=(0,1,.3))
# ---- soutien-gorge d'armure
def front(x,z,o):
    h=S.ray((x,-.5,z),(0,1,0))
    if h is None:h=S.near((x,-.04,z))[0]
    n=S.near(h)[1];return h+n*o
bz=lambda X,Y:px(X,Y)
out_=[(1173,211),(1206,240),(1206,254),(1186,268),(1163,262),(1157,240),(1160,225)]
mid_=[(1177,222),(1200,242),(1198,250),(1184,259),(1168,254),(1164,240),(1166,228)]
for s in(1,-1):
    pt=lambda q,o:front(s*abs((q[0]-1210)*K),(910-q[1])*K,o)
    def dens(L):
        o=[]
        for i in range(len(L)):
            a,b=np.array(L[i]),np.array(L[(i+1)%len(L)]);o+=[a,(a+b)/2]
        return o
    O=[pt(q,.0045) for q in dens(out_)];Mi=[pt(q,.0125) for q in dens(mid_)];c=pt((1181,241),.0145);n=len(O)
    v=O+Mi+[c];f=[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]+[(i+n,(i+1)%n+n,2*n) for i in range(n)]
    if s>0:f=[q[::-1] for q in f]
    add('Coque',v,f,'plaque',False);tube('Galon coque',[pt(q,.0065) for q in dens(out_)],.0030,'or',4,True)
    for a_,b_ in(((1206,247),(1181,241)),((1181,241),(1186,268)),((1181,241),(1157,240))):
        tube('Nervure',[pt(np.array(a_)*(1-t)+np.array(b_)*t,.0125+.003*math.sin(math.pi*t)) for t in np.linspace(0,1,5)],.0016,'or',4)
    # bretelle vers la nuque, boucle
    st=[front(s*.073,1.376,.007),front(s*.066,1.395,.006),front(s*.058,1.412,.007),A(s*.05,-.045,1.435)]
    tube('Bretelle',cr(st,3),.0050,'noir',4,flat=.4);tube('Boucle',[st[0]+A(s*u*.0095,-.004,w*.0095) for u,w in((-1,-1),(1,-1),(1,1),(-1,1))],.0022,'or',4,True)
    # dos
    b=[body(s*q,1.312-.004*math.sin(math.radians(q)),.004) for q in(70,85,100,115,130,145,160,172)]
    b2=[p+A(0,0,.013) for p in b];v,f=grid([b,b2],False);add('Bande dos',v,f if s<0 else [q[::-1] for q in f],'noir')
c=front(0,(910-250)*K,.0)+A(0,-.017,.002)
plate('Medaillon',[(.0165*math.sin(t),.0215*math.cos(t)) for t in np.linspace(0,2*np.pi,13)[:-1]],c,(1,0,0),(0,0,1),.004,'or')
flat('Trou',keyhole(.0052),c+A(0,-.0046,.003),A(1,0,0),A(0,0,1),'trait')
p=body(180,1.318,.007);tube('Boucle dos',[p+A(u*.011,0,w*.010) for u,w in((-1,-1),(1,-1),(1,1),(-1,1))],.0023,'or',4,True)
# ---- ceintures croisees
def belt(zf,name):
    lo,hi=[],[];d=np.arange(0,360,12)
    for q in d:
        z=zf(q);lo.append(body(q,z-.0085,.0065));hi.append(body(q,z+.0085,.0065))
    v,f=grid([lo,hi]);add(name,v,f,'cuir')
zb=lambda sg:lambda q:1.100+sg*.036*math.sin(math.radians(q))+.030*(1-math.cos(math.radians(q)))/2
belt(zb(1),'Ceinture');belt(zb(-1),'Ceinture')
c=front(0,1.100,.014);tube('Boucle losange',[c+A(u*.026,0,w*.026) for u,w in((0,-1),(1,0),(0,1),(-1,0))],.0052,'or',5,True)
plate('Fond boucle',[(0,-.012),(.012,0),(0,.012),(-.012,0)],c,(1,0,0),(0,0,1),.002,'or')
# ---- culotte : bande suivie de l'avant vers l'arriere
prof=[]
for z in np.linspace(1.018,.985,5):prof.append(front(0,z,0))
for t in(.80,.6,.4,.2):
    y=prof[4][1]+(.095-prof[4][1])*(1-t);h=S.ray((0,y,1.04),(0,0,-1));prof.append(h if h is not None else A(0,y,.968))
for z in np.linspace(.985,1.055,6):prof.append(S.ray((0,.5,z),(0,-1,0)))
wd=[.094,.080,.060,.040,.025,.017,.017,.021,.029,.042,.062,.080,.096,.108,.114];rows=[]
for i,(p,w) in enumerate(zip(prof,wd)):
    row=[]
    for j in range(11):
        s_=(j-5)/5;x=w*s_
        up=(.060,.040,.022,.009,0)[i] if i<5 else (.036*max(0,(i-8)/6) if i>8 else 0)
        q=p+A(x,0,up*abs(s_)**1.15)
        if i<5:h=S.ray((x,-.5,q[2]),(0,1,0))
        elif i>8:h=S.ray((x,.5,q[2]),(0,-1,0))
        else:h=q
        h=q if h is None else h;hh,n=S.near(h);row.append(hh+n*(.0085 if 2<i<10 else .0060))
    rows.append(row)
v,f=grid(rows,False);add('Culotte',v,f,'noir')
tube('Galon V',[q+A(0,-.002,-.002) for q in rows[0]],.0042,'or',4)
for s in(1,-1): # cotes
    a=rows[0][-1 if s>0 else 0];b=rows[-1][-1 if s>0 else 0]
    pa=math.degrees(math.atan2(abs(a[0]),-a[1]));pb=math.degrees(math.atan2(abs(b[0]),-b[1]))
    L_=[body(s*q,a[2]+(b[2]-a[2])*t,.0045) for t,q in zip(np.linspace(0,1,6),np.linspace(pa,pb,6))]
    v,f=grid([L_,[p+A(0,0,-.012) for p in L_]],False);add('Attache culotte',v,f,'noir')
# ---- tassettes
def tass(q0,q1,zt,h,flare,name='Tassette'):
    qs=np.linspace(q0,q1,6);rows=[]
    for t in np.linspace(0,1,4):
        row=[]
        for i,q in enumerate(qs):
            u=i/5;low=h*(1+.28*(u-.4))
            p=body(q,zt+.004*math.sin(q),.011);n=unit(p*A(1,1,0));row.append(p+n*(flare*t**1.2)+A(0,0,-low*t))
        rows.append(row)
    R_=np.array(rows);v,f=grid(rows,False);add(name,v,f if q0<q1 else [k[::-1] for k in f],'plaque',False)
    E_=[R_[0,j] for j in range(6)]+[R_[i,5] for i in range(1,4)]+[R_[3,j] for j in range(4,-1,-1)]+[R_[i,0] for i in range(2,0,-1)]
    tube('Galon tassette',E_,.0026,'or',4,True)
    ball('Rivet',R_[0,1]*.5+R_[1,1]*.5+unit(R_[1,1]*A(1,1,0))*.003,.0050,'or',6)
for s in(1,-1):
    tass(s*52,s*118,1.100,.092,.040);tass(s*46,s*92,1.112,.052,.030)
# ---- sacoche et crochets
p=body(62,1.085,.052);ex=unit(A(.80,.60,0));ey=unit(A(.60,-.80,0));ax3=np.array([ex,ey,A(0,0,1)])
box('Sacoche',p+A(0,0,-.036),(.036,.014,.036),'cuir',ax3);box('Rabat',p+A(0,0,-.012)+ey*.003,(.038,.015,.015),'cuir_c',ax3)
ball('Bouton',p+ey*.020+A(0,0,-.027),.0062,'or',8)
for i,(dx,h) in enumerate(((-.020,.062),(-.004,.046),(.011,.056))):
    a=p+ex*dx+A(0,0,0);tube('Crochet',[a,a+A(.002*i,0,h)],.0021,'or',5);ball('Tete crochet',a+A(.002*i,0,h),.0048,'or',6)
# ---- bracelets
for s in(1,-1):
    for zz_,w in((None,0),):
        i0=[11,12,13];cs=[ax_[i]*A(s,1,1) for i in(11,12,13,14)];t=unit(cs[-1]-cs[0]);c0=cs[1]*.6+cs[2]*.4
        tube('Bracelet',[c0+t*k for k in(-.030,-.029,.029,.030)],(.030,.0315,.0285,.027),'noir',12,flat=.94)
        for k,r in((-.030,.0335),(.030,.0305)):tube('Jonc',[c0+t*(k-.0035),c0+t*(k+.0035)],r,'or',12,flat=.94)
# ---- cuissardes : anneaux de la jambe, decales
for s in(1,-1):
    zs=[.868,.862,.84,.80,.76,.72,.69,.67,.655,.64,.62,.59,.55,.51,.47,.43,.39,.35,.31,.28,.262,.248,.236]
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
