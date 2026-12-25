# 4. askerin kollarini ayirir: birinci sahis kollari
import bpy,os,bmesh
K=os.path.expanduser('~/Desktop/apps/fear-oyun'); bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=K+'/oyun/karakter/asker4.glb')
arm=next(o for o in bpy.data.objects if o.type=='ARMATURE'); me=next(o for o in bpy.data.objects if o.type=='MESH' and len(o.data.vertices)>1000)
g={v.index for v in me.vertex_groups if any(k in v.name for k in ('UpperArm','Forearm','Hand','Finger'))}
bm=bmesh.new(); bm.from_mesh(me.data); dl=bm.verts.layers.deform.active; body=next(i for i,m in enumerate(me.data.materials) if 'body' in m.name)
kill=[f for f in bm.faces if f.material_index!=body or not all(sum(w for i,w in v[dl].items() if i in g)>.6 for v in f.verts)]
bmesh.ops.delete(bm,geom=kill,context='FACES'); 
gi={v.name:v.index for v in me.vertex_groups}
for v in bm.verts: # govdeye bagli agirliklari ust kola aktar: omuzda gerilen ucgen kalmasin
    d=v[dl]; fz=sum(w for i,w in d.items() if i not in g); sg=sum(w for i,w in d.items() if i in g and ' R ' in me.vertex_groups[i].name); so=sum(w for i,w in d.items() if i in g)-sg
    for i in [i for i in d.keys() if i not in g]: del d[i]
    if fz>0: u=gi['Bip01 '+('R' if sg>so else 'L')+' UpperArm']; d[u]=d.get(u,0)+fz
bm.to_mesh(me.data); bm.free(); me.name='Kollar'
while len(me.data.materials)>1:
    i=next(i for i in range(len(me.data.materials)) if 'body' not in me.data.materials[i].name); me.data.materials.pop(index=i)
bpy.ops.object.select_all(action='DESELECT'); arm.select_set(True); me.select_set(True); bpy.ops.export_scene.gltf(filepath=K+'/oyun/karakter/kollar.glb',use_selection=True,export_animations=False,export_image_format='JPEG',export_jpeg_quality=90)
print('KOLLAR',len(me.data.vertices),'kose',[tuple(round(x,2) for x in d) for d in (me.dimensions,)])
for b in ('UpperArm','Forearm','Hand','Finger0','Finger1','Finger11','Finger2'):
    q=arm.data.bones['Bip01 R '+b]; print('KEMIK',b,[round(x,3) for x in arm.matrix_world@q.head_local],[[round(x,2) for x in r] for r in q.matrix_local.to_3x3()])
