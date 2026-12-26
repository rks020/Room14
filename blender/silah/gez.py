# gez ve arpacik koselerini dilimler: ust hattaki her y dilimi icin x=0 civarinda en yuksek z ve bosluklar; ayrica dik arka gorunus
import bpy,sys,math; from mathutils import Vector
A=sys.argv[sys.argv.index('--')+1:]
for i,q in enumerate(A[1:]):
    ad,z=q.split(':')[0],float(q.split(':')[1]); d=float(q.split(':')[2]) if q.count(':')>1 else 30; bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; S.render.fps=30; bpy.ops.import_scene.gltf(filepath=ad if '/' in ad else f'oyun/silah/{ad}.glb'); S.frame_set(0)
    for o in S.objects:
        if o.type=='MESH' and (any(m.type=='ARMATURE' for m in o.modifiers) or 'Ico' in o.name): o.hide_render=True
    b=next(o for o in S.objects if o.type=='MESH' and any(k in o.name for k in('base','carbine')) and not o.hide_render); print(ad,'YON',[round(x,3) for x in (b.matrix_world.to_3x3()@Vector((0,0,1))).normalized()],[round(x,3) for x in b.matrix_world.to_euler()])
    for o in S.objects:
        if o.type!='MESH' or o.hide_render: continue
        P=[o.matrix_world@v.co for v in o.data.vertices]; T={}
        for p in P:
            k=round(p.y/2); T[k]=max(T.get(k,-99),p.z)
        if max(T.values())>z-1.5: print('  UST',o.name,' '.join(f'{k*2}:{v:.1f}' for k,v in sorted(T.items()) if v>z-1.5)[:500])
    w=bpy.data.worlds.new('w'); S.world=w; cd=bpy.data.cameras.new('c'); c=bpy.data.objects.new('c',cd); S.collection.objects.link(c); S.camera=c; y1=max((o.matrix_world@Vector(q)).y for o in S.objects if o.type=='MESH' and not o.hide_render for q in o.bound_box); cd.clip_start=.5; cd.clip_end=900; cd.sensor_fit='VERTICAL'; cd.angle=math.radians(30); c.location=(0,d,z); c.rotation_euler=Vector((0,-1,0)).to_track_quat('-Z','Y').to_euler()
    S.render.engine='BLENDER_WORKBENCH'; S.display.shading.color_type='TEXTURE'; S.display.shading.light='STUDIO'; S.render.resolution_x=600; S.render.resolution_y=450; S.view_settings.exposure=1.3; S.render.filepath=f'{A[0]}_{i:02d}.png'; bpy.ops.render.render(write_still=True)
