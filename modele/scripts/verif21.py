"""controle des fichiers livres"""
import bpy,os,math,pickle,json,struct,numpy as np
from poids import poids
D=os.getcwd()+'/';S=.2258/276
A=pickle.load(open('v20.pkl','rb'));B=pickle.load(open('mira.pkl','rb'))
fam=lambda k:k.split('.')[0];oeil={'Visage','Blanc','Blanc ombre','Iris','Paupiere','Paupiere bord','Pli','Cil','Cil avant','Sourcil_G','Sourcil_D','Aile_G','Aile_D','Fond oeil'}
print('pieces hors regard identiques a la V20 :',sum(np.array_equal(A[k][0],B[k][0]) and A[k][1]==B[k][1] for k in A if fam(k) not in oeil),'/',sum(fam(k) not in oeil for k in A))
print('differentes :',[(k,k in B and A[k][0].shape==B[k][0].shape and round(float(abs(A[k][0]-B[k][0]).max()*1e3),6)) for k in A if fam(k) not in oeil and not(k in B and A[k][0].shape==B[k][0].shape and np.array_equal(A[k][0],B[k][0]) and A[k][1]==B[k][1])],'mm')
from scipy.spatial import cKDTree
a,b=A['Visage'][0],B['Visage'][0];n=2*0;d=cKDTree(b).query(a)[0]/S;x=abs(a[:,0])/S;Y=763-(a[:,2]-1.502)/S;h=(x>14)&(x<79)&(Y>628)&(Y<668)&(a[:,1]<-.03);print('visage de face : deplacement max hors contour des yeux %.3f px'%d[~h].max())
bpy.ops.wm.open_mainfile(filepath=D+'Mira-V21.blend');s=bpy.context.scene;c=s.camera;r=bpy.data.objects['Regard']
val=lambda:{(o.name,k.name):k.value for o in bpy.data.objects if o.type=='MESH' and o.data.shape_keys for k in o.evaluated_get(bpy.context.evaluated_depsgraph_get()).data.shape_keys.key_blocks[1:]} if 0 else {(o.name,k.name):k.value for o in bpy.data.objects if o.type=='MESH' and o.data.shape_keys for k in o.data.shape_keys.key_blocks[1:]}
print('ouverture : angle',r['angle'],'cles max',max(val().values()),'camera',tuple(round(math.degrees(q)) for q in c.rotation_euler),'expressions simples',all(f.driver.is_simple_expression for i in [r]+[o.data.shape_keys for o in bpy.data.objects if o.type=='MESH' and o.data.shape_keys] for f in i.animation_data.drivers))
pire=0
for ang in range(-90,91,5):
    q=math.radians(ang);p=np.array(r.location)+2*np.array((math.sin(q),-math.cos(q),0));c.location=p;c.rotation_euler=(math.pi/2,0,q);bpy.context.view_layer.update();bpy.context.evaluated_depsgraph_get().update();W=poids(ang);v=val();pire=max(pire,max(abs(v[k]-W.get(k,0)) for k in v))
print('pilotes contre poids.py, ecart max',round(pire,5),'| angle lu a 90 :',round(r['angle'],2))
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=D+'Mira-V21.glb');t=0
for o in bpy.data.objects:
    if o.type=='MESH':
        o.data.calc_loop_triangles();t+=len(o.data.loop_triangles)
        if o.data.shape_keys:print(o.name,[(k.name,k.value) for k in o.data.shape_keys.key_blocks[1:]])
print('GLB triangles',t,'objets',len(bpy.data.objects))
