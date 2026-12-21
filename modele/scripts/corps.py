"""Corps Mira V13 : surface V12 reproportionnee d'apres la planche, puis anneaux de quads."""
import bpy,numpy as np,math
from mathutils import Vector as Vec
from mathutils.bvhtree import BVHTree
SRC="/home/claude/mira_src/modeles/Mira-V12.blend"
K=.00197 # metre par pixel du dessin, semelle y=910, axe x=1210
sm=lambda t:(lambda u:u*u*(3-2*u))(np.clip(t,0,1))
def tab(z,*p):
    p=sorted(p);return np.interp(z,[a for a,b in p],[b for a,b in p])
def smooth_tab(z,*p):
    p=np.array(sorted(p));g=np.linspace(p[0,0]-.1,p[-1,0]+.1,600);v=np.interp(g,p[:,0],p[:,1])
    k=np.hanning(31);k/=k.sum();v=np.convolve(np.pad(v,15,'edge'),k,'valid');return np.interp(z,g,v)
def load():
    bpy.ops.wm.open_mainfile(filepath=SRC,use_scripts=False)
    me=bpy.data.objects['Silhouette'].data;me.calc_loop_triangles()
    P=np.array([v.co for v in me.shape_keys.key_blocks[0].data]);T=np.array([t.vertices[:] for t in me.loop_triangles]);return P,T
def armx(z): return smooth_tab(z,(.80,.262),(.90,.256),(.96,.245),(1.0,.232),(1.05,.206),(1.10,.180),(1.17,.157),(1.24,.139),(1.30,.122))
def warp(P):
    x,y,z=P.T;s=np.sign(x);ax=np.abs(x)
    zn=smooth_tab(z,(0,.115),(.12,.236),(.36,.485),(.515,.655),(.70,.80),(.842,.976),(.90,1.015),(.99,1.10),(1.10,1.215),(1.24,1.335),(1.30,1.388),(1.335,1.418),(1.38,1.45),(1.42,1.488),(1.5,1.568))
    # tronc : largeur et profondeur par niveau
    fx=smooth_tab(z,(.80,.93),(.87,.93),(.93,.90),(1.0,.84),(1.06,.77),(1.10,.745),(1.16,.74),(1.24,.745),(1.30,.80),(1.34,.80),(1.40,.74),(1.5,.74))
    fy=smooth_tab(z,(.80,.92),(.87,.93),(.93,.92),(1.0,.86),(1.10,.82),(1.24,.84),(1.32,.80),(1.40,.76))
    edge=smooth_tab(z,(1.0,.17),(1.15,.15),(1.24,.142),(1.32,.142),(1.5,.142))
    xt=fx*np.minimum(ax,edge)+.5*np.maximum(ax-edge,0); yt=y*fy
    arm=sm((ax-edge+.008)/.05)*(z>.78)*sm((1.345-z)/.04)
    cs_=smooth_tab(z,(.80,.365),(.90,.35),(.96,.336),(1.0,.316),(1.05,.29),(1.10,.271),(1.24,.208),(1.30,.168))
    ya=smooth_tab(z,(.80,-.02),(1.0,-.012),(1.15,.006),(1.32,.008))
    aw=np.where(z<.985,.62,.625)
    xa=armx(z)+(ax-cs_)*aw; xt=xt*(1-arm)+xa*arm; yt=yt*(1-arm)+(ya+(y-ya)*.70)*arm
    za=smooth_tab(z,(.78,.83),(.985,1.012),(1.05,1.115),(1.10,1.175),(1.24,1.33),(1.30,1.385),(1.34,1.415))
    zz=zn*(1-arm)+za*arm
    # jambes : axe et epaisseur du dessin
    leg=sm((.86-z)/.10)*(ax<.25)
    cs=smooth_tab(z,(.05,.140),(.12,.1383),(.25,.132),(.38,.1226),(.48,.1141),(.54,.108),(.60,.1016),(.70,.0981),(.80,.0928),(.86,.088))
    ct=smooth_tab(z,(.05,.160),(.12,.157),(.25,.146),(.38,.134),(.48,.113),(.54,.105),(.60,.101),(.70,.094),(.80,.087),(.86,.0845))
    wf=smooth_tab(z,(.05,.95),(.12,.92),(.36,.86),(.50,.88),(.60,.86),(.70,.89),(.80,.95),(.86,.97))
    xl=ct+(ax-cs)*wf; yl=y*smooth_tab(z,(.05,.95),(.36,.86),(.6,.86),(.8,.92),(.9,.93))
    X=xt*(1-leg)+np.maximum(xl,0)*leg; Y=yt*(1-leg)+yl*leg
    return np.c_[s*X,Y,zz]
class Surf:
    def __init__(o,P,T):
        o.P,o.T=P,T;o.S=BVHTree.FromPolygons([Vec(p) for p in P],T.tolist())
        o.E=np.unique(np.sort(np.vstack([T[:,[0,1]],T[:,[1,2]],T[:,[2,0]]]),1),axis=0)
    def cut(o,z):
        d=o.P[:,2]-z;a,b=o.E.T;q=(d[a]<0)!=(d[b]<0);a,b=a[q],b[q];return o.P[a]+(o.P[b]-o.P[a])*(d[a]/(d[a]-d[b]))[:,None]
    def ray(o,p,d):
        h=o.S.ray_cast(Vec(p),Vec(d))[0];return None if h is None else np.array(h)
    def near(o,p):
        h,n,_,_=o.S.find_nearest(Vec(p));return np.array(h),np.array(n)
if __name__=="__main__":
    P,T=load();Q=warp(P);np.savez('surf.npz',P=Q,T=T);S=Surf(Q,T)
    import cv2
    d=cv2.imread('/home/claude/mira_src/art/Mira-armure.png');s=2
    im=cv2.resize(d[0:941,1050:1370],None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC);ov=im.copy()
    px=np.c_[(1210+Q[:,0]/K-1050)*s,(910-Q[:,2]/K)*s]
    m=np.zeros(im.shape[:2],np.uint8)
    for t in T: cv2.fillConvexPoly(m,px[t].astype(np.int32),255)
    c,_=cv2.findContours(m,cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE);cv2.drawContours(ov,c,-1,(255,0,255),2)
    m2=np.full(im.shape,235,np.uint8);py=np.c_[(160+Q[:,1]/K)*s,(910-Q[:,2]/K)*s]
    for t in T: cv2.fillConvexPoly(m2,py[t].astype(np.int32),(90,60,50))
    o=np.hstack([ov,m2]);cv2.imwrite('ov.png',cv2.resize(o,None,fx=.8,fy=.8,interpolation=3))
