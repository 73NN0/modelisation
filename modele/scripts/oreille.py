# ---- oreille V19 : pavillon ouvert vers la joue. Contour de profil, ecartement de face.
OP=[(1088,652),(1096.7,639),(1100.3,630),(1106.7,623.3),(1116,620.5),(1126.7,624),(1133.4,634),(1136.7,648),(1134,660),(1126.7,672.5),(1116.7,685),(1108,691.7),(1100.5,692.5),(1092,684),(1087,668)]
FW=[1,.75,.3,0,0,0,0,0,0,0,0,.1,.55,1,1]     # 1 = fondu dans la joue
LO_=[0,0,0,0,0,0,0,0,0,.35,.8,1,1,.6,0]       # lobe : plis attenues
XE=[0,99.5,101.5,103.5,105.5,108.3,111,112.6,110.,103.,92.5,84.5,80,0,0]
n0=len(OP);cy=lambda a:np.vstack([a[-2:],a,a[:3]]);t_=np.arange(-2,n0+3);tt=np.arange(0,n0,1/4)
pp=lambda a:PC(t_,cy(np.array(a,float).reshape(n0,-1)))(tt)
oc=pp(OP);oc=np.c_[oc[:,0]-PX,p2f(oc[:,1])];w1=np.clip(pp(FW)[:,0],0,1);lo=np.clip(pp(LO_)[:,0],0,1);cc=np.array((1112.-PX,float(p2f(656))))
for i in(0,13,14):XE[i]=lat(OP[i][0]-PX,float(p2f(OP[i][1])))
xr=pp(XE)[:,0]
def plan(p): # plan moyen du pavillon : de la joue vers le bord libre
    a=np.clip((p[0]+1086-1096)/38,0,1);return (1-a)*(lat(*p)+1.)+a*it(p[1],[628,641,655,667,679,691,699],[105.5,110.5,112,109.,102.,91.,81.])
# (e, x) cote bord libre | (e, x) cote joue. L=peau du crane, X=bord, P=plan
RG=[(.66,lambda L,X,P,l:L-3,1.07,lambda L:L-.35),(.88,lambda L,X,P,l:.45*L+.55*X-1.5,1.045,lambda L:L-.25),(.975,lambda L,X,P,l:X-3.,1.02,lambda L:L-.16),(1.,lambda L,X,P,l:X-1.3,1.,lambda L:L-.10),
 (.985,lambda L,X,P,l:X+.1,.96,lambda L:L-.03),(.935,lambda L,X,P,l:X+.7,.90,lambda L:L+.03),(.875,lambda L,X,P,l:X-.2,.80,lambda L:L+.13),(.825,lambda L,X,P,l:X*l+(1-l)*(X-3.4)-.3,.72,lambda L:L+.4),
 (.74,lambda L,X,P,l:P-3.0+2.4*l,.64,lambda L:L+.9),(.60,lambda L,X,P,l:P+.2,.56,lambda L:L+1.6),(.49,lambda L,X,P,l:P-.4,.47,lambda L:L+1.7),(.41,lambda L,X,P,l:P-3.2+1.5*l,.40,lambda L:L+1.),(.33,lambda L,X,P,l:P-6.6+3.*l,.35,lambda L:L-2.),(.16,lambda L,X,P,l:P-7.6,.18,lambda L:L-4.)]
for s in(1,-1):
    rows=[]
    for ea,fa,eb,fb in RG:
        row=[]
        for p,w,l,X in zip(oc,w1,lo,xr):
            e=ea*(1-w)+eb*w;q=cc+(p-cc)*e;L=lat(*q);x=fa(L,X,plan(q),l)*(1-w)+fb(L)*w;row.append(W3(s*x,q[0],q[1]))
        rows.append(row)
    v,f=grid(rows,True,False,True);add('Oreille',v,f,'oreille',line=.9)
    A_,B_=np.array(rows[0]),np.array(rows[1]);k_=[i for i in range(len(oc)) if w1[i]<.5];dv=np.array((-s*.5,.5,0))*S_;h_=np.sin(np.linspace(0,np.pi,len(k_)))**.6
    v2_,f2_=grid([[A_[i]+dv+(B_[i]-A_[i])*(.30+u*(.10+.42*h)) for u in(0,.5,1)] for i,h in zip(k_,h_)],False);add('Pli oreille',v2_,f2_,'peau_o',line=0)  # creux de l'arriere
    OB=BVHTree.FromPolygons([Vec(p) for p in v],f)
    def po(P,o):
        r=[]
        for X,Y in P:
            q=W3(s*300,X-PX,float(p2f(Y)));h=OB.ray_cast(Vec(q),Vec((-s,0,0)))[0];h=h or OB.ray_cast(Vec(q)+Vec((0,.00031,.00017)),Vec((-s,0,0)))[0] or OB.find_nearest(Vec(W3(s*98,X-PX,float(p2f(Y)))))[0];r.append(np.array(h)+np.array((s*o*S_,-.25*o*S_,0)))
        return r
    def pmax(P,o): # trait pose sur le bord le plus saillant alentour : ne tombe pas dans la conque
        q=[np.array(po([(X+a,Y+b) for X,Y in P],o)) for a,b in((0,0),(1.6,0),(-1.6,0),(0,1.4),(0,-1.4))];m=q[0].copy();m[:,0]=s*np.max([np.abs(z[:,0]) for z in q],0);m[1:-1,0]=(m[:-2,0]+2*m[1:-1,0]+m[2:,0])/4;return list(m)
    def ob(mat,A,B,o,n=12,k=3):
        A,B=res(A,n),res(B,n);G_=[(pmax if mat=='trait' else po)(A+(B-A)*j/k,o) for j in range(k+1)];v,f=grid([[G_[j][i] for j in range(k+1)] for i in range(n)],False);add('Pli oreille',v,f,mat,line=0)
    ob('peau_o',[(1105,649),(1106,655),(1107.4,662),(1106,668),(1105,673)],[(1110,646.5),(1116,651),(1119,658.5),(1115.5,666.5),(1106,673)],1.4,16,6)   # conque
    ob('peau_o',[(1108.5,636),(1111,641),(1115.5,643)],[(1115,628.6),(1120.5,633),(1120,641)],1.2,10,4)                    # fossette haute
    ob('trait',[(1102.4,647.2),(1108,645.2),(1114,648),(1118.6,656),(1118.8,660)],[(1103.2,651),(1108,648.6),(1113,650.3),(1117.6,657),(1118.6,660.2)],1.,12,1)
    ob('trait',[(1102.6,646.5),(1104.8,639),(1110,631),(1116,627.4),(1122,629.4),(1127.5,637),(1130.4,649)],[(1103.4,646.6),(1108.6,638.5),(1111.8,632.2),(1116,629.3),(1121,631),(1126.8,638),(1130.2,649.2)],1.,18,1)
    ob('trait',[(1098.4,678),(1099,672),(1103,667),(1106.6,662)],[(1099,678.2),(1103.6,673),(1105.4,668),(1107.2,662.2)],1.,8,1)
    ob('peau_o',[(1128.6,655),(1126,663),(1120.5,669.6),(1115,673.2)],[(1129,655.2),(1126.8,663.6),(1121,670.4),(1115.2,673.6)],.9,10,1)
