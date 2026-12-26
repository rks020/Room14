# yakin goruntu: blender -b -P yakin.py -- glb cikti yaw pitch uzaklik merkezx,y,z genislik yukseklik lens
import bpy,sys,os,math; from mathutils import Vector; sys.path.insert(0,os.path.expanduser('~/Desktop/apps/fear-oyun/blender/mob')); A=sys.argv[sys.argv.index('--')+1:]; import arac
src=open(arac.KOK+'/blender/mob/yap.py').read(); i=src.index('R=dict('); j=src.index('os.makedirs'); exec(src[i:j])
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=A[0]); S=bpy.context.scene
for o in list(S.objects):
    if o.name.startswith('kol'): bpy.data.objects.remove(o)
for m in bpy.data.materials:
    if m.name in R or not any(n.type=='TEX_IMAGE' for n in (m.node_tree.nodes if m.node_tree else [])): mat(m)
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.32,.35,.4,1); w.node_tree.nodes['Background'].inputs[1].default_value=.6
for r,e in(((.9,.1,.6),3),((1.1,-.1,-2.2),1.2),((1.2,0,.2),1)): l=bpy.data.lights.new('l','SUN'); l.energy=e; o=bpy.data.objects.new('l',l); o.rotation_euler=r; S.collection.objects.link(o)
c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); S.collection.objects.link(o); S.camera=o; c.lens=float(A[8]) if len(A)>8 else 50; c.clip_start=.005; y,p=math.radians(float(A[2])),math.radians(float(A[3])); C=Vector([float(q) for q in A[5].split(',')]); d=Vector((math.sin(y)*math.cos(p),-math.cos(y)*math.cos(p),math.sin(p))); o.location=C+d*float(A[4]); o.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler()
S.render.engine='BLENDER_EEVEE'; S.render.resolution_x=int(A[6]); S.render.resolution_y=int(A[7]); S.view_settings.view_transform='AgX'; S.render.filepath=A[1]; bpy.ops.render.render(write_still=True)
