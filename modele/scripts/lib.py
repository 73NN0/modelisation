import numpy as np,math
M={} # nom -> (sommets, faces, materiau, lisse, tip, contour)
def add(name,v,f,mat,smooth=True,tip=None,line=1.0):
    k=name;i=2
    while k in M:k=f"{name}.{i}";i+=1
    M[k]=(np.array(v,float),[tuple(int(q) for q in t) for t in f],mat,smooth,None if tip is None else np.array(tip,float),line);return k
def grid(rows,closed=True,cap0=False,cap1=False):
    n=len(rows[0]);v=[p for r in rows for p in r];f=[]
    for i in range(len(rows)-1):
        for j in range(n if closed else n-1):
            a=i*n+j;b=i*n+(j+1)%n;f.append((a,b,b+n,a+n))
    if cap0:f.append(tuple(range(n))[::-1])
    if cap1:f.append(tuple(range(len(v)-n,len(v))))
    return v,f
def cr(P,m=3):
    P=np.array(P,float);o=[]
    for i in range(len(P)-1):
        a,b,c,d=P[max(i-1,0)],P[i],P[i+1],P[min(i+2,len(P)-1)]
        for k in range(m):
            t=k/m;o.append(b+.5*t*(c-a+t*(2*a-5*b+4*c-d+t*(3*(b-c)+d-a))))
    return np.array(o+[P[-1]])
def unit(v):return v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-12)
def tube(name,P,r,mat,n=5,closed=False,flat=1,up=(0,0,1),smooth=True):
    P=np.array(P,float);L=len(P);r=np.broadcast_to(r,(L,));rows=[]
    for i in range(L):
        t=unit((P[(i+1)%L]-P[i-1]) if closed else P[min(i+1,L-1)]-P[max(i-1,0)])
        u=np.cross(t,up);u=unit(u if np.linalg.norm(u)>.05 else np.cross(t,(0,1,0)));w=np.cross(u,t)
        rows.append([P[i]+r[i]*(u*math.cos(2*math.pi*k/n)+w*flat*math.sin(2*math.pi*k/n)) for k in range(n)])
    if closed:
        v,f=grid(rows+[rows[0]]);N=len(rows)*n;f=[tuple(q%N for q in t) for t in f];v=v[:N]
    else:v,f=grid(rows,True,True,True)
    return add(name,v,f,mat,smooth,line=.6)
def shell(name,rows,mat,th,closed=False,smooth=True,line=1):
    """plaque epaisse : rangee de points -> surface + dos, epaisseur vers -normale"""
    R=np.array(rows,float);a,b=R.shape[:2]
    du=np.roll(R,-1,1)-np.roll(R,1,1) if closed else np.gradient(R,axis=1);dv=np.gradient(R,axis=0)
    N=unit(np.cross(du,dv));return R,N
def box(name,c,s,mat,ax=np.eye(3)):
    v=[np.array(c)+ax.T@(np.array(q)*s) for q in [(x,y,z) for x in(-1,1) for y in(-1,1) for z in(-1,1)]]
    return add(name,v,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],mat,False)
def ball(name,c,r,mat,n=8,sq=(1,1,1)):
    rows=[[np.array(c)+r*np.array(sq)*np.array((math.cos(p)*math.cos(2*math.pi*k/n),math.cos(p)*math.sin(2*math.pi*k/n),math.sin(p))) for k in range(n)] for p in np.linspace(-1.3,1.3,max(3,n//2+(n>7)))]
    v,f=grid(rows,True,True,True);return add(name,v,f,mat)
