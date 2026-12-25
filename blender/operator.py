# SWAT operatorunu (jeandiz, CC-BY) Rocketbox iskeletine tasir: oyun/karakter/operator.glb
import bpy,os,re,math,bmesh
from mathutils import Vector,Matrix,Quaternion
K=os.path.expanduser('~/Desktop/apps/fear-oyun'); bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene
bpy.ops.import_scene.fbx(filepath=f'{K}/kaynak/rocketbox/Assets/Avatars/Professions/Military_Male_04/Export/Military_Male_04.fbx')
arm=next(o for o in bpy.data.objects if o.type=='ARMATURE'); arm.animation_data_clear(); arm.name='Iskelet'; arm.data.name='Iskelet'
for a in list(bpy.data.actions): bpy.data.actions.remove(a)
for p in arm.pose.bones: p.matrix_basis=Matrix()
eski=next(o for o in bpy.data.objects if o.type=='MESH'); bpy.ops.object.select_all(action='DESELECT'); arm.select_set(True); eski.select_set(True); bpy.context.view_layer.objects.active=arm; bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
RB={b.name:b.head_local.copy() for b in arm.data.bones}; bpy.data.objects.remove(eski)
E=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=K+'/kaynak/objaverse/glb/9e82fabf.glb'); yeni=[o for o in bpy.data.objects if o not in E]; xa=next(o for o in yeni if o.type=='ARMATURE'); xa.data.pose_position='REST'; bpy.context.view_layer.update()
C=Matrix(((1,0,0,0),(0,0,1,0),(0,-1,0,0),(0,0,0,1))) # dik cevir
kis=lambda n:re.sub(r'_\d+$','',n.split(':')[-1])
XB={kis(b.name):C@(xa.matrix_world@b.head_local) for b in xa.data.bones}
E1={'Hips':'Pelvis','Spine':'Spine','Spine1':'Spine1','Spine2':'Spine2','Neck':'Neck','Head':'Head','HeadTop_End':'Head'}
for s,k in (('Left','L'),('Right','R')):
    E1.update({s+'Shoulder':k+' Clavicle',s+'Arm':k+' UpperArm',s+'ForeArm':k+' Forearm',s+'Hand':k+' Hand',s+'UpLeg':k+' Thigh',s+'Leg':k+' Calf',s+'Foot':k+' Foot',s+'ToeBase':k+' Toe0',s+'Toe_End':k+' Toe0'})
    for f,(n) in enumerate(('Thumb','Index','Middle','Ring','Pinky')):
        for j in range(1,5): E1[f'{s}Hand{n}{j}']=f'{k} Finger{f}'+('' if j==1 else str(min(j,3)-1))
R=lambda n:RB['Bip01 '+E1[n]]
for n in ('Hips','Spine2','Head','LeftArm','LeftForeArm','LeftHand','LeftHandIndex1','LeftUpLeg','LeftLeg','LeftFoot','LeftToeBase'): print('ESLE',n,[round(x,3) for x in XB[n]],[round(x,3) for x in R(n)])
eks=[v for v in E1.values() if 'Bip01 '+v not in RB]; print('EKSIK',eks)
o=lambda B,a,b:(B(a)+B(b))/2; X=lambda n:XB[n]
xs,xl=o(X,'LeftArm','RightArm'),o(X,'LeftUpLeg','RightUpLeg'); rs,rl=o(R,'LeftArm','RightArm'),o(R,'LeftUpLeg','RightUpLeg'); g=(rs.z-rl.z)/(xs.z-xl.z); print('OLCEK',g)
T0=Matrix.Translation((rs+rl)/2)@Matrix.Scale(g,4)@Matrix.Translation(-(xs+xl)/2)
M={n:T0 for n in E1}; ROT={}
def zincir(ad,ata,son): # son: yon verecek cocuk
    d=(X(son)-X(ad)); t=(R(son)-R(ad)); r0=ROT.get(ata,Matrix.Identity(3)); q=(r0@d.normalized()).rotation_difference(t.normalized()).to_matrix()@r0; ROT[ad]=q; k=max(.8,min(1.3,t.length/(d.length*g))); u=d.normalized(); st=Matrix.Identity(3)+(k-1)*Matrix([[u[i]*u[j] for j in range(3)] for i in range(3)]); M[ad]=Matrix.Translation(R(ad))@(q@st).to_4x4()@Matrix.Scale(g,4)@Matrix.Translation(-X(ad)); return k
for s in ('Left','Right'):
    a=[zincir(s+'Arm',None,s+'ForeArm'),zincir(s+'ForeArm',s+'Arm',s+'Hand')]
    # el: orta parmak yonu + avuc duzlemi
    def cer(B):
        y=(B(s+'HandMiddle1')-B(s+'Hand')).normalized(); x=(B(s+'HandIndex1')-B(s+'HandPinky1')); x=(x-y*x.dot(y)).normalized(); return Matrix((x,y,x.cross(y))).transposed()
    q=cer(R)@cer(X).transposed(); ROT[s+'Hand']=q; k=(R(s+'HandMiddle1')-R(s+'Hand')).length/((X(s+'HandMiddle1')-X(s+'Hand')).length*g); k=max(.8,min(1.15,k)); M[s+'Hand']=Matrix.Translation(R(s+'Hand'))@q.to_4x4()@Matrix.Scale(g*k,4)@Matrix.Translation(-X(s+'Hand'))
    for n in ('Thumb','Index','Middle','Ring','Pinky'):
        for j in (1,2,3):
            ad=f'{s}Hand{n}{j}'; at=s+'Hand' if j==1 else f'{s}Hand{n}{j-1}'
            if j<3: zincir(ad,at,f'{s}Hand{n}{j+1}')
            else: ROT[ad]=ROT[at]; M[ad]=Matrix.Translation(R(ad))@ROT[ad].to_4x4()@Matrix.Scale(g,4)@Matrix.Translation(-X(ad))
        M[f'{s}Hand{n}4']=M[f'{s}Hand{n}3']
    a+=[zincir(s+'UpLeg',None,s+'Leg'),zincir(s+'Leg',s+'UpLeg',s+'Foot')]
    d=X(s+'ToeBase')-X(s+'Foot'); t=R(s+'ToeBase')-R(s+'Foot'); q=Quaternion((0,0,1),math.atan2(t.y,t.x)-math.atan2(d.y,d.x)).to_matrix(); M[s+'Foot']=M[s+'ToeBase']=M[s+'Toe_End']=Matrix.Translation(R(s+'Foot'))@q.to_4x4()@Matrix.Scale(g,4)@Matrix.Translation(-X(s+'Foot')); print('UZAMA',s,[round(x,2) for x in a])
AT={'lambert1.003':None}; ORAN={'boots':.40,'helmet':.55,'face':.5,'eyes':.3,'night_vis_goggles':.45,'pouch':.32,'lambert1.003':.5}; par=[]
for me in [o_ for o_ in yeni if o_.type=='MESH']:
    mt=me.data.materials[0].name if me.data.materials else ''
    if mt=='patch' or mt.startswith('material') or mt.startswith('Icos') or not me.vertex_groups or (mt=='lambert1.003' and len(me.data.polygons)>5000): continue
    if not any(m.type=='ARMATURE' for m in me.modifiers): print('ISKELETSIZ',me.name,mt)
    W=C@me.matrix_world; ad={v.index:kis(v.name) for v in me.vertex_groups}; D=me.data; yer=[]; ag=[]
    for v in D.vertices:
        w={}; 
        for x in v.groups:
            n=ad[x.group]
            if x.weight>.002 and n in E1: w[n]=w.get(n,0)+x.weight
        t=sum(w.values())
        if t<=0: w={'Spine2':1}; t=1
        p=W@v.co; q=Vector()
        for n,a in w.items(): q+=(M[n]@p)*(a/t)
        yer.append(q); z={}
        for n,a in w.items(): z['Bip01 '+E1[n]]=z.get('Bip01 '+E1[n],0)+a/t
        ag.append(z)
    me.modifiers.clear(); me.parent=None; me.matrix_world=Matrix.Identity(4); me.animation_data_clear()
    for v,q in zip(D.vertices,yer): v.co=q
    me.vertex_groups.clear(); gr={}
    for i,z in enumerate(ag):
        for n,a in z.items():
            if n not in gr: gr[n]=me.vertex_groups.new(name=n)
            gr[n].add([i],a,'REPLACE')
    if D.has_custom_normals: 
        bpy.context.view_layer.objects.active=me; bpy.ops.object.select_all(action='DESELECT'); me.select_set(True); bpy.ops.mesh.customdata_custom_splitnormals_clear()
    bm=bmesh.new(); bm.from_mesh(D); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.00005); bm.to_mesh(D); bm.free()
    for f in D.polygons: f.use_smooth=True
    if mt in ORAN: m=me.modifiers.new('d','DECIMATE'); m.ratio=ORAN[mt]; bpy.context.view_layer.objects.active=me; bpy.ops.object.modifier_apply(modifier='d')
    par.append(me)
bpy.ops.object.select_all(action='DESELECT')
for o_ in par: o_.select_set(True)
bpy.context.view_layer.objects.active=par[0]; bpy.ops.object.join(); me=bpy.context.object; me.name='Govde'; me.data.name='Govde'
z=min(v.co.z for v in me.data.vertices); print('TABAN',round(z,3),'TEPE',round(max(v.co.z for v in me.data.vertices),3),'YUZ',sum(len(p.vertices)-2 for p in me.data.polygons),[m.name for m in me.data.materials])
for i in bpy.data.images:
    if i.size[0]: print('RES',i.name,i.size[:]); 
    if max(i.size)>1024: i.scale(1024,1024); i.pack()
for ad_ in [o_.name for o_ in bpy.data.objects if o_ is not me and o_ is not arm]: bpy.data.objects.remove(bpy.data.objects[ad_])
for a in list(bpy.data.actions): bpy.data.actions.remove(a)
me.parent=arm; m=me.modifiers.new('Armature','ARMATURE'); m.object=arm
out=K+'/oyun/karakter/operator.glb'; bpy.ops.object.select_all(action='DESELECT'); arm.select_set(True); me.select_set(True); bpy.ops.export_scene.gltf(filepath=out,use_selection=True,export_animations=False,export_image_format='JPEG',export_jpeg_quality=90); print('YAZILDI',os.path.getsize(out)//1000,'KB')
bpy.ops.import_scene.gltf(filepath=f'{K}/oyun/karakter/hareket.glb'); acts={a.name.split('_Iskelet')[0]:a for a in bpy.data.actions}
for o_ in [o_ for o_ in bpy.data.objects if o_.type=='ARMATURE' and o_ is not arm]: bpy.data.objects.remove(o_)
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.2,.22,.25,1)
for p,e in (((-2,-3,3),260),((2.5,1.5,2.6),220)):
    l=bpy.data.lights.new('l','AREA'); l.energy=e; l.size=1; o_=bpy.data.objects.new('l',l); S.collection.objects.link(o_); o_.location=p; o_.rotation_euler=(Vector((0,0,1.1))-Vector(p)).to_track_quat('-Z','Y').to_euler()
c=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',c); S.collection.objects.link(co); S.camera=co; S.render.engine='BLENDER_EEVEE'; S.render.resolution_x=480; S.render.resolution_y=640; S.eevee.taa_render_samples=16
def shot(nm,act,fr,pos,tgt,lens):
    arm.animation_data_create(); a=next((v for k,v in acts.items() if k.startswith(act)),None) if act else None; arm.animation_data.action=a
    if a and len(a.slots): arm.animation_data.action_slot=a.slots[0]
    if not a:
        for p in arm.pose.bones: p.matrix_basis=Matrix()
    S.frame_set(fr); co.location=pos; co.rotation_euler=(Vector(tgt)-Vector(pos)).to_track_quat('-Z','Y').to_euler(); c.lens=lens; S.render.filepath=f'{K}/blender/kontrol/yeni/op_{nm}.png'; bpy.ops.render.render(write_still=True)
shot('tpoz',None,0,(.3,-3.2,1.2),(0,0,1),42); shot('kosu','run_neutral',6,(2.2,-2.6,1.4),(0,0,.95),45); shot('comel','crouch_idle',20,(1.8,-2.6,1.2),(0,0,.7),45); shot('dur','idle_neutral',20,(1.5,-2.9,1.4),(0,0,.95),45)
