from rendu import *
R=(760,1400);T=(0.02,0,.92)
ims=[shoot(f'f{a}',a,T,1.93,R,smp=40,ligne=.0032) for a in(0,35,90,180)]
cv2.imwrite('Mira-V16-vues.png',np.hstack([i[:,80:680] for i in ims]))
g=[shoot(f'p{a}',a,(0.02,0,1.56),.62,(900,900),smp=30,ligne=.0022) for a in(0,35,-35,-90)]
cv2.imwrite('Mira-V16-portrait.png',np.hstack(g))
f=ims[0];k=1400/1.93*.00197
d=cv2.imread('/home/claude/mira_src/art/Mira-armure.png')[:,1050:1370];d=cv2.resize(d,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC)
p=np.full((1400,d.shape[1],3),(222,240,253),np.uint8);t=int(700-(910*.00197-.92)*1400/1.93);p[t:t+d.shape[0]]=d[:1400-t]
q=cv2.imread('/home/claude/work/v14/f0.png')[:,80:680]
cv2.imwrite('Mira-V16-comparaison.png',np.hstack([q,p,f[:,80:680]]))
