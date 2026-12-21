from rendu import *
R=(760,1400);T=(0.02,0,.92)
ims=[shoot(f'f{a}',a,T,1.93,R,smp=40,ligne=.0032) for a in(0,35,90,180)]
cv2.imwrite('Mira-V13-vues.png',np.hstack([i[:,80:680] for i in ims]))
g=[shoot(f'p{a}',a,(0.02,0,1.56),.62,(1000,1000),smp=40,ligne=.0022) for a in(0,35)]
cv2.imwrite('Mira-V13-portrait.png',np.hstack(g))
f=ims[0];k=1400/1.93*.00197
d=cv2.imread('/home/claude/mira_src/art/Mira-armure.png')[:,1050:1370];d=cv2.resize(d,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC)
p=np.full((1400,d.shape[1],3),(222,240,253),np.uint8);t=int(700-(910*.00197-.92)*1400/1.93);p[t:t+d.shape[0]]=d[:1400-t]
b=cv2.imread('/home/claude/mira_src/art/Mira-V12.png')[...,:3][:,40:600];b=cv2.resize(b,None,fx=1190/1215,fy=1190/1215);q=np.full((1400,b.shape[1],3),b[2,2].tolist(),np.uint8);y=1366-int(1237*1190/1215);q[y:y+b.shape[0]]=b[:1400-y]
cv2.imwrite('Mira-V13-comparaison.png',np.hstack([q,p,f[:,80:680]]))
