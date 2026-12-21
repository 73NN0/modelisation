"""Corps de demonstration en anneaux, projete sur la surface V12 (torse -17 %).
Sans tete, mains ni pieds. Aucune modification des fichiers source."""
import bpy,numpy as np,math,sys
from mathutils import Vector as Vec
from mathutils.bvhtree import BVHTree
# usage : blender -b -P anneaux.py -- Mira-V12.blend sortie.blend
A=sys.argv[sys.argv.index("--")+1:]
SRC,OUT=A[0],A[1]
bpy.ops.wm.open_mainfile(filepath=SRC,use_scripts=False)
me=bpy.data.objects['Silhouette'].data
me.calc_loop_triangles()
P=np.array([v.co for v in me.shape_keys.key_blocks[0].data]);T=np.array([t.vertices[:] for t in me.loop_triangles])
sm=lambda t:(lambda u:u*u*(3-2*u))(np.clip(t,0,1))
ax=np.abs(P[:,0]);z=P[:,2]
w=np.maximum(sm((z-.96)/.12)*sm((1.42-z)/.07),sm((ax-.20)/.04)*(z>.78))
P[:,0]-=np.sign(P[:,0])*.17*w*np.minimum(ax,.15)
S=BVHTree.FromPolygons([Vec(p) for p in P],T.tolist())
E=np.unique(np.sort(np.vstack([T[:,[0,1]],T[:,[1,2]],T[:,[2,0]]]),1),axis=0)
def cut(o,n):
    d=(P-np.array(o))@np.array(n); a,b=E.T; s=(d[a]<0)!=(d[b]<0); a,b=a[s],b[s]
    return P[a]+(P[b]-P[a])*(d[a]/(d[a]-d[b]))[:,None]
def ray(o,d):
    h=S.ray_cast(Vec(o),Vec(d))[0]
    return None if h is None else np.array(h)
V=[];F=[]
def add(p): V.append(np.array(p,float)); return len(V)-1
# --- 1. tronc : 28 colonnes, col 0 = devant, 7 = cote +X, 14 = dos
N=28
Zt=[.868,.888,.91,.935,.962,.99,1.018,1.046,1.073,1.10,1.127,1.153,1.178,1.203,1.226,1.25,1.274,1.298,1.322,1.345,1.366,1.386,1.41]
grid=[]
for zz in Zt:
    c=cut((0,0,zz),(0,0,1)); c=c[np.abs(c[:,0])<.03]; yc=(c[:,1].min()+c[:,1].max())/2; row=[]
    lim=.122 if zz>1.2 else 9
    for j in range(N):
        a=2*math.pi*j/N; d=(math.sin(a),-math.cos(a),0); h=ray((0,yc,zz),d)
        if abs(h[0])>lim: # l'aisselle : on coupe dans le plan du bras
            h=np.array(ray((np.sign(h[0])*lim*.93,yc,zz),(0,-np.sign(math.cos(a)) if abs(math.cos(a))>.01 else -1,0)))
        row.append(add(h))
    grid.append(row)
# trou d'epaule : 4 colonnes x 5 rangees
r0,r1=14,19; hole={+1:(5,9),-1:(19,23)}
for i in range(len(Zt)-1):
    for j in range(N):
        if r0<=i<r1 and any(a<=j<b for a,b in hole.values()): continue
        k=(j+1)%N; F.append((grid[i][j],grid[i][k],grid[i+1][k],grid[i+1][j]))
def bridge(A,B):
    n=len(A)
    for j in range(n): k=(j+1)%n; F.append((A[j],A[k],B[k],B[j]))
def limb(loop,centers,normals,blend,rmax=9):
    """anneaux successifs : les angles de depart glissent vers une repartition reguliere"""
    n=len(loop); prev=loop; start=None; rings=[]
    for i,(c,nr) in enumerate(zip(centers,normals)):
        nr=np.array(nr,float);nr/=np.linalg.norm(nr)
        u=np.cross(nr,(0,1,0));u/=np.linalg.norm(u);v=np.cross(nr,u)
        if start is None:
            q=np.array([V[k] for k in loop])-np.array(c); start=np.unwrap(np.arctan2(q@v,q@u))
            sg=np.sign(start[-1]-start[0]); reg=start.mean()+sg*2*math.pi*(np.arange(n)-(n-1)/2)/n
        t=min(1,(i+1)/blend); an=start*(1-t)+reg*t; ring=[]
        for a in an:
            d=u*math.cos(a)+v*math.sin(a); h=ray(c,d); ring.append(add(h if h is not None and np.linalg.norm(h-np.array(c))<rmax else np.array(c)+d*min(rmax,.05)))
        bridge(prev,ring); prev=ring; rings.append(ring)
    return rings
# --- 2. jambes : demi-anneau du bassin + 3 points d'entrejambe
bot=grid[0]; cr=[]
yf,yb=V[bot[0]][1],V[bot[14]][1]
for t in (.75,.5,.25):
    y=yf+(yb-yf)*t; h=S.ray_cast(Vec((0,y,.90)),Vec((0,0,-1)))[0]; cr.append(add((0,y,h.z if h else .84)))
KNEE=.515
Zl=[.825,.80,.77,.74,.71,.68,.65,.62,.592,.568,.548,.531,KNEE,.499,.482,.462,.438,.41,.38,.35,.32,.285,.25,.215,.18,.15,.125]
rl={}
for s in (1,-1):
    half=bot[0:15] if s>0 else [bot[(-j)%N] for j in range(15)]
    loop=half+cr
    C=[]
    for zz in Zl:
        c=cut((0,0,zz),(0,0,1)); c=c[(c[:,0]*s>0.0005)&(np.abs(c[:,0])<.25)]; C.append(((c[:,0].min()+c[:,0].max())/2,(c[:,1].min()+c[:,1].max())/2,zz))
    rl[s]=limb(loop,C,[(0,0,-1)]*len(C),5)
# --- 3. bras : bord du trou -> anneaux perpendiculaires a l'axe
arm=[]
for zz in np.arange(1.27,.985,-.03):
    c=cut((0,0,zz),(0,0,1)); c=c[(c[:,0]>.15 if zz>1.2 else c[:,0]>.17)]
    arm.append(((c[:,0].min()+c[:,0].max())/2,(c[:,1].min()+c[:,1].max())/2,zz))
arm=np.array([(.142,arm[2][1],1.293),(.160,arm[2][1],1.272)]+[a for a in arm if a[2]<1.235])
L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(arm,axis=0),axis=1))]
ts=np.linspace(0,L[-1],20)
axis=np.array([[np.interp(t,L,arm[:,k]) for k in range(3)] for t in ts])
for _ in range(3): axis[1:-1]=(axis[:-2]+2*axis[1:-1]+axis[2:])/4
tan=np.gradient(axis,axis=0)
for s,(a,b) in hole.items():
    lp=[grid[r0][j] for j in range(a,b)]+[grid[i][b] for i in range(r0,r1)]+[grid[r1][j] for j in range(b,a,-1)]+[grid[i][a] for i in range(r1,r0,-1)]
    m=np.array([s,1,1]); limb(lp,axis*m,tan*m,5,.075)
V=np.array(V)
# relaxation locale puis reprojection : aine, aisselle
adj=[set() for _ in V]
for f in F:
    for i in range(4): adj[f[i]].add(f[(i+1)%4]);adj[f[(i+1)%4]].add(f[i])
cnt={}
for f in F:
    for i in range(4): e=tuple(sorted((f[i],f[(i+1)%4])));cnt[e]=cnt.get(e,0)+1
bord={v for e,c in cnt.items() if c==1 for v in e}
zone=[i for i in range(len(V)) if i not in bord and ((V[i][2]>1.17 and abs(V[i][0])>.07) or (.76<V[i][2]<.93))]
for it in range(40):
    W=V.copy()
    for i in zone:
        q=V[i]*.5+.5*np.mean([V[j] for j in adj[i]],0); h=S.find_nearest(Vec(q))[0]; W[i]=np.array(h)
    V=W
import bmesh
m=bpy.data.meshes.new('Anneaux');m.from_pydata(V.tolist(),[],F);m.update()
bm=bmesh.new();bm.from_mesh(m);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);nm=sum(len(e.link_faces)>2 for e in bm.edges);bo=sum(len(e.link_faces)==1 for e in bm.edges);bm.to_mesh(m);bm.free()
m.update()
d=np.array([S.find_nearest(Vec(((V[f[0]]+V[f[1]]+V[f[2]]+V[f[3]])/4)))[3] for f in F])*1000
print("sommets",len(V),"quads",len(F),"tris",2*len(F),"aretes >2 faces",nm,"bords ouverts",bo,"ecart surface mm: moy",d.mean().round(2),"p95",np.percentile(d,95).round(2),"max",d.max().round(1))
o=bpy.data.objects.new('Corps_anneaux_demo',m)
sc=bpy.data.scenes.new('Demo');sc.collection.objects.link(o)
bm=bmesh.new();bm.from_mesh(m);bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context='VERTS');bm.to_mesh(m);bm.free()
# la scene source est retiree de la copie, jamais du fichier d'origine
for q in list(bpy.data.objects):
    if q is not o: bpy.data.objects.remove(q)
for q in list(bpy.data.scenes):
    if q is not sc: bpy.data.scenes.remove(q)
bpy.ops.wm.save_as_mainfile(filepath=OUT)
with open(OUT.rsplit('.',1)[0]+'.obj','w') as f: # quads conserves, lisible par toute version de Blender
    f.write('o Corps_anneaux_demo\n')
    for v in m.vertices: f.write('v %.6f %.6f %.6f\n'%(v.co.x,v.co.z,-v.co.y))
    for p in m.polygons: f.write('f '+' '.join(str(i+1) for i in p.vertices)+'\n')
