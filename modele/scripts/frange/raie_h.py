"""Depuis Mira-Coiffure-G.blend, reconstruire dix rubans au sommet. Unités en mm."""
import sys
from pathlib import Path
import bpy
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

sc = bpy.context.scene
sc.frame_set(2)
out = Path(sys.argv[sys.argv.index("--")+1]).resolve()
out.mkdir(parents=True, exist_ok=True)
origin = np.array([0.,-16.,1620.])


def smooth(t):
    x = np.clip(t,0,1)
    return x*x*(3-2*x)


def directions(x,y):
    angle = np.hypot(x,y) / 145
    r = np.sinc(angle/np.pi)/145
    return np.column_stack((x*r,y*r,np.cos(angle)))


def basis(d):
    x,y,z = d.T
    return np.column_stack([x**i * y**(k-i) for k in range(5) for i in range(k+1)])


def radius(d):
    return 1/np.linalg.norm(d/[119,127,150],axis=1)


def estimate():
    # Lisser les écarts à un ellipsoïde par régression sur les rayons de G.
    # Seuls les coefficients servent au placement. Aucun support dans la scène.
    dg = bpy.context.evaluated_depsgraph_get()
    v,f = [],[]
    for o in sc.objects:
        if o.type != "MESH" or o.hide_render or o.users_collection[0].name[:2] in ("06","07"):
            continue
        m = o.evaluated_get(dg).data
        n = len(v)
        v.extend([(o.matrix_world @ p.co)*1000 for p in m.vertices])
        f.extend([tuple(i+n for i in p.vertices) for p in m.polygons])
    b = BVHTree.FromPolygons(v,f)
    x,y = np.mgrid[-180:181:5,-180:181:5]
    keep = x*x+y*y <= 180**2
    d = directions(x[keep],y[keep])
    dist = []
    for a in d:
        h = b.ray_cast(Vector(origin+a*300), Vector(-a))[0]
        dist.append(np.linalg.norm(np.array(h)-origin) if h else 0)
    delta = dist-radius(d)
    m = basis(d)
    weight = (np.abs(delta)<22).astype(float)
    for _ in range(4):
        coeff = np.linalg.lstsq(m*weight[:,None],delta*weight,rcond=None)[0]
        error = delta-m@coeff
        weight = (np.abs(delta)<22)/np.sqrt(1+(error/5)**2)
    return coeff


fit = estimate()
# Côté, portée, ordonnées du guide (racine, deux poignées, pointe),
# demi-largeur à la raie, au ventre et décalage entre les couches.
guides = [
    (-1,123,(-76,-105,-130,-119),15,23,0.4),
    (-1,177,(-51,-67,-104,-80),21,32,1.0),
    (-1,184,(-22,-21,-58,-40),17,29,0.4),
    (-1,175,(4,14,-4,12),19,28,0.3),
    (-1,149,(29,45,36,82),16,28,-0.2),
    (1,108,(-68,-85,-65,-29),19,25,0.4),
    (1,135,(-39,-38,-25,0),18,25,0.1),
    (1,137,(-14,12,16,65),16,29,-0.5),
    (1,137,(15,49,42,92),21,25,-1.2),
    (0,119,(9,15,-26,-68),17,39,-0.9),
]


def leaf(idx, guide):
    side,length,ys,base,belly,level = guide
    o = sc.objects[f"Sommet {idx}"]
    old = o.data
    rows = (len(old.vertices)-1)//32
    # Retenir les attributs de peinture et la longueur normalisée de G.
    m = 16
    ids = np.r_[np.arange(0,rows,2)[:,None]*32 + np.arange(0,32,2)].flatten()
    ids = np.append(ids,rows*32)
    t = ids//32/rows
    a = ids%32*np.pi/16
    u,w = np.cos(a),np.sin(a)
    u[-1] = 0
    q = 1-t
    center = ys[0]*q**3 + 3*ys[1]*t*q*q + 3*ys[2]*q*t*t + ys[3]*t**3
    taper = 1-smooth((t-.41)/.59)*.48 - .52*np.clip((t-.48)/.52,0,1)**1.6
    half = (base+(belly-base)*smooth(t/.48))*taper
    if side:
        y = center+side*u*half
        x = 14-.16*y+side*(length*t-2)
    else:
        x = center-u*half
        y = 30+length*t
    d = directions(x,y)
    # Liseré de séparation court à la racine, effacement à la jonction du carré.
    relief = (1.15*w - .45*u**4 + side*.38*u)*taper
    offset = level+relief-5.5*(1-smooth(t/.097))-12*smooth((t-.49)/.51)
    # Au raccord, orienter les extrémités sous la surface des mèches longues.
    if side < 0 and idx > 1:
        offset -= 6.0*smooth((t-.47)/.41)
    if idx==10:
        offset -= 4*smooth((t-.35)/.50)
    xyz = (origin+d*(radius(d)+basis(d)@fit+offset)[:,None])*.001
    last = len(ids)-1
    faces = []
    for i in range(last):
        j = i-i%m+(i+1)%m
        faces.append((i,j,j+m,i+m) if i+m<last else (i,j,last))
    for k in range(m//2):
        cap = [(k+1)%m,k,(-k)%m,(-k-1)%m]
        faces.append(tuple(dict.fromkeys(cap)))
    mesh = bpy.data.meshes.new(f"Pan {idx} • H")
    mesh.from_pydata(xyz.tolist(),[],faces)
    mesh.update()
    assert not mesh.validate(),idx
    mesh.materials.append(o.active_material)
    for p in mesh.polygons:
        p.use_smooth = (p.index<last)
    for attr in old.attributes:
        if attr.data_type!="FLOAT" or attr.domain!="POINT":
            continue
        vals = np.array([v.value for v in attr.data])[ids]
        mesh.attributes.new(attr.name,"FLOAT","POINT").data.foreach_set("value",vals.astype('f'))
    o.data = mesh
    # Prolonger la lumière de G à travers les séparations, en coordonnées de repos.
    normal = d @ [-.57,-.46,.68]
    mass = .225+.37*normal+.23*smooth((xyz[:,1]*1000-10)/82)
    mass -= .17*np.exp(-((t-.015)/.10)**2)
    mass += .015*np.sin(3*t+u*1.6+idx) - .025*u**6
    mass -= .10*smooth(-w/.65)
    a = mesh.attributes
    a["Masse"].data.foreach_set("value",mass.astype('f'))
    # Quelques accents obliques. Laisser de longues zones de repos près de la raie.
    line = y+.33*x+71
    brush = 1-(line/4.5)**2-((x+44)/30)**2
    if idx in (6,7,8,9):
        brush = 1-((u+.3*t-.26)/.17)**2-((t-.32)/.22)**2
    if idx in (4,5,7,9,10):
        brush[:] = -1
    a["Pinceau"].data.foreach_set("value",brush.astype('f'))
    if idx == 2:
        # Accent en lame le long du pan directeur, au-dessus du reflet de frange.
        glint = 1-((u+.55*t-.43)/.28)**2-((t-.365)/.19)**2
        for name in ("Eclair A","Eclair B"):
            vals = np.array([v.value for v in a[name].data])
            vals[t<.59] = 4*glint[t<.59]
            a[name].data.foreach_set("value",vals.astype('f'))
    if idx==3:
        o.shape_key_add(name="Repos")
        key = o.shape_key_add(name="Soulever")
        for p,s in zip(key.data,smooth(t)):
            p.co.z += .048*s
    if not old.users:
        bpy.data.meshes.remove(old)


for idx,g in enumerate(guides,1):
    leaf(idx,g)
# Les arêtes des grands pans arrière forment des angles droits en vue du dessus.
# Infléchir leur bord libre dans les deux positions de la nuque.
for i in range(10,16):
    ob = sc.objects[f"Carre_{i:02}"]
    for key in ob.data.shape_keys.key_blocks:
        for j,p in enumerate(key.data[:-1]):
            s,k = divmod(j,12)
            u = np.cos(k*np.pi/6)
            f = smooth((s-9)/10)*smooth((30-s)/6)
            amount = f*(6.9*max(0,u)**3+2.0*max(0,-u)**3)
            x,y = p.co.xy
            p.co.xy *= 1-.001*amount/max(.01,np.hypot(x,y))
    for p,r in zip(ob.data.vertices,ob.data.shape_keys.key_blocks[0].data):
        p.co = r.co

bpy.data.texts.new("00 • Étude H").write(
    "H • Sommet 1 à 10 reconstruits depuis G. Modifier les sommets en mode Édition.\n"
    "Sommet 3 > Soulever pour voir la superposition. Revenir à zéro pour le repos.\n"
    "Vues 1 à 9, dessus en 5, plongée en 9. Les textes précédents documentent les états antérieurs.\n"
)
bpy.context.preferences.filepaths.save_version = 0
bpy.ops.wm.save_as_mainfile(filepath=str(out/"Mira-Coiffure-H.blend"),compress=True)
