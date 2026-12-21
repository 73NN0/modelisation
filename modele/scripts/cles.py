# ---- cles de forme. Memes noms que l'etude d'Astra. G/D = cote de Mira tourne vers la camera
#  Tete : trois_quarts_G/D, profil_G/D (les deux yeux)   Aile_G/D : profil, trois_quarts, lointain   Sourcil_G/D : profil, trois_quarts, lointain
def prendre(noms):
    V=[];F=[];n=0;E={w:[] for w in VX}
    for k in noms:
        v,f=M.pop(k)[:2];V.append(v);F+=[tuple(q+n for q in t) for t in f];n+=len(v);e=VUES.pop(k)[1] if k in VUES else None
        for w in VX:E[w].append(e[w] if e else v)
    return np.concatenate(V),F,{w:np.concatenate(q) for w,q in E.items()}
SA=[(983.3,627.5),(984,622),(986,617),(988.5,614),(995,609.5),(1005,604),(1015,600),(1025,597.5),(1032,596.9),(1040,597.4)]
SB=[(983.3,627.6),(988,624),(993,619.5),(998,615),(1005,609.5),(1013,603.5),(1020,600),(1028,598.2),(1034,597.7),(1040,597.6)]
CLE={}
for s,c,x in((1,'G',''),(-1,'D','.2')):
    mi=np.array((s,1,1));v,f,_=prendre(['Sourcil'+x]);n=len(v)//2;A,B=[res([(X,float(p2f(Y))) for X,Y in q],n) for q in(SA,SB)]
    pr=np.array([P3(tirer(PEAU['pr'],90,X-PX,Y,1.)*mi) for a,b in zip(A,B) for X,Y in(a,b)])
    q=U3(v)*mi;lo=np.array([P3(tirer(PEAU['loin'],0,p[0],p[2]+it(p[0],[16,40,60,82],[7.,7.5,7.5,6.]),.3)*mi) for p in q])
    # entre 38 et 90 deg le sourcil glisse en ligne droite et couperait le front : la cle trois_quarts l'avance vers la camera, sans effet visible a 38
    v0=np.array(TETE[0]);k=pos if s>0 else V0[:,0]<0;et_={w:v0.copy() for w in('tq','pr')}
    for w in et_:q_=V0[k]*mi;et_[w][k]=P3(deforme(q_,w)*mi)
    dirc=np.array((s*math.sin(AZ38),-math.cos(AZ38),0));av=np.zeros(len(v))
    for ang in range(38,82,3):
        t,p=(90-ang)/52,(ang-38)/52;T=BVHTree.FromPolygons([Vec(z) for z in v0+(et_['tq']-v0)*t+(et_['pr']-v0)*p],TETE[1]);b_=v+(pr-v)*p
        for i_,z in enumerate(b_):
            h_=T.ray_cast(Vec(z+dirc*.05),Vec(-dirc))[0]
            if h_ is not None:av[i_]=max(av[i_],(.05-h_ and 0) if 0 else (((np.array(h_)-z)@dirc)+.0004)/max(t,.15))
    av=np.convolve(np.pad(np.repeat(av.reshape(-1,2).max(1),1),2,'edge'),[.15,.2,.3,.2,.15],'valid')*1.15;tq=v+dirc*np.repeat(np.clip(av,0,.012),2)[:,None];print('sourcil : avance max mm',av.max()*1e3)
    k='Sourcil_'+c;add(k,v,f,'trait',line=0);CLE[k]=dict(profil=pr,lointain=lo,trois_quarts=tq)
    i=1 if s>0 else 4;v,f,e=prendre(['Aile'+x]+['Aile cil'+('' if q==1 else f'.{q}') for q in range(i,i+3)])
    k='Aile_'+c;add(k,v,f,'trait',line=0);CLE[k]=dict(profil=e['pr'],trois_quarts=e['tq'],lointain=e['loin'])
for c,s in(('G',1),('D',-1)):
    for nom,pres,loin in(('trois_quarts_','tq','loin'),('profil_','pr','loin90')):
        for k,(co,e) in VUES.items():
            v=e['face'];g_=(v[:,0]*s>0) if co==0 else np.full(len(v),co==s);CLE.setdefault(k,{})[nom+c]=np.where(g_[:,None],e[pres],e[loin])
