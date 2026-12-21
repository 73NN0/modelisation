import bpy,bmesh,pickle,math,sys,numpy as np,cv2
from mathutils import Vector as Vec
M=pickle.load(open('mira.pkl','rb'))
def h(c):return tuple((int(c[i:i+2],16)/255)**2.2 for i in(0,2,4))
# ombre, base, clair, reflet, seuil reflet (None = sans)
PAL=dict(tissu=('0f0f16','1c1c25','2c2c38','7d7d90',.99),calotte=('040b0c','0b1919','102423',None,None),visage=('3fae93','74d9b4','8de6c6',None,None),oreille=('74d9b4','74d9b4','74d9b4',None,None),peau=('3fae93','74d9b4','8de6c6','e9fff6',.985),noir=('0c0c12','1c1c25','2c2c38','7d7d90',.985),plaque=('12131d','282b3c','474c66','a9b0cc',.95),botte=('08080c','1a1a20','2c2c35','8d8796',.982),
 rouge=('a3131c','d81f27','ee3b36',None,None),**{'or':('9a5a18','e0a12c','ffcf5a','fff6c8',.93)},cuir=('24140f','49302a','60423a',None,None),cuir_c=('301c16','5a3c33','745046',None,None),goutte=('2bb596','74e6cb','a9f6e2','ffffff',.95),cheveux=('060f10','152a2a','1f3f3d','f4fffc',.968))
TIP=('38cdb0','62f3d4','baffef')
FLAT=dict(meche_c='6ff0d6',peau_f='1f7564',cuir_f='2a1812',levre='3da48c',blanc_p='d8fbef',blanc='f3efe9',blanc_o='8fa59c',iris_bord='43190a',iris_h='a85c12',iris_b='fad64e',iris_c='ffd552',pupille='1c0c0a',trait='0a1417',trait_b='17413c',peau_o='41a98f')
def setup(res):
    bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;S.render.engine='CYCLES';S.cycles.device='CPU';S.cycles.use_denoising=False;S.cycles.max_bounces=128;S.cycles.transparent_max_bounces=128;S.view_settings.view_transform='Standard'
    S.render.resolution_x,S.render.resolution_y=res;W=bpy.data.worlds.new('w');S.world=W;W.use_nodes=True;S.render.film_transparent=True;return S
class G:
    def __init__(s,m):m.use_nodes=True;s.t=m.node_tree;s.t.nodes.clear()
    def n(s,k,**a):
        x=s.t.nodes.new(k)
        for q,v in a.items():setattr(x,q,v)
        return x
    def l(s,a,b):s.t.links.new(a,b)
def ramp(g,fac,stops):
    r=g.n('ShaderNodeValToRGB');r.color_ramp.interpolation='CONSTANT';e=r.color_ramp.elements;e[0].position=0;e[0].color=(*stops[0][1],1);e[1].position=stops[1][0];e[1].color=(*stops[1][1],1)
    for p,c in stops[2:]:x=e.new(p);x.color=(*c,1)
    g.l(fac,r.inputs[0]);return r.outputs[0]
def mats(L,shade):
    D={}
    for k,c in FLAT.items():
        m=bpy.data.materials.new(k);g=G(m);e=g.n('ShaderNodeEmission');e.inputs[0].default_value=(*h(c),1);o=g.n('ShaderNodeOutputMaterial');g.l(e.outputs[0],o.inputs[0]);D[k]=m
    for k,(a,b,c,r,th) in PAL.items():
        m=bpy.data.materials.new(k);g=G(m);geo=g.n('ShaderNodeNewGeometry')
        def dot(v):
            if k=='visage':
                a=g.n('ShaderNodeVectorMath',operation='SUBTRACT');g.l(geo.outputs['Position'],a.inputs[0]);a.inputs[1].default_value=(0,.02,1.595)
                b=g.n('ShaderNodeVectorMath',operation='MULTIPLY');g.l(a.outputs[0],b.inputs[0]);b.inputs[1].default_value=(.8,1.1,.35)
                c0=g.n('ShaderNodeVectorMath',operation='NORMALIZE');g.l(b.outputs[0],c0.inputs[0]);at_=g.n('ShaderNodeAttribute',attribute_name='tip');mx_=g.n('ShaderNodeMix',data_type='VECTOR');mx_.inputs[0].default_value=0;g.l(c0.outputs[0],mx_.inputs[4])
                c_=g.n('ShaderNodeVectorMath',operation='NORMALIZE');g.l(mx_.outputs[1],c_.inputs[0]);d=g.n('ShaderNodeVectorMath',operation='DOT_PRODUCT');g.l(c_.outputs[0],d.inputs[0]);d.inputs[1].default_value=v
                mf=g.n('ShaderNodeMix',data_type='FLOAT');g.l(at_.outputs['Fac'],mf.inputs[0]);g.l(d.outputs['Value'],mf.inputs[2]);mf.inputs[3].default_value=.3 # cou : ton de base constant, l'ombre est peinte
                q=g.n('ShaderNodeMath',operation='MULTIPLY_ADD');q.inputs[1].default_value=.5;q.inputs[2].default_value=.5;g.l(mf.outputs[0],q.inputs[0]);return q.outputs[0]
            d=g.n('ShaderNodeVectorMath',operation='DOT_PRODUCT');g.l(geo.outputs['Normal'],d.inputs[0]);
            if v is None:g.l(geo.outputs['Incoming'],d.inputs[1])
            else:d.inputs[1].default_value=v
            q=g.n('ShaderNodeMath',operation='MULTIPLY_ADD');q.inputs[1].default_value=.5;q.inputs[2].default_value=.5;g.l(d.outputs['Value'],q.inputs[0]);return q.outputs[0]
        f=dot(L)
        def tones(A):
            A=[h(x) for x in A];return ramp(g,f,[(0,A[0]),(.5+.5*(-.02),A[0] if shade else A[1]),(.5+.5*.80,A[0] if shade else A[2])])
        col=tones((a,b,c))
        def mix(fa,x,y):
            q=g.n('ShaderNodeMix',data_type='RGBA');g.l(fa,q.inputs[0]);g.l(x,q.inputs[6]);
            if isinstance(y,tuple):q.inputs[7].default_value=(*y,1)
            else:g.l(y,q.inputs[7])
            return q.outputs[2]
        if k=='cheveux':
            at=g.n('ShaderNodeAttribute',attribute_name='tip');col=mix(at.outputs['Fac'],col,tones(TIP))
        if r and not shade:
            H_=g.n('ShaderNodeVectorMath',operation='ADD');g.l(geo.outputs['Incoming'],H_.inputs[0]);H_.inputs[1].default_value=L
            nn=g.n('ShaderNodeVectorMath',operation='NORMALIZE');g.l(H_.outputs[0],nn.inputs[0]);d=g.n('ShaderNodeVectorMath',operation='DOT_PRODUCT')
            def plat(sock,z):
                a=g.n('ShaderNodeVectorMath',operation='MULTIPLY');a.inputs[1].default_value=(1,1,z);g.l(sock,a.inputs[0]);b=g.n('ShaderNodeVectorMath',operation='NORMALIZE');g.l(a.outputs[0],b.inputs[0]);return b.outputs[0]
            z={'botte':.12,'peau':1}.get(k,1);g.l(plat(geo.outputs['Normal'],z),d.inputs[0]);g.l(plat(nn.outputs[0],z),d.inputs[1])
            gt=g.n('ShaderNodeMath',operation='GREATER_THAN');gt.inputs[1].default_value=th;g.l(d.outputs['Value'],gt.inputs[0]);col=mix(gt.outputs[0],col,h(r))
        e=g.n('ShaderNodeEmission');g.l(col,e.inputs[0]);o=g.n('ShaderNodeOutputMaterial');fin=e.outputs[0]
        if k in('cheveux','goutte'): # gel : coeur transparent, bord dense
            t_=g.n('ShaderNodeBsdfTransparent');mx=g.n('ShaderNodeMixShader');dt=g.n('ShaderNodeVectorMath',operation='DOT_PRODUCT');g.l(geo.outputs['Normal'],dt.inputs[0]);g.l(geo.outputs['Incoming'],dt.inputs[1]);ab=g.n('ShaderNodeMath',operation='ABSOLUTE');g.l(dt.outputs['Value'],ab.inputs[0]);ml_=g.n('ShaderNodeMath',operation='MULTIPLY');g.l(ab.outputs[0],ml_.inputs[0]);ml_.inputs[1].default_value=.42
            if k=='cheveux':m2=g.n('ShaderNodeMath',operation='MULTIPLY');g.l(ml_.outputs[0],m2.inputs[0]);g.l(at.outputs['Fac'],m2.inputs[1]);fa=m2.outputs[0]
            else:fa=ml_.outputs[0]
            g.l(fa,mx.inputs[0]);g.l(fin,mx.inputs[1]);g.l(t_.outputs[0],mx.inputs[2]);fin=mx.outputs[0]
        g.l(fin,o.inputs[0]);D[k]=m
    m=bpy.data.materials.new('contour');g=G(m);geo=g.n('ShaderNodeNewGeometry');e=g.n('ShaderNodeEmission');e.inputs[0].default_value=(.004,.008,.01,1);t=g.n('ShaderNodeBsdfTransparent');x=g.n('ShaderNodeMixShader');g.l(geo.outputs['Backfacing'],x.inputs[0]);g.l(e.outputs[0],x.inputs[1]);g.l(t.outputs[0],x.inputs[2])
    lp=g.n('ShaderNodeLightPath');y=g.n('ShaderNodeMixShader');g.l(lp.outputs['Is Camera Ray'],y.inputs[0]);g.l(t.outputs[0],y.inputs[1]);g.l(x.outputs[0],y.inputs[2]);o=g.n('ShaderNodeOutputMaterial');g.l(y.outputs[0],o.inputs[0]);D['contour']=m
    m=bpy.data.materials.new('masque');g=G(m);d=g.n('ShaderNodeBsdfDiffuse');d.inputs[0].default_value=(1,1,1,1);o=g.n('ShaderNodeOutputMaterial');g.l(d.outputs[0],o.inputs[0]);D['masque']=m
    return D
def fixn(me,nappe=False):
    """normales vers l'exterieur ; recalc_face_normals se trompe sur les maillages ouverts"""
    bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.faces.ensure_lookup_table()
    todo=set(bm.faces)
    while todo:
        q=[todo.pop()];ile=list(q)
        while q:
            for e in q.pop().edges:
                for f in e.link_faces:
                    if f in todo:todo.remove(f);q.append(f);ile.append(f)
        c=sum((f.calc_center_median() for f in ile),Vec())/len(ile)
        def ref(p):return Vec((p.x,p.y-.01,0)) if nappe else p-c
        if sum(f.calc_area()*f.normal.dot(ref(f.calc_center_median())) for f in ile)<0:bmesh.ops.reverse_faces(bm,faces=ile)
    bm.to_mesh(me);bm.free()
NAPPES={'Lisere','Sillon','Oeillet','Pli aine','Pli fessier','Reflet fesse','Bande or','Culotte','Bande dos','Ceinture','Attache culotte','Coque','Tassette','Cape','Pan','Genouillere','Ceinture','Nombril','Ventre','Cotes','Reflet ventre','Reflet cuisse'}
OPEN={'Doublure','Culotte','Bande dos','Ceinture','Attache culotte'}
def scene(D,mode,ligne=.0034,only=None):
    S=bpy.context.scene
    for k,(v,f,mat,sm,tip,line) in M.items():
        if only and not only(k):continue
        b=k.split('.')[0]
        me=bpy.data.meshes.new(k);me.from_pydata([tuple(p) for p in v],[],f);me.update()
        if b not in('Doublure',):fixn(me,b in NAPPES)
        for p in me.polygons:p.use_smooth=sm
        if tip is not None:
            a=me.attributes.new('tip','FLOAT','POINT');a.data.foreach_set('value',tip.astype('f'))
        o=bpy.data.objects.new(k,me);S.collection.objects.link(o)
        flat=mat in FLAT
        me.materials.append(D['masque'] if mode=='masque' and not flat else D[mat])
        if mat in('visage','goutte') and mode=='masque':o.visible_shadow=False
        if mat in('visage','tissu') and mode=='masque':me.materials[0]=D['blanc'];o.visible_diffuse=False;D['blanc'].cycles.emission_sampling='NONE'
        if flat and mode=='masque':o.hide_render=True
        if line and not flat and mode!='masque':
            me.materials.append(D['contour']);q=o.modifiers.new('contour','SOLIDIFY');q.thickness=ligne*line;q.offset=1;q.use_flip_normals=True;q.material_offset=1;q.use_rim=False;q.use_quality_normals=True
def cam(az,target,scale,el=0):
    S=bpy.context.scene;c=bpy.data.objects.new('c',bpy.data.cameras.new('c'));S.collection.objects.link(c);S.camera=c;c.data.type='ORTHO';c.data.ortho_scale=scale
    a,e=math.radians(az),math.radians(el);t=Vec(target);c.location=t+5*Vec((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)));c.rotation_euler=(t-c.location).to_track_quat('-Z','Y').to_euler()
def shoot(name,az,target,scale,res,el=0,smp=24,ligne=.0034,bg=(222,240,253)):
    a=math.radians(az-32 if az>=0 else az+32);L=np.array((math.sin(a)*.72,-math.cos(a)*.72,.72));L/=np.linalg.norm(L);im={}
    for mode in('beau','ombre','masque'):
        S=setup(res);D=mats(tuple(L),mode=='ombre');scene(D,mode,ligne);cam(az,target,scale,el);S.cycles.samples=smp
        if mode=='masque':
            l=bpy.data.objects.new('s',bpy.data.lights.new('s','SUN'));l.data.energy=3;l.data.angle=0;l.rotation_euler=Vec(-L).to_track_quat('-Z','Y').to_euler();S.collection.objects.link(l);S.cycles.max_bounces=0;S.world.node_tree.nodes['Background'].inputs[0].default_value=(0,0,0,1)
        S.render.filepath=__import__('os').getcwd()+f'/_{mode}.png';bpy.ops.render.render(write_still=True);im[mode]=cv2.imread(S.render.filepath,-1).astype(np.float32)
    lit=np.clip((im['masque'][...,:1]-12)/25,0,1);c=im['beau'][...,:3]*lit+im['ombre'][...,:3]*(1-lit);al=im['beau'][...,3:]/255;o=c*al+np.array(bg,np.float32)*(1-al);cv2.imwrite(name+'.png',o.astype(np.uint8));return o.astype(np.uint8)

def gris(name,az,target,scale,res,el=0,smp=24,sans=()):
    """comme l'affichage solide de Blender : aucune couleur, aucun contour"""
    S=setup(res)
    m=bpy.data.materials.new('gris');G(m);g=G(m);d=g.n('ShaderNodeBsdfDiffuse');d.inputs[0].default_value=(.55,.55,.55,1);o=g.n('ShaderNodeOutputMaterial');g.l(d.outputs[0],o.inputs[0])
    for k,(v,f,mat,sm_,tip,line) in M.items():
        b=k.split('.')[0]
        if b in sans or mat in('blanc_p','peau_o','peau_f'):continue
        me=bpy.data.meshes.new(k);me.from_pydata([tuple(p) for p in v],[],f);me.update();fixn(me,b in NAPPES)
        for p in me.polygons:p.use_smooth=sm_
        me.materials.append(m);S.collection.objects.link(bpy.data.objects.new(k,me))
    cam(az,target,scale,el);S.cycles.max_bounces=1;S.world.node_tree.nodes['Background'].inputs[0].default_value=(.35,.36,.38,1)
    a=math.radians(az-40);L=Vec((math.sin(a)*.6,-math.cos(a)*.6,.5 if el>=0 else -.2));l=bpy.data.objects.new('s',bpy.data.lights.new('s','SUN'));l.data.energy=3.2;l.data.use_shadow=False;l.rotation_euler=(-L).to_track_quat('-Z','Y').to_euler();S.collection.objects.link(l)
    S.cycles.samples=smp;S.render.film_transparent=False;S.render.filepath=__import__('os').getcwd()+f'/{name}.png';bpy.ops.render.render(write_still=True);return cv2.imread(S.render.filepath)[...,:3]
