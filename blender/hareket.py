# Rocketbox hareketlerini asker iskeletine dunya uzayinda aktarir, yatay suruklenmeyi cikarir, tek GLB yazar.
import bpy,os,json,glob
from mathutils import Matrix,Vector
K=os.path.expanduser('~/Desktop/apps/fear-oyun'); A=K+'/kaynak/rocketbox/Assets/'
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; S.render.fps=30
def imp(f):
    o=set(bpy.data.objects); bpy.ops.import_scene.fbx(filepath=f); n=[x for x in bpy.data.objects if x not in o]
    return next(x for x in n if x.type=='ARMATURE'),n
ch,cn=imp(A+'Avatars/Professions/Military_Male_01/Export/Military_Male_01.fbx'); ch.animation_data_clear()
for o in cn:
    if o is not ch: bpy.data.objects.remove(o)
ch.name='Iskelet'; ch.data.name='Iskelet'
bpy.ops.object.select_all(action='DESELECT'); ch.select_set(True); bpy.context.view_layer.objects.active=ch; bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
B=[b.name for b in ch.data.bones if not any(k in b.name for k in ('Eye','Lip','Mouth','Masseter','Caninus','Cheek','Tongue','Nose','Jaw'))]
order=[b for b in B]; rest={b.name:b.matrix_local.copy() for b in ch.data.bones}; par={b.name:(b.parent.name if b.parent else None) for b in ch.data.bones}
for p in ch.pose.bones: p.rotation_mode='QUATERNION'
info={}; done=[]
for f in sorted(glob.glob(A+'Animations/*/m_*.fbx')):
    nm=os.path.basename(f).split('.')[0][2:]; src,new=imp(f)
    acts=[a for a in bpy.data.actions if a not in done]; end=int(max(a.frame_range[1] for a in acts)); loop=not nm.endswith(('_in','_out','_start','_stop','stand_up_chair_01'))
    W=ch.matrix_world.inverted(); raw=[]
    for fr in range(1,end+1):
        S.frame_set(fr); M=W@src.matrix_world; raw.append({b:M@src.pose.bones[b].matrix for b in B if b in src.pose.bones})
    p0=raw[0]['Bip01 Pelvis'].translation.copy(); p1=raw[-1]['Bip01 Pelvis'].translation.copy(); n=len(raw)
    s=(ch.matrix_world.to_3x3()@(p1-p0)); dur=(n-1)/30; info[nm]={'sure':dur,'hiz':[round(s.x/dur,3),round(s.y/dur,3)],'yukseklik':round((ch.matrix_world@p0).z,3)}
    up=(W.to_3x3()@Vector((0,0,1))).normalized()
    act=bpy.data.actions.new(nm); ch.animation_data_create().action=act
    if hasattr(act,'slots') and len(act.slots)==0: ch.animation_data.action_slot=act.slots.new('OBJECT','Iskelet')
    base=rest['Bip01 Pelvis'].translation
    for i,fm in enumerate(raw):
        P={}
        for b in order:
            if b not in fm: P[b]=(P[par[b]]@rest[par[b]].inverted()@rest[b]) if par[b] in P else rest[b]; continue
            R=fm[b].to_quaternion().to_matrix().to_4x4()
            if b=='Bip01 Pelvis':
                q=fm[b].translation-(p1-p0)*(i/(n-1)) if loop else fm[b].translation.copy()
                if not loop: d=q-p0; q=p0+up*d.dot(up)
                d=q-p0; t=base+(d-up*d.dot(up)); t+=up*(q.dot(up)-t.dot(up))
            else:
                q=par[b]; t=(P[q]@rest[q].inverted()@rest[b]).translation
            P[b]=Matrix.Translation(t)@R
            pb=ch.pose.bones[b]; q=par[b]
            L=(rest[q].inverted()@rest[b]).inverted()@(P[q].inverted()@P[b]) if q else rest[b].inverted()@P[b]
            r=L.to_quaternion()
            if i and pb.rotation_quaternion.dot(r)<0: r.negate()
            pb.rotation_quaternion=r; pb.keyframe_insert('rotation_quaternion',frame=i)
            if b=='Bip01 Pelvis': pb.location=L.translation; pb.keyframe_insert('location',frame=i)
    act.use_fake_user=True; done.append(act)
    for o in new: bpy.data.objects.remove(o)
    for a in acts: bpy.data.actions.remove(a)
    print('HAREKET',nm,info[nm],flush=True)
ch.animation_data.action=None
for a in done:
    t=ch.animation_data.nla_tracks.new(); t.name=a.name; t.strips.new(a.name,0,a)
bpy.ops.object.select_all(action='DESELECT'); ch.select_set(True)
bpy.ops.export_scene.gltf(filepath=K+'/oyun/karakter/hareket.glb',use_selection=True,export_animation_mode='NLA_TRACKS',export_force_sampling=False,export_optimize_animation_size=False)
json.dump(info,open(K+'/oyun/karakter/hareket.json','w'),indent=1); print('BITTI',os.path.getsize(K+'/oyun/karakter/hareket.glb'))
