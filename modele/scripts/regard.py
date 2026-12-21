"""controle du regard : tampon de profondeur, tous les 4 deg. Iris ou blanc ne doivent jamais toucher le fond (= depasser du visage)"""
import pickle,math,numpy as np,cv2,sys
from poids import applique
S=.2258/276;Z=4;M=pickle.load(open('mira.pkl','rb'));CLE=pickle.load(open('cles.pkl','rb'))
G={'Visage':1,'Fond oeil':1,'Blanc':2,'Blanc ombre':2,'Iris':3,'Aile_G':4,'Aile_D':5,'Paupiere':4,'Paupiere bord':4,'Cil':4,'Cil avant':6,'Sourcil_G':7,'Sourcil_D':7,'Pli':8}
def ident(ang,U=(-125,125),Y=(596,690)):
    R=applique(M,CLE,ang);a=math.radians(ang);W,H=(U[1]-U[0])*Z,(Y[1]-Y[0])*Z;zb=np.full((H,W),1e9,'f');im=np.zeros((H,W),np.uint8);lo=np.zeros((H,W),bool)
    for k,e in M.items():
        g=G.get(k.split('.')[0]);
        if not g:continue
        v=R[k];x,d,y=v[:,0]/S,(v[:,1]+.0156)/S,763-(v[:,2]-1.502)/S;p=np.c_[(x*math.cos(a)+d*math.sin(a)-U[0])*Z,(y-Y[0])*Z];z=-x*math.sin(a)+d*math.cos(a)
        for t in e[1]:
            for i in range(1,len(t)-1):
                q=[t[0],t[i],t[i+1]];A=p[q];mn=np.floor(A.min(0)).astype(int);mx=np.ceil(A.max(0)).astype(int)+1;x0,y0=max(mn[0],0),max(mn[1],0);x1,y1=min(mx[0],W),min(mx[1],H)
                if x1<=x0 or y1<=y0:continue
                D=(A[1,0]-A[0,0])*(A[2,1]-A[0,1])-(A[2,0]-A[0,0])*(A[1,1]-A[0,1])
                if abs(D)<1e-9:continue
                X_,Y_=np.meshgrid(np.arange(x0,x1)+.5,np.arange(y0,y1)+.5);b=((X_-A[0,0])*(A[2,1]-A[0,1])-(A[2,0]-A[0,0])*(Y_-A[0,1]))/D;c=((A[1,0]-A[0,0])*(Y_-A[0,1])-(X_-A[0,0])*(A[1,1]-A[0,1]))/D
                zz=z[q[0]]+b*(z[q[1]]-z[q[0]])+c*(z[q[2]]-z[q[0]]);m=(b>=0)&(c>=0)&(b+c<=1)&(zz<zb[y0:y1,x0:x1]);zb[y0:y1,x0:x1][m]=zz[m];im[y0:y1,x0:x1][m]=g;lo[y0:y1,x0:x1][m]=(x[list(q)].mean()*(1 if ang>=0 else -1))<0
    return im,lo
if __name__=='__main__':
    for ang in [0,8,15,20,30,38,42,46,50,55,60,66,72,80,90,-38,-55,-72,-90]:
        im,lo=ident(ang);oe=((im==2)|(im==3));fond=cv2.dilate((im==0).astype(np.uint8),np.ones((3,3)))>0
        f=lambda m:round(m.sum()/Z/Z,1);ys=lambda m:round(np.where(m)[0].mean()/Z+596,1) if m.any() else None
        L=(im==6)&lo;R0=im.astype(int)
        if ang<0:R0=R0[:,::-1]
        pe=[];
        for r in R0[(630-596)*Z:(675-596)*Z:2]: # morsure : fond visible entre deux morceaux de peau, cils exclus
            q=np.where((r>0)&(r!=6))[0];pe.append((r[q[0]:q[-1]]==0).sum())
        n=cv2.connectedComponents((im>0).astype(np.uint8))[0]-1
        print('%4d'%ang,'contact avec le fond',f(oe&fond),'| lointain blanc',f((im==2)&lo),'iris',f((im==3)&lo),'| proche blanc',f((im==2)&~lo),'iris',f((im==3)&~lo),'| Y iris loin/pres',ys((im==3)&lo),ys((im==3)&~lo),'| cils loin',f(L),'morceaux',n,'morsure',max(pe)/Z)
