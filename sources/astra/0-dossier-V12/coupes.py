import bpy as b,bmesh,numpy as np,csv,os
from pathlib import Path
root=Path(__file__).resolve().parent
f=open(root/'sections.csv','w',newline='')
w=csv.writer(f)
w.writerow('version z_cm boucle x_min x_max y_min y_max largeur profondeur perimetre ferme'.split())
for ver in (10,11,12):
 b.ops.wm.open_mainfile(filepath=str(root.parent/'modeles'/f'Mira-V{ver}.blend'))
 obj=b.data.objects['Silhouette']
 m=obj.data
 bm=bmesh.new();bm.from_mesh(m)
 print(ver,'non manifold',sum(not e.is_manifold for e in bm.edges));bm.free()
 if ver==12:
  for o in b.context.scene.objects:
   if o.type=='MESH':
    Z=[(o.matrix_world@v.co).z*100 for v in o.data.vertices]
    print(o.name,round(min(Z),2),round(max(Z),2))
  for k in m.shape_keys.key_blocks:
   print(k.name,k.value,k.slider_min,k.slider_max, max((p.co-q.co).length for p,q in zip(k.data,m.shape_keys.key_blocks[0].data))*100)
 P=np.array([obj.matrix_world@v.co for v in m.shape_keys.key_blocks[0].data])*100
 m.calc_loop_triangles()
 T=np.array([t.vertices[:] for t in m.loop_triangles]);Z=P[T,2]
 for z in np.arange(0.05,145,1):
  adj={};pts={}
  for tri in T[(Z.min(axis=1)<z)&(Z.max(axis=1)>=z)]:
   keys=[]
   for i,j in zip(tri,tri[[1,2,0]]):
    if (P[i,2]<z)==(P[j,2]<z):continue
    a,c=sorted([i,j]);k=(a,c);keys.append(k)
    if k not in pts:pts[k]=P[a,:2]+(P[c,:2]-P[a,:2])*(z-P[a,2])/(P[c,2]-P[a,2])
   u,v=keys;adj.setdefault(u,[]).append(v);adj.setdefault(v,[]).append(u)
  loops=[]
  while adj:
   stack=[next(iter(adj))];A=[];L=0;closed=True
   while stack:
    k=stack.pop()
    if k not in adj:continue
    nb=adj.pop(k);closed &= len(nb)==2;stack+=nb;A.append(pts[k])
    for n in nb:L+=np.linalg.norm(pts[k]-pts[n])/2
   x,y=np.array(A).T
   loops.append([min(x),max(x),min(y),max(y),np.ptp(x),np.ptp(y),L,int(closed)])
  for i,row in enumerate(sorted(loops)):w.writerow([ver,round(z,2),i]+[round(r,3) for r in row])
f.close()
