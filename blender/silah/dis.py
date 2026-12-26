# dusman elindeki / yerdeki silahlar: DJMaesen modellerinin hareketsiz, seyreltilmis hali; tetik noktasi karabinayla ayni yerde
import bpy,os,sys
from mathutils import Matrix,Vector
K=os.path.expanduser('~/Desktop/apps/fear-oyun'); ad,hedef=sys.argv[-2],int(sys.argv[-1]); u='oyun/silah/'+ad; olc=.0088
def yukle(u): bpy.ops.wm.read_factory_settings(use_empty=True); bpy.context.scene.render.fps=30; bpy.ops.import_scene.gltf(filepath=f'{K}/{u}.glb'); bpy.context.scene.frame_set(0)
def tet(M):
    for o in bpy.context.scene.objects:
        if o.type=='MESH' and 'trigger' in o.name.lower(): v=[M@o.matrix_world@q.co for q in o.data.vertices]; return sum(v,Vector())/len(v)
yukle('kaynak/objaverse/glb/62977bb4'); T=Matrix.Translation((0,.058,-.1216))@Matrix.Scale(.42,4); h=tet(T); print('KARABINA TETIK',h)
yukle(u); M=Matrix.Scale(olc,4); s=tet(M); print('TETIK',s)
if h is None: h=Vector((0,.05,-.05))
M=Matrix.Translation(h-s)@M; L=[o for o in bpy.context.scene.objects if o.type=='MESH' and 'Object' not in o.name and 'Ico' not in o.name and 'arm' not in o.name.lower() and 'bullet' not in o.name and 'shell' not in o.name and 'slug' not in o.name and not any(m.type=='ARMATURE' for m in o.modifiers)]
if u=='b48999a2': L=[o for o in L if 'silencer' not in o.name]
W=[o.matrix_world.copy() for o in L]
for o,w in zip(L,W): o.parent=None; o.animation_data_clear(); o.data=o.data.copy(); o.data.transform(M@w); o.matrix_world=Matrix.Identity(4)
bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in L]; bpy.context.view_layer.objects.active=L[0]; bpy.ops.object.join(); o=bpy.context.object; o.name='Silah'; m=o.modifiers.new('d','DECIMATE'); m.ratio=min(1,hedef/len(o.data.polygons))
for i in bpy.data.images:
    if i.size[0]>1024: i.scale(1024,1024)
bpy.ops.export_scene.gltf(filepath=f'{K}/oyun/silah/{ad}_dis.glb',use_selection=True,export_apply=True,export_animations=False,export_image_format='JPEG',export_jpeg_quality=88); v=o.data.vertices; print('DIS',ad,len(o.data.polygons),[[round(min(q.co[i] for q in v),3),round(max(q.co[i] for q in v),3)] for i in range(3)])
y=min(q.co[1] for q in v); n=[q.co for q in v if q.co[1]<y+.012]; print('NAMLU',ad,[round(sum(q[i] for q in n)/len(n),4) for i in range(3)])
