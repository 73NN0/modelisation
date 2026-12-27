"""Dans Blender, repartir de H et remonter les longues mèches du carré. Unités en mm."""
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
    # Lisser les écarts à un ellipsoïde par régression sur les rayons de H.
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
for i in range(1,11):
    ob = sc.objects[f"Sommet {i}"]
    data = ob.data
    bpy.data.objects.remove(ob,do_unlink=True)
    bpy.data.meshes.remove(data)

# Chaque ligne gouverne le début d'une vraie mèche jusqu'à un anneau de H.
# N° du raccord, position et demi-section à la racine, point de contrôle
# de la trajectoire, demi-section vers le milieu et hauteur sur le volume.
paths = {
    "Sommet 11": (25, (26,-64,13,-1), (29,-88), (18,-6), -.3),
    "Sommet 12": (18, (22,-62,5,-15), (-32,-112), (16,-27), .4),
    "Sommet 13": (15, (22,-54,3,-14), (-55,-87), (5,-26), 1.8),
    "Raie":      (21, (22,-43,-2,16), (-41,-47), (-4,28), 1.1),
    15: (13, (21,-26,-1,15), (-41,-36), (-4,28), 1.7),
    14: (13, (18,-11,0,14), (-53,-1), (2,25), 1.3),
    13: (12, (13,0,2,14), (-51,24), (9,25), .3),
    12: (12, (12,1,7,13), (-52,50), (17,24), -.9),
    11: (11, (11,2,10,9), (-43,65), (22,20), -.8),
    10: (11, (10,-2,13,6), (-16,70), (25,12), -.7),
    9:  (11, (12,-6,16,-2), (25,64), (29,-1), -.3),
    8:  (11, (15,-7,11,-7), (54,70), (27,-14), -.5),
    7:  (10, (16,-9,10,-10), (77,49), (25,-16), -1.1),
    6:  (11, (17,-15,6,-14), (81,7), (17,-20), -.2),
    5:  (12, (18,-22,4,-14), (76,-20), (12,-23), .1),
    4:  (13, (20,-34,1,-17), (80,-40), (6,-25), .8),
    3:  (13, (22,-39,-3,-12), (80,-55), (3,-21), -.6),
    2:  (14, (24,-48,-3,-14), (72,-67), (0,-21), 0.),
    1:  (16, (24,-54,-4,-15), (52,-80), (-3,-23), 1.1),
    0:  (17, (26,-64,-5,-11), (40,-94), (-3,-18), .3),
}


def chart(a):
    unit = a / np.linalg.norm(a,axis=-1,keepdims=True)
    angle = np.arccos(unit[...,2:3])
    return 145*unit[...,:2]/np.sinc(angle/np.pi)


def replace(key,end,root,ctrl,width,level):
    name = f"Carre_{key:02}" if isinstance(key,int) else key
    o = sc.objects[name]
    m = o.data
    r = 12 if len(m.vertices)==373 else 32
    n = end*r
    old = np.array([v.co[:] for v in m.vertices])*1000
    cross = chart(old[n:n+r]-origin)
    e = cross.mean(0)
    b = (cross[0]-cross[r//2])*.5
    i = np.arange(n)
    t = (i//r/end)[:,None]
    u,w = (f(i*2*np.pi/r)[:,None] for f in (np.cos,np.sin))
    s = 1-t
    center = s*s*root[:2]+2*t*s*ctrl+t*t*e
    l = smooth(t*2)
    k = smooth(t*2-1)
    span = (1-l)*root[2:] + (l-k)*width + k*b
    xy = center+u*span
    d = directions(*xy.T)
    # La raie se referme à la couronne. Les racines de la nuque restent couvertes.
    groove = 5.5*smooth((-xy[:,1:2]-6)/22)*(1-smooth(t/.17))
    if isinstance(key,int) and 7<=key<=13:
        groove += 4*(1-smooth(t/.21))
    z = (radius(d)+basis(d)@fit)[:,None]+level+1.9*w-.94*u**4-groove
    # La séparation se termine en avant de l'aplomb de l'oreille.
    # L'accent est commun à toutes les mèches qui traversent la zone.
    x,y = xy.T
    along = smooth((-y-12)/23)*smooth((y+83)/21)
    axis = 18-.14*(y+26)
    fold = np.exp(-((x-axis)/8)**2)*along
    lift = 5.2*np.exp(-((x+13)/43)**2-((y+56)/40)**2)
    z += (lift-4.3*fold)[:,None]
    target = origin + d*z
    # Raccord progressif aux positions existantes, puis pointes intactes.
    mix = smooth((t-.46)/.54)
    a = target*(1-mix)+old[:n]*mix
    delta = (a-old[:n])*.001
    blocks = [m.vertices]
    if m.shape_keys:
        blocks.extend(k.data for k in m.shape_keys.key_blocks)
    for block in blocks:
        for j,p in enumerate(delta):
            block[j].co += Vector(p)
    # Peinture commune aux départs. Conserver les reflets des longueurs.
    light = d @ [-.57,-.46,.68]
    mass = .22+.37*light+.23*smooth((a[:,1]-10)/82)+.016*level
    mass -= .024*u[:,0]**6+.022*groove[:,0]
    # Des reflets obliques suivent le mouvement de la frange.
    mass += .06*along-.15*fold-.025*(u[:,0]**4)
    paint = 1 - ((y+.32*x+57)/4.3)**2 - ((x+33)/31)**2
    if key in (4,6):
        paint = 1-((u[:,0]-.12*t[:,0]-.11)/.25)**2-((t[:,0]-.32)/.21)**2
    if key=="Sommet 13":
        paint = 1-((u[:,0]+.37-.22*t[:,0])/.18)**2-((t[:,0]-.38)/.32)**2
    if key=="Sommet 12":
        paint[:] = -3
    # Bande blanche discontinue sur le pan de frange.
    glint = -12*np.ones(n)
    if key=="Sommet 13":
        glint = 6*(1-((u[:,0]-.63+.47*t[:,0])/.33)**2-((t[:,0]-.45)/.27)**2)
    for attr,values in (("Masse",mass),("Eclair A",glint),("Eclair B",glint),("Pinceau",paint)):
        data = m.attributes[attr].data
        src = np.array([v.value for v in data])
        keep = smooth((t[:,0]-.53)/.42)
        values = np.maximum(-12.,values) if attr!="Masse" else values
        src[:n] = src[:n]*keep+values*(1-keep)
        data.foreach_set("value",src.astype('f'))
    m.update()


for name,settings in paths.items():
    replace(name,*settings)
# La pointe intérieure de Carre_01 entrait dans le crâne dans H.
for j,p in enumerate(sc.objects["Carre_01"].data.vertices):
    p.co.x += .0038*smooth((j//12-21)/5)
bpy.context.view_layer.update()
o = sc.objects["Raie"]
o.shape_key_add(name="Repos")
key = o.shape_key_add(name="Soulever")
for i,p in enumerate(key.data):
    p.co.z += .045*smooth((i//12)/31)
    p.co.x -= .021*smooth((i//12)/31)
bpy.data.texts.new("00 • Étude I").write(
    "Les dix petits pans de H ont été retirés. Raie est le nom historique de la longue mèche de frange.\n"
    "Sa clé Soulever permet de la suivre jusqu’à la pointe. La raie elle-même est un intervalle.\n"
    "Les textes précédents documentent les états antérieurs. Utiliser les vues 1 à 9, F12 sous Cycles.\n"
)
bpy.context.preferences.filepaths.save_version = 0
bpy.ops.wm.save_as_mainfile(filepath=str(out/"Mira-Coiffure-I.blend"),compress=True)
