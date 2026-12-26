# parca yollari + govde hareketi + nisan/namlu olculeri: blender -b -P yol.py -- glb
import bpy,sys,math; from mathutils import Vector
p=sys.argv[-1]; bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; S.render.fps=30; bpy.ops.import_scene.gltf(filepath=p); N=int(max(a.frame_range[1] for a in bpy.data.actions)); par=[o for o in S.objects if o.type=='MESH' and not any(m.type=='ARMATURE' for m in o.modifiers) and 'Ico' not in o.name]; b=next(o for o in par if 'base' in o.name); T={}; R={}; G=[]
for f in range(N+1):
    S.frame_set(f); m=b.matrix_world; G.append((m.translation.copy(),m.to_quaternion())); s=m.to_scale()[0]
    for o in par: q=m.inverted()@o.matrix_world; T.setdefault(o.name,[]).append(q.translation*s); R.setdefault(o.name,[]).append(q.to_quaternion())
print('GOVDE',N,' '.join(f'{f}:{(G[f][0]-G[0][0]).length:.0f}/{math.degrees(G[f][1].rotation_difference(G[0][1]).angle):.0f}' for f in range(0,N+1,3)))
for k in T:
    if k==b.name: continue
    h=[((T[k][f]-T[k][0]).length,math.degrees(R[k][f].rotation_difference(R[k][0]).angle)) for f in range(N+1)]; print('YOL',k,' '.join(f'{f}:{h[f][0]:.1f}/{h[f][1]:.0f}' for f in range(N+1) if f in(0,N) or abs(h[f][0]-h[f-1][0])>.25 or abs(h[f][1]-h[f-1][1])>4)[:700])
S.frame_set(0)
for o in par: P=[o.matrix_world@v.co for v in o.data.vertices]; print('SINIR',o.name,[round(min(q[i] for q in P),2) for i in range(3)],[round(max(q[i] for q in P),2) for i in range(3)])
