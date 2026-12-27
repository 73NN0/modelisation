"""Contrôle visuel. Deux vues rapprochées sur les mêmes cinq guides. Ne pas enregistrer la scène."""
import bpy,sys,math
from pathlib import Path
from mathutils import Vector
sc=bpy.context.scene
d=Path(sys.argv[sys.argv.index('--')+1]).resolve()
d.mkdir(exist_ok=True,parents=True)
sc.frame_set(2)
cam=sc.camera
cam.animation_data_clear()
cam.data.animation_data_clear()
sc.render.resolution_x=sc.render.resolution_y=1000
sc.cycles.samples=6
for o in sc.objects:
    if o.name in ('Queue • courant','Liseré','Sillage'):
        o.hide_render=True
colors={'avant':(.98,.54,.11),'couronne':(.17,.70,.90),'tempe':(.96,.24,.21),'arrière':(.50,.37,.92),'côté':(.95,.34,.57)}
for key,c in colors.items():
    o=sc.objects['Reprise • '+key]
    m=bpy.data.materials.new('Contrôle '+key)
    m.use_nodes=True
    t=m.node_tree;t.nodes.clear()
    out=t.nodes.new('ShaderNodeOutputMaterial')
    e=t.nodes.new('ShaderNodeEmission')
    e.inputs[0].default_value=(*c,1)
    a=t.nodes.new('ShaderNodeAmbientOcclusion')
    a.inputs['Distance'].default_value=.018
    a.samples=4
    t.links.new(a.outputs[1],e.inputs[1]);t.links.new(e.outputs[0],out.inputs[0])
    o.active_material=m
def view(name,angle,tilt,scale):
    a=math.radians(angle);b=math.radians(tilt)
    cam.rotation_euler=(math.pi/2-b,0,a)
    cam.location=Vector((.011,.005,1.71))+cam.rotation_euler.to_matrix()@Vector((0,0,2))
    cam.data.ortho_scale=scale
    sc.render.filepath=str(d/(name+'.png'))
    bpy.ops.render.render(write_still=True)
view('chemins',32,68,.291)
for o in sc.objects:
    if o.type=='MESH' and o.name!='Lien' and not o.name.startswith('Reprise'):
        o.hide_render=True
view('guides',32,68,.291)
