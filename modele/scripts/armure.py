A=lambda *a:np.array(a,float)
px=lambda X,Y:((X-1210)*K,(910-Y)*K)
# ---- foulard : col a plis
rows=[]
for z,r,q in((1.500,.054,0),(1.508,.064,.3),(1.500,.074,.5),(1.482,.073,.6),(1.474,.068,.9),(1.470,.080,1.1),(1.452,.084,1.3),(1.440,.076,1.5),(1.436,.083,1.9),(1.420,.082,2.1),(1.408,.066,2.3)):
    row=[]
    for j in range(24):
        a=2*math.pi*j/24;fr_=max(0,math.cos(a));row.append(((r+.003*math.sin(3*a+q*3))*math.sin(a),.012-(r*.98+.002*math.sin(2*a+q*4))*math.cos(a),z-.017*fr_**3*(1510-z*1000+20)/110+.0055*math.sin(2*a+q*2.4)))
    rows.append(row)
rows=[[(x*1.0,y,z-.011*min(1,max(0,(z-1.40)/.05))) for x,y,z in r] for r in rows]
v,f=grid(rows);add('Foulard',v,f,'rouge')
# pan qui tombe dans le dos, a sa gauche
pts=cr([(.045,.082,1.455,.024),(.062,.112,1.40,.030),(.082,.128,1.30,.036),(.108,.135,1.18,.043),(.150,.140,1.03,.050),(.183,.135,.90,.050),(.205,.125,.77,.044),(.222,.115,.64,.034),(.232,.105,.55,.022)],4)
rows=[];L=len(pts)
for i,(x,y,z,w) in enumerate(pts):
    t=i/(L-1);row=[]
    for j in range(7):
        s_=j/3-1;rag=0
        if t>.72 and j in(0,6):rag=[.010,-.012,.002,-.016,.012,-.006,-.014,.006][(i*5+j)%8]*(t-.35)*1.2
        row.append((x+(w+rag)*s_*.96,y+.015*math.sin(j*2.1+t*5)*(0.5+t*.7)+.012*s_,z-.03*abs(s_)*t+.012*s_))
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
    O=[pt(q,.0045)+A(0,0,-.006 if i in(6,8) else 0) for i,q in enumerate(dens(out_))];Mi=[pt(q,.0125) for q in dens(mid_)];c=pt((1181,241),.0145);n=len(O)
    v=O+Mi+[c];f=[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]+[(i+n,(i+1)%n+n,2*n) for i in range(n)]
    if s>0:f=[q[::-1] for q in f]
    add('Coque',v,f,'plaque',False);tube('Galon coque',[pt(q,.0065)+A(0,0,-.006 if i in(6,8) else 0) for i,q in enumerate(dens(out_))],.0030,'or',4,True)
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
# ---- ceintures : sangles epaisses de 26 mm
def ptab(T):
    p,z=zip(*sorted(T));p=np.array(p);z=np.array(z);return lambda q:float(np.interp((q+180)%360-180,p,z))
def lisse(f,w=14):return lambda q:np.mean([f(q+d) for d in(-w,-w/2,0,w/2,w)])
def sangle(zf,qs,ferme,name,o=.0025,ep=.0060,h=.013):
    rows=[]
    for q in qs:
        z=zf(q);k=.004*math.cos(math.radians(q)) ;hi=body(q,z+h,o);lo=body(q,z-h,o);m=unit((hi+lo)/2*A(1,1,0))
        rows.append([lo,lo+m*ep,hi+m*ep,hi])
    v,f=grid(rows+([rows[0]] if ferme else []),True,not ferme,not ferme)
    if ferme:n=len(rows)*4;f=[tuple(i%n for i in t) for t in f];v=v[:n]
    add(name,v,f,'cuir',False)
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
# ---- culotte : bords releves sur le dessin, tissu suivant les volumes
Ef=[(.071,1.064),(.0645,1.044),(.056,1.030),(.046,1.015),(.036,1.001),(.0260,.989),(.0185,.981)]
Cf=[1.020,1.013,1.006,.999,.992,.986,.980]
Eb=[(.0125,.966),(.0175,.977),(.027,.991),(.041,1.008),(.056,1.024),(.072,1.040),(.086,1.054),(.087,1.078)]
Cb=[.971,.978,.988,1.000,1.012,1.022,1.032,1.043]
nc=13;rows=[]
def ligne(E,C,face,o,ex=1.25):
    r=[]
    for j in range(nc):
        s_=(j-nc//2)/(nc//2);x=E[0]*s_;z=C+(E[1]-C)*abs(s_)**ex;p=(front if face>0 else dos)(x,z,o)
        r.append(p)
    return r
for i,(e_,c_) in enumerate(zip(Ef,Cf)):rows.append(ligne(e_,c_,1,.0060,1+.05*i))
ya_=rows[-1][nc//2][1];yb_=dos(0,Cb[0],0)[1]
for t in(.2,.4,.6,.8):
    r=[]
    for j in range(nc):
        s_=(j-nc//2)/(nc//2);y=ya_+(yb_-ya_)*t;h=S.ray((0,y,1.04),(0,0,-1));zc=(h[2] if h is not None else .974);zc=min(zc,.985)-.0065;r.append(A((.0185-.006*t)*s_,y,zc+.0055*abs(s_)**2))
    rows.append(r)
for e_,c_ in zip(Eb,Cb):
    r=ligne(e_,c_,-1,.0060,1.0 if c_>1.04 else 1.2);m=nc//2 # le tissu se tend en partie au-dessus du sillon
    for i,k in((m,.55),(m-1,.25),(m+1,.25)):r[i]=r[i]*(1-k)+k*A(r[i][0],max(r[m-2][1],r[m+2][1]),r[i][2])
    rows.append(r)
R_=np.array(rows)
for _ in range(2):R_[6:12]=(R_[5:11]+2*R_[6:12]+R_[7:13])/4
rows=[list(r) for r in R_];v,f=grid(rows,False);add('Culotte',v,f,'tissu')
for i in(0,nc-1):tube('Ourlet culotte',[r[i] for r in rows],.0016,'noir',4)
def bande(r,face):
    a,b_,c_=[],[],[]
    for j,p in enumerate(r):
        s_=abs((j-nc//2)/(nc//2));h=.0145-.0060*s_;n=A(0,-face,0);g_=front if face>0 else dos
        a.append(p+n*.0008);b_.append(g_(p[0],p[2]+h*.5,.0095));c_.append(g_(p[0],p[2]+h,.0050))
    v,f=grid([a,b_,c_],False);add('Bande or',v,f,'or',True)
bande(rows[0],1);bande(rows[-1],-1)
for s in(1,-1):
    j=nc-1 if s>0 else 0;a=rows[0][j];b=rows[-1][j];pa=math.degrees(math.atan2(abs(a[0]),-a[1]));pb=math.degrees(math.atan2(abs(b[0]),-b[1]));q=np.linspace(pa-2,pb+2,9)
    v,f=grid([[body(s*k,a[2]+(b[2]-a[2])*t+u,.0052) for t,k in zip(np.linspace(0,1,9),q)] for u in(.012,-.006)],False);add('Attache culotte',v,f,'noir')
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
    tube('Galon tassette',E,.0027,'or',4,True)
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
    ks=(-.0265,-.013,0,.013,.0265);v,f=grid([coupe(k,.0036) for k in ks],True,False,False);add('Bracelet',v,f,'noir')
    for k in(-.0265,.0265):tube('Jonc',coupe(k,.0040,12),.0025,'or',4,True,up=tuple(t))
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
