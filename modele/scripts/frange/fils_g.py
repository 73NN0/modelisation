"""Contrôle du modèle G dans Blender, à lancer sur une copie en mémoire."""
import bpy, sys, pathlib
from collections import Counter

scene = bpy.context.scene
dest = pathlib.Path(sys.argv[sys.argv.index("--")+1]).resolve()
dest.mkdir(parents=True, exist_ok=True)
scene.render.use_freestyle = False
scene.cycles.samples = 5
scene.render.resolution_percentage = 100
scene.render.resolution_x = scene.render.resolution_y = 1500


def clay(name, color, shade):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    e = nt.nodes.new("ShaderNodeEmission")
    e.inputs[0].default_value = (*color,1)
    if shade:
        ao = nt.nodes.new("ShaderNodeAmbientOcclusion")
        ao.inputs["Color"].default_value = (*color,1)
        ao.inputs["Distance"].default_value = .018
        ao.samples = 8
        nt.links.new(ao.outputs[0], e.inputs[0])
    nt.links.new(e.outputs[0],nt.nodes["Material Output"].inputs[0])
    return m


shade = clay("Masse",(.40,.69,.65),True)
ink = clay("Tracé",(.005,.047,.061),False)
pin = clay("Or",(.83,.56,.18),True)
skin = clay("Visage",(.77,.715,.65),True)
groups = Counter()
triangles = Counter()
for o in list(scene.objects):
    if o.type!='MESH' or o.hide_render:
        continue
    if o.name.startswith(("Aile_", "Sourcil_")):
        o.hide_render=True
        continue
    hair = o.active_material.name.startswith("Mira •")
    if hair:
        o.data.calc_loop_triangles()
        key = ("sommet" if o.name.startswith("Sommet") else "queue" if o.name.startswith(("Queue","Sillage","Liseré")) else "carré" if o.name.startswith("Carre") else "couche" if o.name=="Couche" else "mèches")
        triangles[key] += len(o.data.loop_triangles)
        groups.update(len(p.vertices) for p in o.data.polygons)
        data = bpy.data.curves.new(o.name+" lignes","CURVE")
        data.dimensions="3D"
        data.bevel_depth=.000123
        data.bevel_resolution=0
        data.resolution_u=1
        data.materials.append(ink)
        ob = bpy.data.objects.new(data.name,data)
        scene.collection.objects.link(ob)
        ob.matrix_world = o.matrix_world.copy()
        mesh = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).data
        xyz=[(*v.co,1.) for v in mesh.vertices]
        for edge in mesh.edges:
            a,b=edge.vertices
            s=data.splines.new("POLY")
            s.points.add(1)
            s.points[0].co=xyz[a]
            s.points[1].co=xyz[b]
    o.data.materials.clear()
    o.data.materials.append(shade if hair else (skin if o.name=="Tete" else pin))
print("Triangles",triangles, sum(triangles.values()),flush=True)
print("Faces des cheveux au repos",groups,flush=True)
for idx in (9,3,6,5):
    scene.frame_set(idx)
    scene.render.filepath=str(dest/f"fil{idx}.png")
    bpy.ops.render.render(write_still=True)
