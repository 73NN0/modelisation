"""Depuis J. Coordonnées des guides en millimètres, orientation par normale de tête."""
import bpy,sys,numpy as np
from mathutils import Vector
from math import *
from pathlib import Path
sc=bpy.context.scene
sc.frame_set(2)
out=Path(sys.argv[sys.argv.index('--')+1]).resolve()

def smooth(t):
    t=min(1.,max(0.,t))
    return t*t*(3.-2.*t)

# Lever les pointes derrière l'oreille et les rabattre vers le visage.
# Au dos, créer des fins de longueur variée plutôt qu'un rideau.
correction={
 4:(-2,-14,-8,6),5:(-8,-24,14,9),6:(3,-25,7,8),7:(7,-12,12,8),
 8:(14,-3,-5,9),9:(-8,-2,7,6),10:(-14,0,-12,8),11:(-2,-12,12,9),
 12:(-9,-14,0,9),13:(-1,-9,10,6),14:(-6,-3,4,5)}
for a,(dx,dy,dz,bow) in correction.items():
    o=sc.objects['Carre_%02d'%a];m=o.data
    p=np.array([v.co[:] for v in m.vertices])*1000
    assert len(p)==373
    d=np.zeros_like(p)
    for k in range(31):
        f=smooth((k-18)/13)
        g=smooth((k-11)/13)
        row=slice(k*12,k*12+12)
        c=p[row].mean(0)
        radial=c.copy();radial[2]=0
        radial/=np.linalg.norm(radial)
        d[row]=np.array([dx,dy,dz])*f*f+bow*g*(1-f*f)*radial
        d[row]-=(p[row]-c)*(.26*f if a not in (8,10) else .18*f)
    d[-1]=[dx,dy,dz]
    for b in [k.data for k in m.shape_keys.key_blocks if k.name!='Retour I']+[m.vertices]:
        for v,delta in zip(b,d):v.co+=Vector(delta*.001)
    m.update()

col=bpy.data.collections.new("08    Cheveux tirés et pointes libres")
sc.collection.children.link(col)
def guide(name,rows,axis=None,feed=False):
    a=np.array(rows,float)
    b=np.vstack([2*a[0]-a[1],a,2*a[-1]-a[-2]])
    def f(t):
        i=min(int(t),len(a)-2);t-=i
        p,q,r,s=b[i:i+4]
        return q+.5*t*((r-p)+t*((2*p-5*q+4*r-s)+t*(-p+3*q-3*r+s)))
    def unit(v):return v/np.linalg.norm(v)
    v=[];faces=[]
    M=16
    for i,t in enumerate(np.linspace(0,len(a)-1,37)):
        r=f(t);c=r[:3]
        tangent=unit(f(t+.0001)[:3]-f(t-.0001)[:3])
        radial=unit((c-[0,-14,1610])/[1,1.08,1.35]) if axis is None else unit(np.array(axis))
        W=unit(np.cross(tangent,radial))
        N=unit(np.cross(W,tangent))
        for j in range(M):
            z=j*2*pi/M;u=cos(z)
            p=c+W*r[3]*u+N*(r[4]*sin(z)-r[5]*u*u)
            v.append(tuple(p*.001))
            if i:
                k=(i-1)*M+j;l=(i-1)*M+(j+1)%M
                faces.append((k,k+M,l+M,l))
    v.append(tuple(a[-1,:3]*.001+unit(a[-1,:3]-a[-2,:3])*(.00035 if feed else .0012)))
    for j in range(M):
        faces.append((36*M+j,len(v)-1,36*M+(j+1)%M))
    faces.append(tuple(range(M)))
    me=bpy.data.meshes.new(name);me.from_pydata(v,[],faces);me.update()
    import bmesh
    bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(me);bm.free()
    o=bpy.data.objects.new(name,me);col.objects.link(o)
    o['Rôle']='Rassemblée sous le lien' if feed else 'Pointe du carré'
    o.color=(.055,.44,.38,1)
    return o

# La demi-queue part de bandes différentes du sommet. Les racines se perdent dans la masse.
# Longues sections étalées sur le sommet, resserrées dans l'anneau.
guide('Reprise • avant',[
(21,-73,1741,14,2,3),(37,-59,1749,17,3,4),
(49,-33,1752,17,3,5),(54,-5,1750,18,4,4),(54,20,1749,13,4,3),
(53,31,1750,10,3,2),(53,40,1751,6,2,1)],feed=True)
guide('Reprise • tempe',[
(43,-73,1723,10,2,2),(61,-53,1737,16,3,5),(73,-22,1738,19,4,6),
(76,6,1739,16,4,5),(70,24,1743,13,4,4),(62,36,1746,9,3,2),
(59,42,1749,6,2,1)],feed=True)
guide('Reprise • côté',[
(78,-56,1696,13,2,3),(91,-29,1710,17,3,5),(96,0,1714,19,4,6),
(93,20,1716,17,4,5),(84,37,1723,14,4,3),(68,41,1736,10,3,2),
(59,43,1744,6,2,1)],feed=True)
guide('Reprise • couronne',[
(-68,-17,1733,16,2,3),(-38,6,1752,22,3,6),(-8,23,1756,21,4,5),
(13,31,1755,18,4,5),(33,38,1752,15,4,4),(46,42,1751,8,3,2),
(52,43,1751,5,2,1)],feed=True)
guide('Reprise • arrière',[
(-47,75,1705,14,3,2),(-17,68,1730,21,4,6),(10,67,1738,19,4,5),
(30,61,1741,17,4,4),(44,54,1741,12,3,3),(50,47,1744,7,3,1),(54,43,1749,4,2,1)],feed=True)
# Longueurs sous le pan et retours indépendants du carré.
guide('Échappée • oreille',[(92,28,1658,12,4,2),(106,43,1638,16,5,4),(108,52,1615,15,4,4),(102,47,1590,10,3,3),(92,31,1571,4,1.7,1),(84,19,1564,.45,.28,.05)],(1,.17,0))
guide('Échappée • nuque',[(65,68,1648,14,4,3),(87,87,1621,19,5,5),(88,89,1593,15,4,4),(77,77,1565,10,4,3),(62,53,1546,4,1.5,1),(58,45,1537,.5,.3,.05)],(.93,.38,0))
guide('Échappée • revers',[(54,75,1670,12,4,2),(69,91,1643,14,4,4),(73,106,1618,13,4,3),(69,113,1593,9,3,3),(60,103,1580,5,2,1.4),(47,84,1567,.35,.2,.1)],(1,.25,0))
guide('Échappée • centre',[(14,89,1627,13,3,3),(13,100,1591,19,4,3),(3,92,1557,14,4,3),(-5,77,1539,9,3,2),(-5,70,1522,2,1,.6),(-3,68,1516,.5,.3,.2)],(0,1,0))
guide('Échappée • contrejour',[(-71,73,1653,12,4,2),(-90,88,1623,14,4,4),(-88,97,1592,14,4,3),(-78,86,1567,9,3,3),(-60,57,1545,3,1.5,1),(-53,49,1532,.45,.3,.1)],(-1,.37,0))
# Deux retours vers la nuque et une pointe qui dégage le bord derrière l’oreille.
guide('Échappée • arc',[(58,75,1674,11,2,2),(60,101,1638,17,4,5),(54,114,1604,20,5,6),(44,109,1580,17,4,4),(25,95,1554,10,3,3),(15,86,1536,4,2,1.3),(14,80,1528,.3,.2,.1)],(.28,1,0))
guide('Échappée • croisée',[(-40,84,1688,11,3,3),(-53,100,1653,19,4,5),(-52,113,1617,21,5,6),(-42,117,1584,18,4,4),(-26,103,1560,13,4,3),(-16,88,1541,6,2,1.4),(-16,78,1523,.4,.2,.1)],(-.38,1,0))
guide('Échappée • ourlet',[(85,37,1680,8,2,3),(100,63,1657,11,3,4),(104,76,1628,13,4,4),(101,76,1603,11,3,3),(93,61,1578,8,3,2),(89,46,1560,4,1.5,1.4),(84,43,1550,.45,.2,.1)],(1,.4,0))
bpy.context.view_layer.update()
bpy.ops.wm.save_as_mainfile(filepath=str(out),compress=True)
