# ---- .blend : ouvert de face, cles a 0, l'angle suit la camera
S_=.2258/276;Zt=1.502+(763-645)*S_
tete=bpy.data.objects.new('Regard',None);tete.empty_display_size=.01;tete.location=(0,-.0156,Zt);S.collection.objects.link(tete)
cd=bpy.data.cameras.new('Camera Mira');cd.type='ORTHO';cd.ortho_scale=.34;cd.clip_start=.01;cam_=bpy.data.objects.new('Camera Mira',cd);cam_.location=(0,-.0156-2,Zt);cam_.rotation_euler=(math.pi/2,0,0);S.collection.objects.link(cam_);S.camera=cam_
tete['angle']=0.;tete.id_properties_ui('angle').update(description='Angle horizontal camera/tete, en degres. + = camera a la gauche de Mira. Calcule tout seul')
dr=tete.driver_add('["angle"]').driver;dr.type='SCRIPTED'
for n,o in(('c',cam_),('h',tete)):
    q=dr.variables.new();q.name=n;q.type='TRANSFORMS';q.targets[0].id=o;q.targets[0].transform_type='ROT_Z';q.targets[0].transform_space='WORLD_SPACE'
dr.expression='degrees(atan2(sin(c-h),cos(c-h)))'
def expr(kind,g):
    t=f'(smoothstep(15,38,{g}*a) if {g}*a<38 else max(0,(90-{g}*a)/52))';p=f'clamp(({g}*a-38)/52)'
    return dict(t=t,p=p,l=f'(smoothstep(15,38,{g}*a) if {g}*a<38 else 1)')[kind]
for g,ob in OB.items():
    if not ob.data.shape_keys:continue
    for kb in ob.data.shape_keys.key_blocks[1:]:
        cote_=1 if (kb.name if g=='Tete' else g)[-1]=='G' else -1;kind='p' if kb.name.startswith('profil') else 't' if kb.name.startswith('trois') else 'l'
        if kind=='l':cote_=-cote_
        d_=kb.driver_add('value').driver;d_.type='SCRIPTED';q=d_.variables.new();q.name='a';q.type='SINGLE_PROP';q.targets[0].id=tete;q.targets[0].data_path='["angle"]';d_.expression=expr(kind,cote_)
S.name='Mira V21';S.world.color=(.98,.905,.81);S.render.film_transparent=False;S.render.resolution_x=S.render.resolution_y=1000
S.render.engine='BLENDER_WORKBENCH';vs=0
def solide(sh):
    sh.type='SOLID' if hasattr(sh,'type') else None;sh.light='FLAT';sh.color_type='VERTEX';sh.show_object_outline=True;sh.object_outline_color=(.01,.02,.02);sh.show_specular_highlight=False;sh.background_type='VIEWPORT';sh.background_color=(.98,.905,.81)
solide(S.display.shading)
for sc_ in bpy.data.screens:
    for ar in sc_.areas:
        for sp in ar.spaces:
            if sp.type=='VIEW_3D':
                solide(sp.shading);sp.overlay.show_overlays=False;sp.lock_camera=True;sp.clip_start=.01;r3=sp.region_3d
                if r3:r3.view_perspective='CAMERA';r3.view_camera_zoom=10;r3.view_location=tete.location;r3.view_distance=2.;r3.view_rotation=cam_.rotation_euler.to_quaternion();vs+=1
bpy.data.texts.new('LIRE').write("""Mira V21, tete sans cheveux.
Le fichier s'ouvre dans la vue camera, de face, toutes les cles a 0.
Tourne la vue comme d'habitude : la camera est verrouillee a la vue, donc elle suit, et l'oeil s'adapte.
Si tu quittes la vue camera (pave 0 pour y revenir), l'oeil garde l'angle de la camera.
L'objet Regard affiche l'angle calcule (proprietes personnalisees). Pour tourner la tete elle-meme, tourner aussi Regard en Z.
""")
bpy.context.view_layer.update();print('vues 3D reglees',vs,'ecrans',len(bpy.data.screens))
bpy.ops.wm.save_as_mainfile(filepath=OUT+'Mira-V21.blend',compress=True)
