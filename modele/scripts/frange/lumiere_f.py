"""Tester le relief des mèches sur une copie de la scène E. Blender 4.3."""
from pathlib import Path
import bpy
import sys
import hashlib

sc = bpy.context.scene
dest = Path(sys.argv[sys.argv.index("--") + 1]).resolve()
dest.mkdir(parents=True, exist_ok=True)
sc.frame_set(2)


def empreinte():
    h = hashlib.sha256()
    for o in sorted(sc.objects, key=lambda x: x.name):
        if o.type != "MESH":
            continue
        h.update(o.name.encode())
        h.update(str(o.matrix_world[:]).encode())
        for v in o.data.vertices:
            h.update(str(v.co[:]).encode())
        for p in o.data.polygons:
            h.update(str(p.vertices[:]).encode())
    return h.hexdigest()


avant = empreinte()
original = bpy.data.materials["Mira • Encre et jade"]
m = original.copy()
m.name = "Mira • Relief des mèches"
for o in sc.objects:
    if o.type == "MESH" and o.active_material == original and o.users_collection[0].name[:2] in ("02","03","05") and o.name != "Couche":
        o.active_material = m
nt = m.node_tree
nodes = nt.nodes
link = nt.links.new
r = nodes["Color Ramp"].color_ramp
# Donner des valeurs distinctes aux demi-teintes vertes dans la zone de la tempe.
palette = [(0,"07121e"),(.15,"0b1c28"),(.205,"0e282c"),(.385,"103232"),
           (.40,"133c37"),(.61,"194e43"),(.63,"206252"),(1,"3c9376")]
for el,(x,c) in zip(list(r.elements), palette):
    el.position=x
    el.color=tuple(((v/255+.055)/1.055)**2.4 for v in bytes.fromhex(c))+(1,)


def node(typ,label,x,y):
    n=nodes.new("ShaderNode"+typ)
    n.label=label
    n.location=(x,y)
    return n


def math_node(op,x,y,left,right,label):
    n=node("Math",label,x,y)
    n.operation=op
    for i,a in enumerate((left,right)):
        if isinstance(a,(float,int)):
            n.inputs[i].default_value=a
        else:
            link(a,n.inputs[i])
    return n.outputs[0]


# Les recouvrements assombrissent la mèche du dessous. L'effet suit les poses.
ao=node("AmbientOcclusion","Distance locale", -880,-900)
ao.inputs["Distance"].default_value=.011
ao.samples=16
cavity=math_node("SUBTRACT",-665,-900,1,ao.outputs["AO"],"Proximité")
shade=math_node("MULTIPLY",-460,-900,cavity,.68,"Contraste du creux")
border=math_node("POWER",-665,-1100,nodes["Attribute.006"].outputs["Fac"],6,"Bords")
edge=math_node("MULTIPLY",-460,-1100,border,.29,"Largeur du trait")
v=math_node("MULTIPLY",-665,-680,nodes["Attribute"].outputs["Fac"],.89,"Lumière de E")
v=math_node("ADD",-460,-680,v,.152,"Ouvrir les ombres")
v=math_node("SUBTRACT",-240,-680,v,edge,"Galbe")
v=math_node("SUBTRACT",-40,-680,v,shade,"Tons de F")
link(v,nodes["Color Ramp"].inputs["Fac"])
assert avant==empreinte()
print("Géométrie E et F",avant,flush=True)
if "--test" in sys.argv:
    sc.render.resolution_percentage=52
    sc.cycles.samples=4
else:
    note=bpy.data.texts.new("00 • Étude F")
    note.write("Matériau Relief des mèches. F12 dans Cycles, images 1 à 9 comme E. La géométrie reste celle de E. Le matériau utilise les attributs de la coiffure et les ombres de proximité. Le fichier E reste le témoin.")
    bpy.ops.wm.save_as_mainfile(filepath=str(dest/"Mira-Coiffure-F.blend"),compress=True)
for i in ([2,3,1,6,9] if "--test" in sys.argv else range(1,10)):
    sc.frame_set(i)
    sc.render.filepath=str(dest/f"vue{i}.png")
    bpy.ops.render.render(write_still=True)
