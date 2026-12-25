# blender -b -P yap.py -- k1 [ad ...] : glb yazar + tek render tabakasi
import sys,os,importlib,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy,arac,math; from mathutils import Vector
A=sys.argv[sys.argv.index('--')+1:]; mod=A[0]; ist=A[1:]; k=importlib.import_module(mod.replace('_o','')); L=k.O if mod.endswith('_o') else k.L
R=dict(celik=(.45,.47,.5,.5,.35),siyah=(.06,.065,.07,.4,.45),siyah_=(.01,.01,.012,0,.8),krom=(.75,.76,.78,1,.18),pirinc=(.6,.42,.16,1,.28),panelahsap=(.2,.1,.05,0,.5),ahsap=(.35,.2,.1,0,.5),beyaz=(.7,.72,.72,0,.4),krem=(.5,.48,.4,0,.5),maviboya=(.06,.14,.26,0,.45),yesilboya=(.05,.16,.1,0,.4),kirmiziboya=(.42,.03,.02,0,.35),sari=(.62,.4,.03,0,.5),deri=(.035,.025,.02,0,.4),koyumermer=(.05,.05,.055,0,.2),mermer=(.6,.6,.58,0,.25),beton2=(.35,.35,.33,0,.9),beton=(.3,.3,.3,0,.9),siva2=(.42,.42,.4,0,.9),plastik=(.02,.02,.022,0,.5),kagit=(.75,.73,.66,0,.9),karton=(.36,.25,.155,0,.9),etiket=(.7,.7,.66,0,.9),ortu=(.6,.58,.53,0,.95),manken=(.7,.62,.54,0,.35),pas=(.16,.07,.035,.4,.7),boru=(.3,.33,.35,.7,.4),kumas=(.3,.28,.24,0,1),piyanocila=(.008,.008,.009,0,.08),perdelik=(.3,.5,.48,0,.9),raf=(.25,.27,.29,.1,.5),bant=(.42,.29,.14,0,.25),bicak=(.45,.46,.47,1,.3),kandoku=(.12,.01,.008,0,.4))
def mat(m):
    m.use_nodes=True; b=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'); c=R.get(m.name)
    if c: b.inputs['Base Color'].default_value=(*c[:3],1); b.inputs['Metallic'].default_value=c[3]; b.inputs['Roughness'].default_value=c[4]
    elif m.name in('kolietiket','evrak','harita','kolibaski'):
        import os as _o; t=m.node_tree.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(arac.KOK+'/oyun/mob/doku/'+m.name+('.png' if m.name=='kolibaski' else '.jpg')); m.node_tree.links.new(t.outputs[0],b.inputs['Base Color']); m.name=='kolibaski' and m.node_tree.links.new(t.outputs[1],b.inputs['Alpha'])
    elif m.name in('boyali','sisecam','kartonr'): v=m.node_tree.nodes.new('ShaderNodeVertexColor'); v.layer_name='Renk'; m.node_tree.links.new(v.outputs[0],b.inputs['Base Color'])
    elif m.name in('cam','su'): b.inputs['Alpha'].default_value=.2
    else:
        x={'isik':(1,1,1),'lamba':(1,.6,.25),'led_y':(.1,1,.3),'led_k':(1,.1,.05),'led_m':(.15,.5,1),'cekirdek':(1,.2,.1)}.get(m.name,(.12,.3,.4)); b.inputs['Emission Color'].default_value=(*x,1); b.inputs['Emission Strength'].default_value=2 if m.name in('isik','lamba','led_y','led_k','led_m','cekirdek') else .5
os.makedirs(arac.KOK+'/blender/kontrol/mob',exist_ok=True); bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene
def sahne():
    S=bpy.context.scene; S.render.engine='BLENDER_EEVEE' if 'BLENDER_EEVEE' in [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items] else 'BLENDER_EEVEE_NEXT'; S.render.resolution_x=S.render.resolution_y=400; S.view_settings.view_transform='AgX'
    w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.32,.35,.4,1); w.node_tree.nodes['Background'].inputs[1].default_value=.7
    for r,e,c in(((.9,.1,.6),3.2,(1,.95,.88)),((1.1,-.1,-2.2),1.2,(.7,.8,1))): l=bpy.data.lights.new('l','SUN'); l.energy=e; l.color=c; l.angle=.2; o=bpy.data.objects.new('l',l); o.rotation_euler=r; S.collection.objects.link(o)
    c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); S.collection.objects.link(o); S.camera=o; c.lens=50; return S,o
for f in L:
    if ist and f.__name__ not in ist: continue
    t=time.time(); n0=set(arac.MODEL); 
    if mod.endswith('_o'): f()
    else: bpy.ops.wm.read_factory_settings(use_empty=True); f()
    m=arac.MODEL[next(k for k in arac.MODEL if k not in n0)]
    if mod.endswith('_o'): [bpy.data.objects.remove(o) for o in list(bpy.data.objects)]
    O,n,b=m.bitir(); [mat(x) for x in bpy.data.materials]; S,c=sahne(); v=[Vector(q) for q in O.bound_box]; lo=Vector([min(q[i] for q in v) for i in range(3)]); hi=Vector([max(q[i] for q in v) for i in range(3)]); C=(lo+hi)/2; r=(hi-lo).length/2; d=Vector((.55,-1,.42)).normalized(); c.location=C+d*r*3.15; c.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler(); S.render.filepath=f'{arac.KOK}/blender/kontrol/mob/{m.ad}.png'; bpy.ops.render.render(write_still=True); print('MOB',m.ad,'ucgen~',n*2,'boyut',b,f'{time.time()-t:.1f}s',flush=True)
