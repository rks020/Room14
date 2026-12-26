# blender -b -P goz.py -- glb cikti olcek kx,ky,kz kare,kare,... [genislik]  : oyuncunun gozunden kareler
import bpy,sys,math; from mathutils import Vector
A=sys.argv[sys.argv.index('--')+1:]; bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; S.render.fps=30; bpy.ops.import_scene.gltf(filepath=A[0]); s=float(A[2]); k=[float(q) for q in A[3].split(',')]; W=int(A[5]) if len(A)>5 else 480
for o in S.objects:
    if 'Ico' in o.name: o.hide_render=True
w=bpy.data.worlds.new('w'); S.world=w; cd=bpy.data.cameras.new('c'); c=bpy.data.objects.new('c',cd); S.collection.objects.link(c); S.camera=c; cd.clip_start=.02/s; cd.clip_end=5/s; cd.sensor_fit='VERTICAL'; cd.angle=math.radians(float(A[6]) if len(A)>6 else 55); c.location=(k[0]/s,-k[2]/s,-k[1]/s); c.rotation_euler=(Vector((0,-1,0))).to_track_quat('-Z','Y').to_euler()
S.render.engine='BLENDER_WORKBENCH'; S.display.shading.color_type='TEXTURE'; S.display.shading.light='STUDIO'; S.display.shading.studio_light='Default' if False else S.display.shading.studio_light; S.render.resolution_x=W; S.render.resolution_y=W*5//8; S.view_settings.exposure=.8
S.render.use_stamp=True
for a in ('date','time','render_time','camera','scene','filename'): setattr(S.render,'use_stamp_'+a,False)
S.render.use_stamp_frame=True; S.render.stamp_font_size=W//26
for i,f in enumerate(A[4].split(',')): S.frame_set(int(f)); S.render.filepath=f'{A[1]}_{i:03d}.png'; bpy.ops.render.render(write_still=True)
