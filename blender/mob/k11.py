from arac import *
import k6
from mathutils.bvhtree import BVHTree
# KOSUCU maskesinin asker_1/2/3 baslarina oturan cesitleri (kokeni maske.glb ile ayni: modelin kokeni)
def nokta(n): # (kemik, malzeme, konum)
    a=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f'{KOK}/oyun/karakter/asker_{n}.glb'); y=[q for q in bpy.data.objects if q not in a]; P=[]
    for o in y:
        if o.type=='MESH' and o.vertex_groups:
            mt={v:o.data.materials[f.material_index].name.split('.')[0] for f in o.data.polygons for v in f.vertices}
            for v in o.data.vertices:
                if v.groups: g=max(v.groups,key=lambda g:g.weight); P.append((o.vertex_groups[g.group].name.replace('Bip01 ',''),mt.get(v.index,''),tuple(o.matrix_world@v.co)))
    for o in y: bpy.data.objects.remove(o)
    for m in list(bpy.data.materials): bpy.data.materials.remove(m)
    return P
def yuzey(m,ad='maskebeyaz'):
    t=BVHTree.FromBMesh(m.p[ad]); return lambda x,z:(lambda h:h[0].y if h[0] else -.12)(t.ray_cast(Vector((x,-1,z)),Vector((0,1,0))))
def ayrinti(m,Y,goz,serit,izgara):
    for s in(-1,1):
        if goz: x=s*.033; y=Y(x,goz); m.K('siyah_',(x-.022,y-.004,goz-.011),(x+.022,y+.030,goz+.011),.004,don=(0,s*-14,0)); m.S('led_k',(x,y-.002,goz),.0065,n=10)
    z=serit[0]
    while z<serit[1]-.001: y=min(Y(0,z+.001),Y(0,z+.011)); y2=max(Y(0,z+.001),Y(0,z+.011)); m.K('kirmiziboya',(-.004,y-.0012,z),(.004,y2+.010,z+.0125),0); z+=.012
    for x in(-.030,-.018,-.006,.006,.018,.030): y=Y(x,izgara); m.K('siyah_',(x-.0015,y-.0015,izgara-.013),(x+.0015,y+.02,izgara+.013),0)
BAS=lambda b,x,z:'Clavicle' not in b and 'Spine' not in b and abs(x)<.105
def maske_1(): # kayak gozlugu disarida kalir: burun-cene yarim maskesi, gozlugun ustunde iki kirmizi isik
    P=nokta(1); k6.beden=lambda:P; m=Mob('maske_1'); goz=[c for b,t,c in P if t=='face' and c[1]<-.135 and c[2]>1.655]; print('GOZLUK',[round(min(c[i] for c in goz),3) for i in range(3)],[round(max(c[i] for c in goz),3) for i in range(3)])
    k6.kabuk(m,'maskebeyaz',lambda b,t,x,y,z:BAS(b,x,z) and t in('face','helmet') and y<-.035 and 1.565<z<1.672 and y>-.150 and abs(x)<.075,.007,.004,9,kes=[((0,0,1.657),(0,0,1))]); Y=yuzey(m); ayrinti(m,Y,0,(1.578,1.650),1.600)
    t=[c for c in goz if 1.67<c[2]<1.70]; yo=min(c[1] for c in t)
    for s in(-1,1): x=s*.034; y=min([c[1] for c in goz if abs(c[0]-x)<.016 and abs(c[2]-1.688)<.022] or [yo]); m.S('led_k',(x,y-.001,1.688),.0065,n=10); m.C('siyah_',(x,y+.006,1.688),.0105,-.009,'y',n=14,pah=.0015)
def maske_2(): # gunes gozlugu ve cene kayisi altinda kalir, kask siperinin altinda biter
    P=nokta(2); k6.beden=lambda:P; m=Mob('maske_2'); k6.kabuk(m,'maskebeyaz',lambda b,t,x,y,z:BAS(b,x,z) and ((t=='face' and y<-.02 and abs(x)<.080) or (t=='helmet' and y<-.02 and z<1.665)) and 1.565<z<1.704,.010,.004,9,kes=[((0,-.13,1.703),(0,-.12,1))]); ayrinti(m,yuzey(m),1.682,(1.575,1.655),1.602)
def maske_3(): # bere bandinin hemen altina kadar tam maske, arkada lastik
    P=nokta(3); k6.beden=lambda:P; m=Mob('maske_3'); k6.kabuk(m,'maskebeyaz',lambda b,t,x,y,z:BAS(b,x,z) and t=='face' and y<-.02 and abs(x)<.077 and 1.565<z<1.76,.012,.004,9,kes=[((0,-.12,1.742),(0,.10,1))]); ayrinti(m,yuzey(m),1.686,(1.575,1.660),1.602)
    V=[Vector((x,y)) for b,t,(x,y,z) in P if t=='face' and 1.690<z<1.735 and y>-.10]; n=26; H=[]; bm=bmesh.new() # lastik: iki sakaktan ensenin ustune
    for i in range(n+1):
        a=math.radians(-28+236*i/n); q=Vector((math.cos(a),math.sin(a))); r=max((v-Vector((0,-.01))).dot(q) for v in V)+(.0045 if 1<i<n-1 else .008); H.append([bm.verts.new((q.x*(r+e),-.01+q.y*(r+e),z)) for e,z in((-.004,1.700),(.0018,1.700),(.0018,1.716),(-.004,1.716))])
    for a,b in zip(H,H[1:]):
        for k in range(4): bm.faces.new((a[k],a[(k+1)%4],b[(k+1)%4],b[k]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); m.ekle('siyah_',bm,0)
L=[] # maske_1..3 artik k15.py'de (bicim bicim); burada yalniz nokta() kullaniliyor
