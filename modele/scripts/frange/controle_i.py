"""Comparer H et I dans Blender, vérifier la zone de la raie et les longueurs."""
import sys
from pathlib import Path
import bpy
import bmesh
from mathutils import Vector
from mathutils.bvhtree import BVHTree

h,i,out = [Path(p).resolve() for p in sys.argv[sys.argv.index("--")+1:][:3]]
out.mkdir(exist_ok=True,parents=True)
changed = ["Raie"]+[f"Sommet {j}" for j in (11,12,13)]+[f"Carre_{j:02}" for j in range(16)]
removed = [f"Sommet {j}" for j in range(1,11)]


def geo(objs):
    dg = bpy.context.evaluated_depsgraph_get()
    v,f,tags = [],[],[]
    for o in objs:
        data = o.evaluated_get(dg).data
        n = len(v)
        v.extend([(o.matrix_world @ q.co)*1000 for q in data.vertices])
        f.extend(tuple(j+n for j in p.vertices) for p in data.polygons)
        tags.extend([o.name]*len(data.polygons))
    return BVHTree.FromPolygons(v,f),f,tags


def coverage(sc,skip):
    b,_,tags = geo([o for o in sc.objects if o.type=="MESH" and not o.hide_render
                    and o.users_collection[0].name[:2] not in ("06","07") and o.name not in skip])
    hits = []
    for y in range(-50,21):
        for x in range(-35,36):
            _,_,j,_ = b.ray_cast(Vector((x,y,2100)),Vector((0,0,-1)))
            hits.append("-" if j is None else tags[j])
    return {k:hits.count(k) for k in ("Couche","Tete","-")}


def load(path):
    bpy.ops.wm.open_mainfile(filepath=str(path),load_ui=False,use_scripts=False)
    sc = bpy.context.scene
    sc.frame_set(2)
    return sc


def pose(o):
    m = o.data
    return (tuple(tuple(v.co) for v in m.vertices),
            tuple(tuple(p.vertices) for p in m.polygons),
            tuple((k.name,k.value,tuple(tuple(p.co) for p in k.data))
                  for k in m.shape_keys.key_blocks) if m.shape_keys else ())


def verify(o):
    b = bmesh.new()
    b.from_mesh(o.data)
    border = {tuple(sorted(v.index for v in e.verts)) for e in b.edges if e.is_boundary}
    expected = set() if o.name.startswith("Sommet") else {tuple(sorted((j,(j+1)%12))) for j in range(12)}
    assert border==expected and all(e.is_boundary or (e.is_contiguous and e.is_manifold)
                                    for e in b.edges),o.name
    seen = set()
    todo = [next(iter(b.verts))]
    while todo:
        v = todo.pop()
        if v not in seen:
            seen.add(v)
            todo.extend(e.other_vert(v) for e in v.link_edges)
    assert len(seen)==len(b.verts),o.name
    b.free()
    tree,faces,_ = geo([o])
    assert not any(set(faces[p]).isdisjoint(faces[q]) for p,q in tree.overlap(tree)),o.name


sc = load(h)
old = {o.name:pose(o) for o in sc.objects if o.type=="MESH" and o.name not in removed}
print("H",coverage(sc,[]))
print("H sans les dix",coverage(sc,removed))
sc = load(i)
assert set(old)=={o.name for o in sc.objects if o.type=="MESH"}
for name,saved in old.items():
    if name not in changed:
        assert saved == pose(sc.objects[name]),name
    else:
        o = sc.objects[name]
        assert saved[1]==pose(o)[1],name
        if name!="Carre_01":
            assert tuple(o.data.vertices[-1].co)==saved[0][-1],name
        verify(o)
print("I",coverage(sc,[]))
print("Pièces continues",len(changed),"autres maillages conservés",len(old)-len(changed))
for frame in range(1,10):
    sc.frame_set(frame)
    skull = geo([sc.objects["Tete"]])[0]
    assert not skull.overlap(geo([sc.objects[n] for n in changed])[0]),frame
print("Pas de rencontre de la tête avec les vingt longueurs sur neuf poses")
sc.frame_set(2)
k = sc.objects["Raie"].data.shape_keys.key_blocks["Soulever"]
for a in [0,.25,.5,.75,1]:
    k.value = a
    bpy.context.view_layer.update()
    verify(sc.objects["Raie"])
k.value = 0
print("Soulèvement de Raie contrôlé sur cinq poses")
if "--details" in sys.argv:
    sc.cycles.samples = 5
    sc.render.resolution_x = sc.render.resolution_y = 900
    def render(stem):
        sc.render.filepath = str(out/(stem+".png"))
        bpy.ops.render.render(write_still=True)
    for o in sc.objects:
        if o.users_collection and o.users_collection[0].name[:2] in ("06","07"):
            o.hide_render = True
    sc.frame_set(5)
    cam = sc.camera
    cam.animation_data_clear()
    cam.data.animation_data_clear()
    cam.location = (0,-.015,3.615)
    cam.rotation_euler = (0,0,0)
    cam.data.ortho_scale = .364
    render("raie")
    # Une couleur par objet pour suivre la continuité d'un bord.
    palette = [(.17,.61,.52),(.028,.24,.25),(.045,.40,.39),(.49,.81,.65)]
    for j,n in enumerate(changed):
        o = sc.objects[n]
        mat = bpy.data.materials.new(n)
        mat.use_nodes = True
        nodes = mat.node_tree.nodes
        e = nodes.new("ShaderNodeEmission")
        e.inputs[0].default_value = (*((1.,.51,.1) if j==0 else palette[j%4]),1)
        mat.node_tree.links.new(e.outputs[0],nodes["Material Output"].inputs[0])
        o.active_material = mat
    render("pans")
    from math import radians,cos,sin,pi
    a = radians(-65)
    cam.location = (2*sin(a),-.015-2*cos(a),1.635+1.25)
    cam.rotation_euler = (pi/2-radians(32),0,a)
    cam.data.ortho_scale = .40
    render("droite")
    k.value = 1
    render("soulevee")
