from rendu import *
import sys
d=cv2.imread('/home/claude/mira_src/art/Mira-armure.png')
def D(cx,cz,sc,X0,n):
    k=n/sc*.00197;h=sc/.00197/2;X=X0+cx/.00197;Y=910-cz/.00197;c=d[int(Y-h):int(Y+h),int(X-h):int(X+h)];return cv2.resize(c,(n,n),interpolation=cv2.INTER_CUBIC)
if __name__=="__main__":
    n=620;o=dict(smp=14,ligne=.0022)
    r1=[D(0,1.60,.36,1210,n),shoot('g1',0,(0,0,1.60),.36,(n,n),**o),shoot('g2',32,(0,0,1.60),.36,(n,n),**o)]
    r2=[D(0,1.06,.42,1210,n),shoot('g3',0,(0,0,1.06),.42,(n,n),**o),shoot('g4',40,(0,0,1.06),.42,(n,n),**o)]
    r3=[D(0,1.03,.42,1525,n),shoot('g5',180,(0,0,1.03),.42,(n,n),**o),shoot('g6',215,(0,0,1.03),.42,(n,n),**o)]
    cv2.imwrite('gros1.png',np.vstack([np.hstack(r1),np.hstack(r2)]))
    r3+=[D(-.24,.95,.24,1210,n),shoot('g7',0,(-.24,0,.95),.24,(n,n),**o),shoot('g8',90,(0,0,1.03),.42,(n,n),**o)]
    cv2.imwrite('gros2.png',np.vstack([np.hstack(r3[:3]),np.hstack(r3[3:])]))
