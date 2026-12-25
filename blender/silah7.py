# silah7: parca hareketi (govdeye gore) + govdenin goze gore hareketi + kareler.  -- uid adim
import bpy,sys,os,math
from mathutils import Vector
u,out,st=sys.argv[-3],sys.argv[-2],int(sys.argv[-1]); K=os.path.expanduser('~/Desktop/apps/fear-oyun'); bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; S.render.fps=30; bpy.ops.import_scene.gltf(filepath=f'{K}/kaynak/objaverse/glb/{u}.glb')
N=int(max(a.frame_range[1] for a in bpy.data.actions)); par=[o for o in S.objects if o.type=='MESH' and 'Object' not in o.name and 'Ico' not in o.name]; b=next(o for o in par if 'base' in o.name); T={}; R={}; G=[]
print('DUGUM',[(o.name,o.parent.name if o.parent else None) for o in par][:3])
for f in range(N+1):
    S.frame_set(f); m=b.matrix_world; G.append((m.translation.copy(),m.to_quaternion()))
    for o in par: q=m.inverted()@o.matrix_world; T.setdefault(o.name,[]).append(q.translation.copy()); R.setdefault(o.name,[]).append(q.to_quaternion())
s=b.matrix_world.to_scale()[0]
print('GOVDE',' '.join(f'{f}:{(G[f][0]-G[0][0]).length:.0f}/{math.degrees(G[f][1].rotation_difference(G[0][1]).angle):.0f}' for f in range(0,N+1,3)))
for k in T:
    if k==b.name: continue
    h=[((T[k][f]-T[k][0]).length*s,math.degrees(R[k][f].rotation_difference(R[k][0]).angle)) for f in range(N+1)]; a=[]
    for f in range(N+1):
        if f==0 or f==N or abs(h[f][0]-h[f-1][0])>.25 or abs(h[f][1]-h[f-1][1])>4: a.append(f'{f}:{h[f][0]:.1f}/{h[f][1]:.0f}')
    print('YOL',k,' '.join(a)[:900])
w=bpy.data.worlds.new('w'); S.world=w; cd=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cd); S.collection.objects.link(co); S.camera=co; cd.clip_start=.5; cd.clip_end=900; cd.lens=24
for o in S.objects:
    if 'Ico' in o.name: o.hide_render=True
S.render.engine='BLENDER_WORKBENCH'; S.display.shading.color_type='TEXTURE'; S.display.shading.light='STUDIO'; S.render.resolution_x=240; S.render.resolution_y=170; S.render.use_stamp=True
for a in ('date','time','render_time','camera','scene','filename'): setattr(S.render,'use_stamp_'+a,False)
S.render.use_stamp_frame=True; S.render.stamp_font_size=18
S.frame_set(0); co.location=(-9,48,30); co.rotation_euler=(Vector((2,-22,2))-co.location).to_track_quat('-Z','Y').to_euler()
for i,f in enumerate(range(0,N+1,st)): S.frame_set(f); S.render.filepath=f'{out}_y{i:03d}.png'; bpy.ops.render.render(write_still=True)
