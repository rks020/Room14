# Rocketbox Medical_Male_01 (MIT) -> oyun/karakter/teknisyen.glb ; iskelet adlari asker modeliyle ayni kalir
import bpy,os
K=os.path.expanduser('~/Desktop/apps/fear-oyun'); A=K+'/kaynak/rocketbox/Assets/Avatars/Professions/Medical_Male_01'
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=A+'/Export/Medical_Male_01.fbx')
for o in bpy.data.objects: print('OB',o.name,o.type,[round(v,3) for v in o.dimensions],[round(v,3) for v in o.scale],[round(v,2) for v in o.rotation_euler],[m.name for m in o.data.materials] if o.type=='MESH' else '')
T=A+'/Textures/m152_'
def im(n,cs):
    i=bpy.data.images.load(T+n+'.tga'); i.colorspace_settings.name=cs; i.scale(1024,1024); return i
for m in bpy.data.materials:
    a=m.name.lower(); p='head' if 'head' in a else 'body' if 'body' in a else 'opacity'; m.use_nodes=True; N=m.node_tree.nodes; Q=m.node_tree.links; N.clear(); b=N.new('ShaderNodeBsdfPrincipled'); o=N.new('ShaderNodeOutputMaterial'); Q.new(b.outputs[0],o.inputs[0]); b.inputs['Roughness'].default_value=.55 if p=='head' else .8
    t=N.new('ShaderNodeTexImage'); t.image=im(p+'_color','sRGB'); Q.new(t.outputs[0],b.inputs['Base Color'])
    if p=='opacity': Q.new(t.outputs[1],b.inputs['Alpha']); m.blend_method='CLIP'
    else: t=N.new('ShaderNodeTexImage'); t.image=im(p+'_normal','Non-Color'); n=N.new('ShaderNodeNormalMap'); Q.new(t.outputs[0],n.inputs['Color']); Q.new(n.outputs[0],b.inputs['Normal'])
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
for a in [o for o in bpy.data.objects if o.type=='ARMATURE']:
    a.animation_data_clear(); a.data.pose_position='REST'
    for b in a.data.bones:
        if b.name in('Bip01 Pelvis','Bip01 L Thigh','Bip01 L UpperArm','Bip01 L Hand','Bip01 Head','Bip01 L Foot'): print('KE',b.name,[round(v,3) for v in a.matrix_world@b.head_local],b.parent and b.parent.name)
bpy.ops.export_scene.gltf(filepath=K+'/oyun/karakter/teknisyen.glb',export_format='GLB',export_animations=False,export_image_format='JPEG',export_jpeg_quality=88)
print('BITTI',os.path.getsize(K+'/oyun/karakter/teknisyen.glb'))
