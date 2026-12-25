import bpy,os,sys,math,bmesh
from mathutils import Vector,Matrix
n=int(sys.argv[-1]); K=os.path.expanduser('~/Desktop/apps/fear-oyun'); D=f'{K}/blender/doku/a{n}/'
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene
bpy.ops.import_scene.fbx(filepath=f'{K}/kaynak/rocketbox/Assets/Avatars/Professions/Military_Male_0{n}/Export/Military_Male_0{n}.fbx')
arm=next(o for o in bpy.data.objects if o.type=='ARMATURE'); arm.animation_data_clear(); arm.name='Iskelet'; arm.data.name='Iskelet'
for a in list(bpy.data.actions): bpy.data.actions.remove(a)
for p in arm.pose.bones: p.matrix_basis=Matrix()
me=next(o for o in bpy.data.objects if o.type=='MESH'); me.name='Govde'
bpy.ops.object.select_all(action='DESELECT'); arm.select_set(True); me.select_set(True); bpy.context.view_layer.objects.active=arm; bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
def img(f,nc):
    i=bpy.data.images.load(f); i.colorspace_settings.name='Non-Color' if nc else 'sRGB'
    if max(i.size)>1024 and 'body' not in f: i.scale(i.size[0]//2,i.size[1]//2)
    i.pack(); return i
def mat(m,k):
    m.use_nodes=True; t=m.node_tree; t.nodes.clear(); o=t.nodes.new('ShaderNodeOutputMaterial'); b=t.nodes.new('ShaderNodeBsdfPrincipled'); t.links.new(b.outputs[0],o.inputs[0]); b.inputs['Metallic'].default_value=0
    def tx(s,nc): x=t.nodes.new('ShaderNodeTexImage'); x.image=img(D+k+s,nc); return x
    t.links.new(tx('_c.png',0).outputs[0],b.inputs['Base Color']); s=t.nodes.new('ShaderNodeSeparateColor'); t.links.new(tx('_r.png',1).outputs[0],s.inputs[0]); t.links.new(s.outputs[1],b.inputs['Roughness'])
    nm=t.nodes.new('ShaderNodeNormalMap'); t.links.new(tx('_n.png',1).outputs[0],nm.inputs['Color']); t.links.new(nm.outputs[0],b.inputs['Normal'])
def flat(nm,c,r,mt=0,e=None):
    m=bpy.data.materials.new(nm); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=r; b.inputs['Metallic'].default_value=mt
    if e: b.inputs['Emission Color'].default_value=(*e,1); b.inputs['Emission Strength'].default_value=1
    return m
hi=None
for i,m in enumerate(me.data.materials):
    k=m.name.split('.')[0].split('_',1)[1]
    if k.startswith('head'): hi=i
    print('MAT',m.name,k); mat(m,k)
W=me.matrix_world; eye=[arm.matrix_world@arm.data.bones['Bip01 '+s+'Eye'].head_local for s in 'RL']; ec=(eye[0]+eye[1])/2; print('GOZ',ec[:],'mesafe',(eye[0]-eye[1]).length)
# bez maske: bas yuzeyinin bir kopyasi, 2.5 mm disarida, ayni agirliklarla
bm=bmesh.new(); bm.from_mesh(me.data); bm.normal_update(); inv=W.inverted(); sc=1/W.to_scale().x
def inside(f):
    c=W@f.calc_center_median(); return f.material_index==hi and c.z>ec.z-.24 and c.z<ec.z+(.04 if c.y<ec.y+.05 else .09) and not (abs(c.z-ec.z)<.016 and abs(abs(c.x-ec.x)-.032)<.019 and c.y<ec.y+.012)
fs=[f for f in bm.faces if inside(f)]; r=bmesh.ops.duplicate(bm,geom=fs); nf=[g for g in r['geom'] if isinstance(g,bmesh.types.BMFace)]; nv={v for f in nf for v in f.verts}
nn={v:v.normal.copy() for v in nv}
for v in nv:
    c=W@v.co; k=.0025+(.004 if c.y<ec.y+.01 and c.z<ec.z-.02 else 0); v.co+=nn[v].normalized()*k*sc
me.data.materials.append(flat('Maske',(.012,.013,.015),.93)); mi=len(me.data.materials)-1
for f in nf: f.material_index=mi; f.smooth=True
# gozluk: gozlerin onunde kavisli cam ve cerceve, kafa kemigine bagli
me.data.materials.append(flat('Cam',(.05,.022,.006),.05,.35)); ci=len(me.data.materials)-1; me.data.materials.append(flat('Cerceve',(.01,.01,.011),.55)); fi=len(me.data.materials)-1
dl=bm.verts.layers.deform.verify(); hg=me.vertex_groups['Bip01 Head'].index; front=min((W@v.co).y for v in bm.verts if abs((W@v.co).z-ec.z)<.02 and abs((W@v.co).x-ec.x)<.05)
def shell(w,h0,h1,off,th,idx,nx=18,nz=6):
    g=[]
    for j in range(nz+1):
        for i in range(nx+1):
            a=(i/nx*2-1); z=h0+(h1-h0)*j/nz; e=1-.35*abs(a)**4; x=w*a; y=front-off+ .075*(abs(x/.074)**2.1)+.10*((z-(h0+h1)/2)**2)/.03
            nz_=1-(.35 if (abs(a)<.13 and z<(h0+h1)/2) else 0); v=bm.verts.new(inv@Vector((ec.x+x,y,ec.z+z*e*nz_))); v[dl][hg]=1; g.append(v)
    for j in range(nz):
        for i in range(nx):
            q=j*(nx+1)+i; f=bm.faces.new((g[q],g[q+1],g[q+nx+2],g[q+nx+1])); f.material_index=idx; f.smooth=True
shell(.074,-.031,.033,.006,0,fi); shell(.066,-.024,.026,.0095,0,ci)
bm.to_mesh(me.data); bm.free(); me.data.update()
if me.data.has_custom_normals: pass
out=f'{K}/oyun/karakter/asker{n}.glb'; bpy.ops.object.select_all(action='DESELECT'); arm.select_set(True); me.select_set(True)
bpy.ops.export_scene.gltf(filepath=out,use_selection=True,export_animations=False,export_image_format='JPEG',export_jpeg_quality=88); print('YAZILDI',n,round(os.path.getsize(out)/1e6,1),'MB')
# kontrol goruntusu
bpy.ops.import_scene.gltf(filepath=f'{K}/oyun/karakter/hareket.glb'); acts={a.name.split('_Iskelet')[0]:a for a in bpy.data.actions}; print('HAREKETLER',list(acts))
for o in [o for o in bpy.data.objects if o.type=='ARMATURE' and o is not arm]: bpy.data.objects.remove(o)
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.10,.12,.15,1)
for p,e,sz in (((-2,-3,3),180,1.2),((2.5,1.5,2.6),220,.8)):
    l=bpy.data.lights.new('l','AREA'); l.energy=e; l.size=sz; o=bpy.data.objects.new('l',l); S.collection.objects.link(o); o.location=p; o.rotation_euler=(Vector((0,0,1.1))-Vector(p)).to_track_quat('-Z','Y').to_euler()
c=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',c); S.collection.objects.link(co); S.camera=co
S.render.engine='BLENDER_EEVEE'; S.render.resolution_x=480; S.render.resolution_y=640; S.eevee.taa_render_samples=24
def shot(nm,act,fr,pos,tgt,lens):
    arm.animation_data_create(); a=next((v for k,v in acts.items() if k.startswith(act)),None) if act else None; arm.animation_data.action=a
    if a and len(a.slots): arm.animation_data.action_slot=a.slots[0]
    S.frame_set(fr); co.location=pos; co.rotation_euler=(Vector(tgt)-Vector(pos)).to_track_quat('-Z','Y').to_euler(); c.lens=lens; S.render.filepath=f'{K}/blender/kontrol/a{n}_{nm}.png'; bpy.ops.render.render(write_still=True)
shot('yuz',None,0,(.35,-1.1,1.72),(0,0,1.66),75)
shot('kosu','run_neutral',6,(2.2,-2.6,1.4),(0,0,.95),45); shot('comel','crouch_idle',20,(1.8,-2.6,1.2),(0,0,.7),45)
