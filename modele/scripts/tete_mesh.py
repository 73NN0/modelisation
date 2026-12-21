# ============ TETE : tracee au pixel sur la planche (X,Y = pixels du dessin)
CX=1211.5
wx=lambda X:(X-CX)*K
wz=lambda Y:(910-Y)*K
it=np.interp
# contour de face : demi-largeur en pixels par niveau
yW=[33,36,42,50,60,70,80,90,100,108,115,122,126,131,136,141,144,146,147.6]
hW=[2,13,23,31,35.5,38,39,38.8,37.6,35.2,32.0,28.6,26.6,23.6,19.4,13.4,8.4,4.2,1.2]
# profil : avancee du visage (m) hors nez
yP=[33,40,50,60,70,80,90,98,104,110,118,124.5,128,131.2,133,135.6,138.5,142,145,147.6]
dP=[.004,.040,.065,.0785,.0850,.0875,.0868,.0838,.0806,.0808,.0812,.0808,.0805,.0803,.0801,.0800,.0802,.0808,.0796,.0730]
# arriere du crane, et recul du bord de la machoire
yB=[33,40,50,60,75,90,105,118,126,131,136,141,145,147.6];dB=[.004,.046,.070,.083,.092,.092,.084,.066,.046,.020,-.012,-.042,-.064,-.072]
yS=[33,110,122,131,136,141,145,147.6];sS=[.008,.008,.000,-.016,-.034,-.053,-.067,-.071]
Ys=[33.4,35.5,39,44,50,57,65,73,81,88,94,98,101.5,105,108.5,112,115,117.5,119.5,121.3,123,124.6,127,129.6,131.2,132.5,133.6,135.6,138.2,141,143.5,145.8,147.6]
fu=np.linspace(-1,1,25);fu=np.sign(fu)*np.abs(fu)**1.12
CYH=-.004
rows=[]
for Y in Ys:
    w=it(Y,yW,hW)*K;D=it(Y,yP,dP);B=it(Y,yB,dB);sd=it(Y,yS,sS);row=[]
    for u in fu:
        x=w*math.sin(u*math.pi/2);r=abs(x)/w;c=(1-r**it(Y,[60,85,110,126,140],[2.2,2.6,2.8,2.25,2.0]))**(1/it(Y,[60,85,110,126,140],[2.0,2.2,2.4,2.1,2.0])) if r<1 else 0;y=sd-(D+sd)*c
        # nez petit et retrousse, orbite legerement creusee, pommette
        nz=it(Y,[103,108,113,117,119.8,122,124.3],[0,.0022,.0062,.0118,.0162,.0134,0]);nw=it(Y,[103,113,120,124],[.0050,.0046,.0068,.0075])
        y-=math.exp(-(x/.0165)**2)*it(Y,[127.5,129.6,131.2,132.7,134,135.6,138.4,141,144],[0,.0018,.0040,.0010,.0034,.0042,-.0010,.0022,.0004])
        y-=nz*math.exp(-(abs(x)/nw)**1.9)
        y+=.0048*math.exp(-((abs(x)-.037)/.019)**2-((Y-104)/6)**2)
        y-=.0036*math.exp(-((abs(x)-.040)/.017)**2-((Y-118)/6.5)**2)
        row.append((x,CYH+y,wz(Y)))
    for t in np.linspace(0,1,12)[1:-1]:
        a=math.pi*t;row.append((w*math.cos(a),CYH+sd+(B-sd)*math.sin(a),wz(Y)))
    rows.append(row)
v,f=grid(rows,True,True,True);add('Visage',v,f,'visage')
FB=BVHTree.FromPolygons([Vec(p) for p in v],f)
def fp(x,z,o):
    h=FB.ray_cast(Vec((x,-1,z)),Vec((0,1,0)))[0];return np.array((x,(h.y if h else -.03)-o,z))
def trait(name,mat,pts,w,o,s=0,m=4):
    """trait effile, points (dX,Y) en pixels ; s=0 : X absolu relatif a l'axe, sinon miroir"""
    P=cr([(*p,q) for p,q in zip(pts,w)],m);L=len(P);a_,b_=[],[]
    for i in range(L):
        t=P[min(i+1,L-1),:2]-P[max(i-1,0),:2];t=t/np.linalg.norm(t);q=np.array([-t[1],t[0]])*max(P[i,2],.04)
        for l,sg in((a_,1),(b_,-1)):l.append(fp((s or 1)*(P[i,0]+sg*q[0])*K,wz(P[i,1]+sg*q[1]),o))
    v,f=grid([a_,b_],False);add(name,v,f,mat,line=0)
def rib(name,mat,X,hi,lo,o,s,k=2):
    rows=[[fp(s*x*K,wz(a+(b-a)*i/k),o) for i in range(k+1)] for x,a,b in zip(X,lo,hi)];v,f=grid(rows,False);add(name,v,f,mat,line=0)
for s in(1,-1):
    X=np.linspace(9.6,30.8,17)
    hi=cr([(9.6,109.8),(12,106.4),(16,103.6),(20.5,102.1),(25,101.3),(30.8,100.6)],6);hi=np.interp(X,hi[:,0],hi[:,1])
    lo=cr([(9.6,110.2),(13,110.9),(18,110.9),(23,109.6),(27.5,105.6),(30.8,101.0)],6);lo=np.interp(X,lo[:,0],lo[:,1])
    rib('Oeil blanc','blanc',X,hi,lo,.0010,s);rib('Oeil ombre','blanc_o',X,hi,np.minimum(lo,hi+1.9),.0016,s,1)
    def iris(r,rh,cy,mat,o,x0=18.2):
        xs=np.linspace(x0-r,x0+r,13);d=rh*np.sqrt(np.clip(1-((xs-x0)/r)**2,0,1));h_=np.maximum(cy-d,np.interp(xs,X,hi));l_=np.minimum(cy+d,np.interp(xs,X,lo));rib('Iris',mat,xs,h_,np.maximum(l_,h_),o,s)
    iris(5.3,5.7,106.2,'iris_bord',.0021);iris(4.75,5.1,106.2,'iris_h',.0026);iris(4.4,3.7,107.8,'iris_b',.0031);iris(3.0,1.7,109.4,'iris_c',.0036);iris(.95,3.2,105.4,'pupille',.0041)
    p=[fp(s*18.2*K+(-2.0+1.05*math.cos(a))*K,wz(104.3+1.05*math.sin(a)),.0050) for a in np.linspace(0,2*np.pi,9)[:-1]];add('Eclat','blanc' and p,[tuple(range(8))],'blanc',line=0)
    trait('Paupiere','trait',[(8.6,111.2),(11.4,106.4),(16,102.9),(21,101.1),(26,100.2),(30.5,99.6),(35,97.6)],[.15,.55,.85,1.10,1.35,1.30,.06],.0050,s)
    trait('Cil','trait',[(28.5,100.2),(31.5,98.0),(33.0,95.6)],[.9,.55,.05],.0052,s,3);trait('Cil','trait',[(30,100.6),(33.6,99.9),(36,98.9)],[.8,.45,.05],.0052,s,3)
    trait('Bas oeil','trait',[(14,111.1),(19,111.4),(24,110.0),(28.2,105.9),(31.2,101.2)],[.05,.24,.34,.55,.8],.0045,s)
    trait('Pli','peau_o',[(11.5,103.2),(16.5,99.8),(22,97.9),(27.5,97.3)],[.05,.26,.28,.05],.0022,s)
    trait('Sourcil','trait',[(6.4,98.9),(8.2,98.0),(13,95.3),(18.5,92.4),(24,90.6),(30,90.1)],[.45,1.25,1.15,.85,.50,.04],.0030,s)
trait('Nez eclat','blanc_p',[(-.6,115.8),(-.5,118.4),(-.4,120.6)],[.1,.75,.1],.0012)
for x_ in(-1.9,1.5):trait('Narine','trait_b',[(x_-.7,123.7),(x_,123.3),(x_+.7,123.7)],[.08,.36,.08],.0012,0,2)
ml=[(-8.0,131.4),(-5.4,132.8),(-2.6,132.3),(0,133.0),(2.6,132.2),(5.6,132.6),(9.2,130.4)];Ml=cr(ml,4);q=(Ml[:,0]+8)/17.2;ep=np.sin(np.pi*np.clip(q,0,1))
rib('Levre haut','levre',Ml[:,0],Ml[:,1]-1.7*ep**.8+.5*np.exp(-(Ml[:,0]/1.2)**2),Ml[:,1],.0011,1,1);rib('Levre bas','levre',Ml[:,0],Ml[:,1],Ml[:,1]+2.9*ep**1.4,.0011,1,2)
trait('Bouche','trait',ml,[.10,.42,.30,.22,.30,.42,.08],.0020);trait('Levre eclat','blanc_p',[(.4,134.6),(2,134.8),(3.6,134.3)],[.04,.36,.04],.0018,0,3)
trait('Levre ombre','peau_o',[(-3,137.6),(0,138.1),(3,137.6)],[.05,.4,.05],.0012,0,3)
# cou : du col jusque dans le crane, legerement incline vers l'arriere
rows=[[(r*math.sin(a),yc-ry*math.cos(a),z) for a in np.linspace(0,2*np.pi,17)[:-1]] for z,r,ry,yc in((1.455,.0325,.0325,.002),(1.480,.0300,.0310,.004),(1.505,.0288,.0305,.008),(1.530,.0290,.0320,.013),(1.555,.0310,.0350,.018),(1.580,.0330,.0380,.020))];v,f=grid(rows);add('Cou',v,f,'peau')
# oreille gauche, visible sous la meche
for s in(1,-1):
    e=[(31.5,99),(35,97.5),(37.5,101),(37,108),(34.5,114),(32,117),(30.5,112),(30.2,104)];e=[(p[0]*1.05+6.0,p[1]) for p in e];c_=[(p[0]*K*s,.016+.006*(p[0]-37)/7,wz(p[1])) for p in e];m_=np.mean(c_,0)
    v=[np.array(p) for p in c_]+[np.array(p)*.55+m_*.45+A3 for p in c_ for A3 in [np.array((-s*.001,.004,0))]]+[np.array((s*34*K,.030,wz(p[1]))) for p in e]
    add('Oreille',v,[(i,(i+1)%8,(i+1)%8+8,i+8) for i in range(8)]+[tuple(range(8,16))]+[(i,i+16,(i+1)%8+16,(i+1)%8) for i in range(8)],'peau')
# ============ CHEVEUX : carre asymetrique, meches tracees au pixel
yf_=lambda Y:it(Y,[28,34,42,50,62,78,95,110,125,145,165],[.020,.052,.076,.090,.1025,.1090,.1100,.1075,.1020,.0930,.0850])
Wl=lambda Y:it(Y,[28,34,42,50,62,78,95,110,130,165],[14,25,37,46,55,62,68,72,75,74]);Wr=lambda Y:it(Y,[28,34,42,50,62,78,95,110,130,165],[10,18,27,35,43,49,53,55,54,54])
def dep(X,Y,k=1.):
    u=X-CX;W=Wl(Y) if u<0 else Wr(Y);return CYH+.004-yf_(Y)*k*math.sqrt(max(0,1-min(1,abs(u)/W)**2.3))
HC3=np.array([0,CYH+.012,wz(88)])
def meche(name,pts,k=1.,tip0=.62,m=3,th=.34,n=6,dy=0,mat='cheveux',tipmax=1.):
    """pts : (X,Y,demi-largeur px[,profondeur imposee]) du bulbe vers la pointe"""
    A_=[]
    for p in pts:
        X,Y,w=p[:3];y=(p[3] if len(p)>3 else dep(X,Y,k)+dy);A_.append((wx(X),y,wz(Y),w*K))
    C=cr(A_,m);L=len(C);rows=[];tp=[]
    for i in range(L):
        p=C[i,:3];t=unit(C[min(i+1,L-1),:3]-C[max(i-1,0),:3]);o=p-HC3;o[2]*=.6;o=unit(o-t*(o@t));sd=np.cross(o,t);w=max(C[i,3],.0003)
        rows.append([p+w*(sd*math.cos(2*math.pi*j/n)+o*th*math.sin(2*math.pi*j/n)) for j in range(n)]);tp+=[tipmax*np.clip((i/(L-1)-tip0)/(1-tip0),0,1)**.5]*n
    v,f=grid(rows,True,True,True);add(name,v,f,mat,True,tp);return C
def filet(C,side,a,b,w=.45,mat='meche_c'):
    """lisere clair sur l'arete d'une meche"""
    L=len(C);A_,B_=[],[]
    for i in range(int(a*L),int(b*L)):
        p=C[i,:3];t=unit(C[min(i+1,L-1),:3]-C[max(i-1,0),:3]);o=p-HC3;o[2]*=.6;o=unit(o-t*(o@t));sd=np.cross(o,t);u=(i-a*L)/max(1,(b-a)*L);q=w*K*math.sin(math.pi*min(1,u+.08))
        c=p+sd*side*C[i,3]*.62+o*(C[i,3]*.34*.80+.0011);A_.append(c-sd*q);B_.append(c+sd*q)
    if len(A_)>2:v,f=grid([A_,B_],False);add('Lisere',v,f,mat,line=0)
# calotte fermee : suit le crane, bord rentre sous les meches
nc_=30;rows=[];tp=[]
cY=[27.8,29.5,33,39,47,57,69,82,96,110,122,131]
cL=[2,14,26,36,43,48,50.5,51,50,47,42,33];cR=[2,11,20,29,35.5,39.5,41.5,42,41.5,40,36,29];cB=[.004,.034,.058,.078,.093,.104,.109,.109,.104,.094,.078,.060]
for i,Y in enumerate(cY):
    row=[]
    for j in range(nc_):
        a=2*math.pi*j/nc_;sx,cc=math.sin(a),math.cos(a);b=math.degrees(math.acos(cc));lim=it(b,[0,25,45,62,78,100,140,180],[60,63,74,92,103,106,113,132])
        Yy=min(Y,lim);w=(max(it(Yy,cY,cR),it(Yy,yW,hW)*1.09) if sx>0 else it(Yy,cY,cL))*K;fr_=yf_(Yy)*.93
        x=w*np.sign(sx)*abs(sx)**.9;y=(CYH+.004-fr_*abs(cc)**.9) if cc>0 else (CYH+.004+it(Yy,cY,cB)*abs(cc)**.9)
        if Y>lim: # rentre contre le crane
            q=min(1,(Y-lim)/12);wk=it(Yy,yW,hW)*K*1.05;x=x*(1-q)+q*wk*np.sign(sx)*abs(sx)**.9;y=y*(1-q)+q*((CYH-it(Yy,yP,dP)*1.07*abs(cc)**.8) if cc>0 else CYH+it(Yy,yB,dB)*1.05*abs(cc)**.9)
        row.append((x,y,wz(Yy)));tp.append(0)
    rows.append(row)
v,f=grid(rows,True,True,False);add('Calotte',v,f,'calotte',True,tp)
# --- devant, cote droit de Mira (gauche de l'image)
E1=meche('Meche avant',[(1212,31,3),(1186,42,8),(1166,60,10),(1153,80,10),(1146,100,8.5),(1141,118,6),(1138.5,131,3.8),(1145,143.5,.1)],1.02,.58)
D2=meche('Meche avant',[(1214,34,3),(1190,46,8),(1172,64,11),(1162,84,11.5),(1157,104,9.5),(1156,122,6.5),(1160,137,4),(1170.5,149,.1)],1.03,.60)
D1=meche('Meche avant',[(1216,38,3),(1194,50,8),(1178,68,10.5),(1167,88,10.5),(1159,107,8),(1153,126,5),(1152,143,3.4),(1161,161,.1)],1.08,.56)
C1=meche('Meche avant',[(1218,42,3),(1202,53,8),(1188,70,11),(1177,88,10.5),(1170,103,7.5),(1165,115,4.5),(1164,128,.1)],1.10,.72)
B1=meche('Meche avant',[(1220,45,2.5),(1210,55,8),(1201,70,11),(1193,84,9.5),(1185,95,6.5),(1176,103,3.4),(1165,112.5,.1)],1.14,.80,tipmax=.75)
A1=meche('Meche avant',[(1221,47,2.5),(1218.5,57,6.5),(1215.5,71,8.5),(1212,85,7.2),(1207.5,97,4.3),(1202.5,107,1.5),(1196,116,.1)],1.16,.95,tipmax=.3)
for C,sd,a,b in((A1,1,.05,.55),(B1,-1,.25,.85),(C1,-1,.2,.8),(D1,-1,.25,.8),(D2,-1,.3,.75)):filet(C,sd,a,b)
# contre la joue droite : meche sombre fine puis pointes claires en retrait
meche('Meche joue',[(1181,80,3,fp(wx(1181),wz(80),.008)[1]),(1177,97,4,fp(wx(1178),wz(97),.007)[1]),(1178,110,3.3,fp(wx(1180),wz(110),.006)[1]),(1183,119.5,1.9,fp(wx(1184),wz(119),.005)[1]),(1189,125,.1,fp(wx(1189),wz(124),.004)[1])],tip0=.98,m=2)
for (X,Y),x0,w,dy in(((1175,140.5),1166,6,-.020),((1184.5,140),1172,6,-.012),((1190.5,137.5),1178,5.5,-.004)):meche('Meche joue',[(x0,88,w*.7,dy),(x0-1,106,w,dy),(x0+1,121,w*.95,dy),((x0+X)/2,132,w*.6,dy),(X,Y,.1,dy)],tip0=.30,m=2)
# --- cote gauche de Mira : peigne en arriere sous la barrette, oreille
fs_=lambda X,Y,o:float(fp(np.clip(wx(X),-.95*it(Y,yW,hW)*K,.95*it(Y,yW,hW)*K),wz(Y),o)[1])
H1=meche('Meche avant',[(1222,46,2.5),(1232,51,6.5),(1241,64,9),(1247,81,8.2),(1248.5,97,6,fs_(1247,97,.006)),(1246,110,3.8,fs_(1243,110,.0065)),(1240,119,1.8,fs_(1240,119,.006)),(1232.5,124,.1,fs_(1233,124,.004))],1.07,.97)
I1=meche('Meche avant',[(1226,41,2.5),(1241,49,7),(1252,67,8.5),(1257.5,88,8),(1258,106,6.5),(1253,121,4.2),(1240,134,.1)],1.0,.55)
J1=meche('Meche avant',[(1230,38,2.5),(1247,50,6),(1259,72,7),(1264,94,6.2),(1264.5,111,5.2),(1259,126,3.2),(1249,137.5,.1)],.80,.55)
for C,sd,a,b in((H1,1,.05,.5),(I1,1,.15,.75),(J1,1,.35,.8)):filet(C,sd,a,b)
for (X,Y),x0 in(((1236,137),1248),((1244,139),1254)):meche('Meche joue',[(x0,92,4,.004),(x0+1,108,5.5,.004),(x0,121,5,.004),((x0+X)/2,131,3,.002),(X,Y,.1,0)],tip0=.30,m=2)
# --- arriere : meches qui convergent vers la nuque en V, cotes longs a pointes claires
def arr(name,ph,pts,bas=200,**k):
    """pts : (dphi, Y, echelle, demi-largeur px)"""
    A_=[]
    for d,Y,e,w in pts:
        a=math.radians(ph+d);Y0=Y;Y=min(Y,bas);Wd=(it(Y,cY,cR) if math.sin(a)>0 else it(Y,cY,cL))*K if Y<131 else it(Y,[131,145],[33,30])*K;Bk=it(Y,cY+[145],cB+[.052]);A_.append((CX+Wd*e*math.sin(a)/K,Y0,w,CYH+.004-Bk*e*math.cos(a)))
    return meche(name,A_,n=5,**k)
rt=(-1)
for i,ph in enumerate((180,160,201,141,220)): # masse centrale : converge en V sur la nuque
    c=180-ph;ln=(134.5,133,136.5,131,133)[i]
    arr('Meche arriere',ph,[(c*.1,36,.95,5),(0,50,1.05,9.5),(0,70,1.08,12),(c*.12,90,1.08,11.5),(c*.38,108,1.07,9),(c*.62,121,1.08,5.6),(c*.74,ln,1.02,.1)],tip0=.86,m=2,tipmax=.55)
for i,(ph,ln) in enumerate(((112,143),(94,141),(249,145),(267,142.5),(127,138),(233,139.5))): # cotes evases
    sg=1 if ph<180 else -1
    arr('Meche arriere',ph,[(0,37,.95,4),(0,50,1.07,8),(0,70,1.13,10.5),(0,92,1.20,10),(-sg*2,110,1.27,8),(-sg*5,125,1.27,5),(-sg*13 if i%2 else sg*3,ln,1.18,.1)],bas=106,tip0=.58,m=2)
# racines remontees vers l'attache de la queue
for p in([(1206,31,3),(1219,29.5,5),(1230,34,5),(1237,42,3)],[(1196,34,3),(1213,31,5.5),(1229,37,5),(1237,45,3)]):meche('Racine',[(*q,CYH-.020-.012*i_) for q,i_ in zip(p,(0,1,1,0))],tip0=.99,tipmax=0,m=2)
# barrette
cb=np.array([wx(1243),dep(1243,68,1.07)-.0095,wz(66)]);nx=unit(np.array([.90,.42,-.16]));nz=unit(np.array([-.17,.06,1.]));nz=unit(nz-nx*(nz@nx));nn=unit(np.cross(nx,nz))
def cle(r,n=10):
    o=[(r*math.sin(t),r*math.cos(t)) for t in np.linspace(-2.45,2.45,n)];return o+[(r*1.02,-r*2.35),(-r*1.02,-r*2.35)]
plate('Barrette',cle(5.6*K),cb,nx,nz,.0022,'or');flat('Trou',cle(2.5*K),cb+nn*.0028-nz*.3*K,nx,nz,'trait')
'''fin tete'''
