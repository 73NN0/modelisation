import cv2,numpy as np,sections as sc
d=sc._d;K=10
def zone(n,x0,y0,w,h,ax,mp):
    c=cv2.resize(d[y0:y0+h,x0:x0+w],None,fx=K,fy=K,interpolation=cv2.INTER_CUBIC);hs=cv2.cvtColor(c,cv2.COLOR_BGR2HSV);H,S,V=[hs[...,i].astype(int) for i in range(3)]
    b,g,r=[c[...,i].astype(int) for i in range(3)]
    m=((r>g+15)&(r>70))|((S<60)&(V>125)&(abs(r-g)<28));m=m.astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((23,23)));m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5)))
    cs=sorted(cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=cv2.contourArea)[-1:]
    for q in cs:
        a=cv2.contourArea(q)/K/K;p=cv2.approxPolyDP(q,3.5,True)[:,0]/K+[x0,y0]
        print(n,'aire',round(a),[(round(float(x-ax),1),round(float(mp(y)),1)) for x,y in p]);cv2.drawContours(c,[q],-1,(255,0,255),2)
    or_=((r>g+15)&(r>70)).astype(np.uint8);or_=cv2.morphologyEx(or_,cv2.MORPH_CLOSE,np.ones((41,41)));ys,xs=np.where((or_>0)&(m>0));print('   iris x',xs.min()/K+x0-ax,xs.max()/K+x0-ax,'Y',mp(ys.min()/K+y0),mp(ys.max()/K+y0))
    for i in range(0,w,10):cv2.line(c,(i*K,0),(i*K,h*K),(200,120,120),1);cv2.putText(c,str(round(x0+i-ax,1)),(i*K,12),0,.42,(0,0,200),1)
    for i in range(0,h,10):cv2.line(c,(0,i*K),(w*K,i*K),(200,120,120),1);cv2.putText(c,str(round(float(mp(y0+i)),1)),(0,i*K+12),0,.42,(0,0,200),1)
    return c
i=lambda y:y
A=np.hstack([zone('face G',257,612,85,55,244.5,i),zone('3q proche',620,605,85,55,656.8,sc.q2f)])
B=np.hstack([zone('3q loin',548,605,45,55,656.8,sc.q2f),zone('profil',960,605,95,55,0,sc.p2f)]);B=np.hstack([B,np.full((550,1700-B.shape[1],3),255,np.uint8)])
zone('face D',150,612,85,55,244.5,i);cv2.imwrite('loupe.png',np.vstack([A,B]))
