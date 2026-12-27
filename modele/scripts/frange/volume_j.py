"""Reprise des données de l'étude J sur le fichier Blender I."""
import bpy,sys
from math import exp
from pathlib import Path
from mathutils import Vector
out=Path(sys.argv[sys.argv.index('--')+1]).resolve()
sc=bpy.context.scene
sc.frame_set(2)
reglage=bpy.data.objects.new("Coupe • Volume",None)
sc.collection.objects.link(reglage)
reglage.empty_display_size=.024
reglage.location=(-.195,0,1.725)
reglage["Volume J"]=1.
reglage.id_properties_ui("Volume J").update(min=0.,max=1.,description="0 = I, 1 = J. Le visage et la queue restent en place.")
def s(a,b,x):
    t=min(1.,max(0.,(x-a)/(b-a)))
    return t*t*(3-2*t)
def courbe(n,x,y,z):
    dx=(18 if x>0 else -13)*s(77,137,abs(x))*(1-s(1660,1750,z))
    dy=9*s(20,111,y)*(1-s(1640,1755,z))-24*s(60,125,-y)*s(-9,-47,x)*(1-s(1630,1734,z))
    lien=exp(-((x-55)/41)**2-((y-45)/43)**2)
    dz=-18*s(1725,1786,z)*(1-.7*lien)+13*s(1605,1515,z)*s(5,76,y)
    dy-=6*s(1585,1525,z)*s(36,86,y)
    if n=='Couche': return Vector((0,0,min(dz,0)))
    return Vector((dx,dy,dz))
for o in sc.objects:
    if o.type!='MESH' or o.users_collection[0].name[:2] not in ('02','03','05'): continue
    if o.name in ("C","C2","Voile","A4"): continue
    m=o.data
    origine=[v.co.copy() for v in m.vertices]
    mat=o.matrix_world.copy()
    inv=mat.to_3x3().inverted()
    deltas=[inv @ (courbe(o.name,*(1000*(mat@v.co)))/1000) for v in m.vertices]
    for block in ([k.data for k in m.shape_keys.key_blocks] if m.shape_keys else [])+[m.vertices]:
        for v,d in zip(block,deltas): v.co+=d
    m.update()
    if not m.shape_keys: o.shape_key_add(name="Basis",from_mix=False)
    retour=o.shape_key_add(name="Retour I",from_mix=False)
    for v,p in zip(retour.data,origine): v.co=p
    driver=retour.driver_add('value').driver
    var=driver.variables.new()
    var.name="volume"
    var.type='SINGLE_PROP'
    var.targets[0].id=reglage
    var.targets[0].data_path='["Volume J"]'
    driver.expression="1-volume"
bpy.ops.object.select_all(action="DESELECT")
reglage.select_set(True)
bpy.context.view_layer.objects.active=reglage
bpy.context.view_layer.update()
bpy.ops.wm.save_as_mainfile(filepath=str(out/'Mira-Coiffure-J.blend'),compress=True)
