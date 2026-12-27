"""Contrôle Blender des pans de G et H, sans modifier les fichiers."""
from pathlib import Path
import sys
import bpy
import bmesh
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree


def tree(objects):
    dg = bpy.context.evaluated_depsgraph_get()
    verts, faces = [], []
    for obj in objects:
        mesh = obj.evaluated_get(dg).data
        start = len(verts)
        verts.extend([(obj.matrix_world @ p.co)*1000 for p in mesh.vertices])
        faces.extend([tuple(i+start for i in p.vertices) for p in mesh.polygons])
    return BVHTree.FromPolygons(verts, faces), faces


def thickness(o, size):
    a = np.array([v.co[:] for v in o.data.vertices])[:-1].reshape(-1,size,3)
    return 1000*np.linalg.norm(a[:,size//4]-a[:,3*size//4],axis=1).max()


def snapshot(o):
    m = o.data
    coords = tuple(tuple(p.co) for p in m.vertices)
    faces = tuple(tuple(p.vertices) for p in m.polygons)
    keys = tuple((k.name, k.value, tuple(tuple(p.co) for p in k.data))
                 for k in m.shape_keys.key_blocks) if m.shape_keys else ()
    return (coords, faces, keys, tuple(tuple(row) for row in o.matrix_world))


def check_one(o):
    b = bmesh.new()
    b.from_mesh(o.data)
    # Le carré d'origine est ouvert à sa racine, sur les douze premiers indices.
    rim = {tuple(sorted(v.index for v in e.verts)) for e in b.edges if e.is_boundary}
    expected = {tuple(sorted((i,(i+1)%12))) for i in range(12)} if o.name.startswith("Carre_") else set()
    assert rim == expected and all(e.is_boundary or (e.is_manifold and e.is_contiguous)
                                   for e in b.edges), o.name
    b.free()
    bvh, faces = tree([o])
    isolated = [(i,j) for i,j in bvh.overlap(bvh) if set(faces[i]).isdisjoint(faces[j])]
    print(o.name, "auto-intersections", len(isolated)//2, isolated[:2])
    return len(isolated)


g,h,out = map(Path,sys.argv[sys.argv.index("--")+1:][:3])
out.mkdir(parents=True,exist_ok=True)
same = {}
rows = ["version\tx_mm\ty_mm\tz_mm"]
for label, path, size in (("G",g,32),("H",h,16)):
    bpy.ops.wm.open_mainfile(filepath=str(path.resolve()),load_ui=False,use_scripts=False)
    sc = bpy.context.scene
    sc.frame_set(2)
    panels = [sc.objects[f"Sommet {i}"] for i in range(1,11)]
    hems = [sc.objects[f"Carre_{i:02}"] for i in range(10,16)]
    scene = {o.name:snapshot(o) for o in sc.objects
             if o.type=="MESH" and o not in panels+hems}
    if label=="G":
        same = scene
    else:
        assert same == scene
        print(len(scene),"autres maillages identiques, clés comprises")
    print(label,"épaisseurs maximales au milieu de chaque section en mm",
          np.round([thickness(o,size) for o in panels],2))
    scalp,_ = tree([o for o in sc.objects if o.type=="MESH" and not o.hide_render
                    and o.users_collection[0].name[:2] not in ("06","07")])
    for x in (-30,-40,-50):
        heights = []
        for y in range(-80,31):
            v = scalp.ray_cast(Vector((x,y,2100)),Vector((0,0,-1)))[0]
            rows.append(f"{label}\t{x}\t{y}\t{v.z:.3f}")
            heights.append(v.z)
        a = np.array(heights)
        print(label,x,"plus grand creux par rapport à la corde de 20 mm",
              round(np.max((a[20:]+a[:-20])/2-a[10:-10]),2),"mm")
    if label=="H":
        errors = sum(check_one(o) for o in panels+hems)
        for frame in range(1,10):
            sc.frame_set(frame)
            assert not tree([sc.objects["Tete"]])[0].overlap(tree(hems)[0]),frame
        sc.frame_set(2)
        for val in (.25,.5,.75,1.):
            panels[2].data.shape_keys.key_blocks["Soulever"].value = val
            bpy.context.view_layer.update()
            errors += check_one(panels[2])
        assert not errors,errors
(out/"coupes.tsv").write_text("\n".join(rows)+"\n")
