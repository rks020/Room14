# blender -b -P yeni_silahlar.py -- seri|oto|savas   (agir, cift ve uclu: glb_kur.py)
import bpy,sys,os,math,bmesh,numpy as np; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from kol_nakli import *
def sallanti(N,n=30): # bekleme dongusu: butun model bos bir dugume baglanir, N+1..N+1+n arasi hafif nefes
    e=bpy.data.objects.new('nefes',None); bpy.context.collection.objects.link(e); bpy.context.view_layer.update()
    for o in list(bpy.context.scene.objects):
        if o.parent is None and o!=e: m=o.matrix_world.copy(); o.parent=e; o.matrix_world=m
    e.rotation_mode='QUATERNION'
    for f in range(0,N+n+2):
        t=max(0,min(1,(f-N-1)/n)); a=math.sin(2*math.pi*t); b=(1-math.cos(2*math.pi*t))/2; e.location=(.10*a,.12*b,-.32*b); e.rotation_quaternion=Euler((math.radians(-.35*b),0,math.radians(.25*a))).to_quaternion(); e.keyframe_insert('location',frame=f); e.keyframe_insert('rotation_quaternion',frame=f)
    bpy.context.scene.frame_end=N+n+1
from mathutils import Euler
def taban(): return next(o for o in bpy.data.objects if o.type=='MESH' and 'base' in o.name)
def resim(o,s='Base Color'): return next(n.image for n in o.data.materials[0].node_tree.nodes if n.type=='TEX_IMAGE' and any(l.to_socket.name==s for l in n.outputs[0].links))
ist=sys.argv[-1]; KY=dict(seri='cbe1e14b',oto='452f1533',savas='55e18a28'); AD=dict(seri='tabanca_seri',oto='pompali_oto',savas='tufek_savas')
N,A,kol=nakil(KY[ist],0); bpy.context.scene.frame_set(0); bpy.context.view_layer.update()
if ist=='oto':
    b=taban(); im=resim(b); W,H=im.size; p=np.empty(W*H*4,np.float32); im.pixels.foreach_get(p); p=p.reshape(H,W,4); c=p[...,:3]; mx=c.max(2); mn=c.min(2); d=(mx-mn)/np.maximum(mx,1e-4); w=np.clip((d-.30)/.18,0,1)*(c[...,0]>c[...,2]); w*=1-np.clip((mx-.62)/.12,0,1) # ahsap -> kara polimer (pirinc kovanlar haric)
    g=c.mean(2); r=np.random.default_rng(3).normal(0,.006,g.shape); k=np.stack([g*.16+.030+r,g*.165+.031+r,g*.17+.033+r],2); c[:]=c*(1-w[...,None])+k*w[...,None]; im.pixels.foreach_set(p.ravel()); im.pack(); print('AHSAP orani',round(float((w>.5).mean()),3))
    # namlu kalinligi: 12 kalibre; eksen, namlu ucu halkasindan olculur
    M=b.matrix_world; Mi=M.inverted(); V=[M@v.co for v in b.data.vertices]; u=[q for q in V if q.y<min(t.y for t in V)+.6]; cx=(min(q.x for q in u)+max(q.x for q in u))/2; cz=(min(q.z for q in u)+max(q.z for q in u))/2; R=max((q.x-cx)**2+(q.z-cz)**2 for q in u)**.5; print('NAMLU ucu',round(cx,2),round(cz,2),'r',round(R,2)); n=0
    for v,q in zip(b.data.vertices,V):
        r=((q.x-cx)**2+(q.z-cz)**2)**.5
        if q.y<-46 and r<2.05: k=1.38*min(1,(-46-q.y)/2)+1*(1-min(1,(-46-q.y)/2)); q.x=cx+(q.x-cx)*k; q.z=cz+(q.z-cz)*k; v.co=Mi@q; n+=1
    print('kalinlasan kose',n)
    # gez halkasinin ici acilir (gorusu kapatan disk), arpacik halkasina pirinc boncuklu direk eklenir
    bm=bmesh.new(); bm.from_mesh(b.data); R3=M.to_3x3(); sil=[f for f in bm.faces if all(-6.4<(M@v.co).y<-3 and ((M@v.co).x**2+((M@v.co).z-10.1)**2)**.5<1.12 for v in f.verts)]; print('gez tamburu',len(sil)); bmesh.ops.delete(bm,geom=sil,context='FACES'); u=bm.loops.layers.uv.active
    ns=28; H=[[bm.verts.new(Mi@Vector((r*math.sin(2*math.pi*i/ns),y,10.1+r*math.cos(2*math.pi*i/ns)))) for i in range(ns)] for r,y in((.84,-5.35),(.98,-5.42),(1.02,-5.3),(1.02,-4.2),(.98,-4.08),(.84,-4.15))]; F_=[]
    for a_,b_ in zip(H,H[1:]+H[:1]):
        for i in range(ns): f=bm.faces.new((a_[i],a_[(i+1)%ns],b_[(i+1)%ns],b_[i])); f.smooth=True; F_.append(f)
    bmesh.ops.recalc_face_normals(bm,faces=F_)
    for f in F_:
        for l in f.loops: l[u].uv=(.30+.02*(l.vert.co.x),.80+.02*l.vert.co.z*.1)
    for w_,z0,z1,y0,y1,uv in((.10,9.3,9.98,-63.2,-62.2,(.30,.80)),(.16,9.95,10.22,-63.1,-62.1,(.765,.178))):
        g=bmesh.ops.create_cube(bm,size=1)['verts']; fs={f for v in g for f in v.link_faces}
        for v in g: v.co=Mi@Vector((v.co.x*2*w_,(y0+y1)/2+v.co.y*(y1-y0),(z0+z1)/2+v.co.z*(z1-z0)))
        for f in fs:
            f.normal_update()
            for l in f.loops: l[u].uv=uv
    bm.to_mesh(b.data); bm.free()
    # fisek: cift namlunun kirmizi kartusu
    mv=next(o for o in bpy.data.objects if o.type=='MESH' and 'bullet' in o.name); q=[mv.matrix_world@v.co for v in mv.data.vertices]; lo=[min(t[i] for t in q) for i in range(3)]; hi=[max(t[i] for t in q) for i in range(3)]; onceki=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=K+'/kaynak/objaverse/glb/806f8327.glb'); y=[o for o in bpy.data.objects if o not in onceki]; s=next(o for o in y if o.type=='MESH' and 'slug1' in o.name); bpy.context.scene.frame_set(0); bpy.context.view_layer.update(); P=[s.matrix_world@v.co for v in s.data.vertices]; a=[min(t[i] for t in P) for i in range(3)]; z=[max(t[i] for t in P) for i in range(3)]; ol=min(.92,(hi[1]-lo[1])/(z[1]-a[1])*1.05); C1=Vector([(a[i]+z[i])/2 for i in range(3)]); C2=Vector([(lo[0]+hi[0])/2,(lo[1]+hi[1])/2,hi[2]-(z[2]-a[2])*ol/2-.1]); me=s.data.copy(); T=mv.matrix_world.inverted()@Matrix.Translation(C2)@Matrix.Scale(ol,4)@Matrix.Translation(-C1)@s.matrix_world; me.transform(T); mv.data=me
    for o in y: bpy.data.objects.remove(o)
if ist=='savas': # gez levhasi alcaltilir: arpacik ve hedef acik gorunsun
    b=taban(); M=b.matrix_world; Mi=M.inverted(); n=0
    for v in b.data.vertices:
        q=M@v.co
        if -9.6<q.y<-6 and q.z>11.42 and abs(q.x)<1.6: q.z=11.42+(q.z-11.42)*.45; v.co=Mi@q; n+=1
    print('gez kose',n); sallanti(N)
bpy.context.scene.frame_set(0); cikar(f'{K}/oyun/silah/{AD[ist]}.glb')
