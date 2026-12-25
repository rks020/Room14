# Karabina: namlu -Y yonunde, olculer metre. Hareketli parcalar ayri nesne: Surgu, Sarjor, Tetik.
import bpy,os,math,bmesh
from mathutils import Vector,Matrix
K=os.path.expanduser('~/Desktop/apps/fear-oyun'); bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene
def mat(n,c,r,m,nz=220,b=.04):
    x=bpy.data.materials.new(n); x.use_nodes=True; p=x.node_tree.nodes['Principled BSDF']; p.inputs['Base Color'].default_value=(*c,1); p.inputs['Roughness'].default_value=r; p.inputs['Metallic'].default_value=m; return x
AL=mat('Aluminyum',(.022,.023,.025),.46,.75); CE=mat('Celik',(.035,.035,.037),.34,1); PO=mat('Polimer',(.014,.014,.015),.62,0); LA=mat('Lastik',(.008,.008,.008),.85,0); PI=mat('Pirinc',(.62,.40,.13),.28,1); KO=mat('Koyu',(.002,.002,.002),.9,0)
CA=mat('Mercek',(.01,.02,.03),.04,0); NK=mat('Nokta',(1,.02,.01),.5,0); q=NK.node_tree.nodes['Principled BSDF']; q.inputs['Emission Color'].default_value=(1,.03,.01,1); q.inputs['Emission Strength'].default_value=6
G={}
def add(o,g,m,bev=.0012,seg=2):
    o.data.materials.append(m); G.setdefault(g,[]).append(o)
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=seg; b.limit_method='ANGLE'; b.angle_limit=math.radians(35); b.harden_normals=True
    for f in o.data.polygons: f.use_smooth=True
    return o
def prof(pts,w,g,m,x=0,bev=.0015): # pts: (y,z) yan profil
    bm=bmesh.new(); a=[bm.verts.new((x-w/2,*p)) for p in pts]; b=[bm.verts.new((x+w/2,*p)) for p in pts]; n=len(pts)
    bm.faces.new(a); bm.faces.new(b[::-1])
    for i in range(n): bm.faces.new((a[i],b[i],b[(i+1)%n],a[(i+1)%n]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); d=bpy.data.meshes.new('p'); bm.to_mesh(d); bm.free(); o=bpy.data.objects.new('p',d); S.collection.objects.link(o); return add(o,g,m,bev)
def box(c,s,g,m,bev=.001,rot=None):
    bpy.ops.mesh.primitive_cube_add(size=1,location=c,rotation=rot or (0,0,0)); o=bpy.context.object; o.scale=s; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); return add(o,g,m,bev)
def cyl(y0,y1,r,z,g,m,x=0,n=32,r2=None,bev=.0007,ax='Y'):
    bpy.ops.mesh.primitive_cone_add(vertices=n,radius1=r,radius2=r2 if r2 is not None else r,depth=abs(y1-y0),location=(x,(y0+y1)/2,z) if ax=='Y' else (y0/2+y1/2,x,z),rotation=(math.pi/2,0,0) if ax=='Y' else (0,math.pi/2,0)); return add(bpy.context.object,g,m,bev)
B='Govde'
# alt ve ust govde
prof([(-.098,-.004),(.086,-.004),(.098,-.012),(.098,-.030),(.074,-.038),(.030,-.040),(-.026,-.040),(-.030,-.066),(-.094,-.072),(-.100,-.060)],.0225,B,AL)
prof([(-.112,-.004),(.098,-.004),(.104,.004),(.104,.024),(.094,.034),(-.112,.034)],.0255,B,AL,bev=.004)
box((.0135,-.040,.014),(.003,.060,.015),B,KO,0); box((.0142,.012,.013),(.006,.014,.016),B,AL,.002) # kovan atma
cyl(.0125,.0185,.0065,.004,B,CE,x=.040,ax='X') # ileri itme
for y in (-.086,.078): cyl(-.0135,.0135,.0036,-.014,B,CE,x=y,ax='X',n=16)
cyl(-.0150,-.0112,.0055,-.020,B,CE,x=.052,ax='X'); box((-.0150,.046,-.019),(.003,.018,.005),B,CE,.001) # emniyet
box((-.0128,-.020,-.018),(.004,.012,.022),B,CE,.001); cyl(.0112,.0145,.005,-.020,B,CE,x=-.022,ax='X')
# ust ray
def rail(y0,y1,z,g):
    box((0,(y0+y1)/2,z+.0018),(.0155,y1-y0,.0036),g,AL,.0004); n=int((y1-y0)/.010)
    for i in range(n): box((0,y0+(i+.5)*(y1-y0)/n,z+.0058),(.0208,.0054,.0048),g,AL,.0007,)
rail(-.375,.092,.034,B)
# el kundagi: sekizgen boru, M-LOK yuvalari
bpy.ops.mesh.primitive_cylinder_add(vertices=8,radius=.0225,depth=.262,location=(0,-.244,.012),rotation=(math.pi/2,0,0)); h=bpy.context.object; h.rotation_euler[1]=math.pi/8; bpy.ops.object.transform_apply(location=False); add(h,B,AL,.0022)
for i in range(6):
    y=-.150-i*.038
    for a in (0,90,180,215,325):
        r=math.radians(a); c=(math.cos(r)*.0205,y,.012+math.sin(r)*.0205)
        if a==90: continue
        box(c,(.0022,.027,.0068),B,KO,.0008,rot=(0,-r,0))
# namlu, gaz blogu, alev gizleyen
cyl(-.098,-.500,.0088,.012,B,CE); cyl(-.455,-.478,.0120,.012,B,CE); cyl(-.497,-.546,.0108,.012,B,CE)
for a in range(5):
    r=math.radians(-20+a*55); box((math.cos(r)*.0098,-.525,.012+math.sin(r)*.0098),(.003,.030,.0030),B,KO,.0004,rot=(0,-r,0))
cyl(-.5455,-.5468,.0056,.012,B,KO,bev=0)
# kabza ve tetik korkulugu
prof([(.030,-.036),(.076,-.036),(.080,-.048),(.096,-.110),(.100,-.134),(.066,-.140),(.058,-.112),(.046,-.070),(.036,-.054)],.0285,B,PO,bev=.008)
for i in range(7): box((0,.0545+i*.0056-.004,-.078-i*.0078),(.0296,.0022,.0040),B,LA,.0008)
prof([(-.030,-.066),(-.026,-.0705),(.030,-.0705),(.041,-.058),(.038,-.055),(.028,-.0665),(-.026,-.0665)],.011,B,AL,bev=.001)
prof([(.004,-.036),(.011,-.036),(.010,-.050),(.004,-.062),(.000,-.063),(.004,-.050)],.0065,'Tetik',CE,bev=.0012)
# dipcik
cyl(.098,.250,.0145,.010,B,AL); 
prof([(.150,.030),(.262,.034),(.284,.034),(.288,-.020),(.284,-.096),(.264,-.098),(.236,-.052),(.196,-.024),(.150,-.012)],.034,B,PO,bev=.006); prof([(.284,.032),(.294,.028),(.296,-.092),(.284,-.095)],.036,B,LA,bev=.003)
box((0,.216,-.022),(.012,.030,.010),B,PO,.002)
# on kabza ve fener
prof([(-.262,-.010),(-.232,-.010),(-.226,-.062),(-.232,-.084),(-.252,-.084),(-.258,-.062)],.025,B,PO,bev=.007)
cyl(-.290,-.362,.0125,.014,B,AL,x=-.036); cyl(-.352,-.388,.0155,.014,B,AL,x=-.036); cyl(-.3885,-.3892,.0132,.014,B,CA,x=-.036,bev=0); box((-.0255,-.312,.014),(.010,.030,.012),B,AL,.001)
# kirmizi nokta nisangah
box((0,.010,.046),(.026,.052,.012),B,AL,.002)
bpy.ops.mesh.primitive_cylinder_add(vertices=40,radius=.0185,depth=.056,location=(0,.010,.071),rotation=(math.pi/2,0,0)); t=bpy.context.object
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.object.mode_set(mode='OBJECT'); bm=bmesh.new(); bm.from_mesh(t.data); bmesh.ops.delete(bm,geom=[f for f in bm.faces if len(f.verts)>4],context='FACES_ONLY'); bm.to_mesh(t.data); bm.free(); sm=t.modifiers.new('s','SOLIDIFY'); sm.thickness=.0026; sm.offset=-1; add(t,B,AL,.0006)
cyl(.0165,.0215,.0075,.071,B,AL,x=.010,ax='X'); box((0,.010,.0545),(.017,.040,.008),B,AL,.002)
# hareketli parcalar
box((.0132,-.040,.014),(.0026,.056,.012),'Surgu',CE,.0006); box((0,.108,.028),(.030,.014,.006),'Kurma',AL,.0015); box((-.013,.106,.028),(.012,.009,.008),'Kurma',AL,.0015)
mg=[]; N=9
for i in range(N+1): a=i/N; mg.append((-.092-.040*a*a,-.050-.150*a))
for i in range(N+1): a=1-i/N; mg.append((-.034-.030*a*a,-.050-.156*a))
prof(mg,.0215,'Sarjor',PO,bev=.003)
for i in range(6): a=.32+i*.105; box((0,-.063-.035*a*a,-.050-.153*a),(.0228,.046,.0028),'Sarjor',PO,.0008,rot=(math.radians(14*a),0,0))
box((0,-.099,-.206),(.0245,.066,.010),'Sarjor',PO,.002,rot=(math.radians(11),0,0))
cyl(-.036,-.066,.0048,-.047,'Sarjor',PI,bev=0,n=16); cyl(-.066,-.088,.0040,-.047,'Sarjor',PI,r2=.0008,bev=0,n=16)
R=bpy.data.objects.new('Tufek',None); S.collection.objects.link(R); tot=0
for g,os_ in G.items():
    bpy.ops.object.select_all(action='DESELECT')
    for o in os_: o.select_set(True); bpy.context.view_layer.objects.active=o
    bpy.ops.object.convert(target='MESH'); bpy.ops.object.join(); o=bpy.context.object; o.name=g; o.parent=R; bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
    bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.scale(bm,vec=(-1,1,1),verts=bm.verts); bmesh.ops.reverse_faces(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free()
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.cube_project(cube_size=.12); bpy.ops.object.mode_set(mode='OBJECT'); tot+=len(o.data.polygons)
for n,p in (('Namlu',(0,-.550,.012)),('Kovan',(.018,-.040,.014)),('Nisan',(0,.010,.071)),('SagEl',(0,.066,-.078)),('SolEl',(0,-.245,-.040)),('Fener',(-.036,-.392,.014))):
    e=bpy.data.objects.new(n,None); S.collection.objects.link(e); e.location=(-p[0],p[1],p[2]); e.parent=R
bpy.ops.object.select_all(action='SELECT'); bpy.ops.export_scene.gltf(filepath=K+'/oyun/silah/tufek.glb',use_selection=True,export_apply=True); print('TUFEK yuz',tot,os.path.getsize(K+'/oyun/silah/tufek.glb')//1000,'KB')
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.16,.18,.2,1)
for p,e,s in (((-.8,-.6,.9),14,.5),((.9,.3,.7),20,.25),((0,-1,.1),5,.6)):
    l=bpy.data.lights.new('l','AREA'); l.energy=e; l.size=s; o=bpy.data.objects.new('l',l); S.collection.objects.link(o); o.location=p; o.rotation_euler=(-Vector(p)).to_track_quat('-Z','Y').to_euler()
c=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',c); S.collection.objects.link(co); S.camera=co; S.render.engine='BLENDER_EEVEE'; S.render.resolution_x=1100; S.render.resolution_y=560; S.eevee.taa_render_samples=32
for n,p,t,l in (('sag',(1.0,-.35,.28),(0,-.12,-.03),50),('goz',(-.10,.42,.16),(-.01,-.3,.0),32)):
    co.location=p; co.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler(); c.lens=l; S.render.filepath=f'{K}/blender/kontrol/tufek_{n}.png'; bpy.ops.render.render(write_still=True)
