"""Tester les raccords et les pièces de la coupe K dans Blender."""
import bpy,numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
sc=bpy.context.scene
def geo(n):
 o=sc.objects[n].evaluated_get(bpy.context.evaluated_depsgraph_get());m=o.data
 f=[tuple(q.vertices) for q in m.polygons]
 return BVHTree.FromPolygons([o.matrix_world@q.co*1000 for q in m.vertices],f),f
def selftest(n):
 a,f=geo(n)
 return sum(set(f[i]).isdisjoint(f[j]) for i,j in a.overlap(a))
sc.frame_set(2)
hair=[o.name for o in sc.objects if o.type=='MESH' and o.users_collection[0].name[:2] in ('02','03','05','08')]
a=[x for x in hair if x.startswith("Reprise")]
for n in hair:
 if n!='Couche' and (r:=selftest(n)):print('Auto',n,r)
for f in range(1,10):
 sc.frame_set(f)
 h=geo('Tete')[0]
 print('Crâne',f,[n for n in hair if n!='Couche' and h.overlap(geo(n)[0])])
sc.frame_set(2)
for n in a:
 g=geo(n)[0]
 print(n,'contacts',[(x,len(g.overlap(geo(x)[0]))) for x in ['Queue • courant','Lien']],'ancrage',[x for x in hair if x not in a and g.overlap(geo(x)[0])][:4])
for t in [0,.25,.5,.75,1]:
 sc.objects['Queue • courant'].data.shape_keys.key_blocks['Brise'].value=t
 bpy.context.view_layer.update()
 q=geo('Queue • courant')[0]
 print('Brise',t,'détachés',[x for x in a+['Sillage','Liseré','Lien'] if not q.overlap(geo(x)[0])])
