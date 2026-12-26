# dar gez centiklerini eksen etrafinda acar (yalniz x; nisan noktasi yerinde). python3 -I blender/silah/gez_ac.py ; iki kez calistirmak zararsiz. glb_kur/yeni_silahlar uretiminden SONRA calisir
import json,struct
K='/Users/kerem.sari/Desktop/apps/fear-oyun/oyun/silah/'
# ad: (dugum, y alt, y ust, z alt, z ust, [(eski |x|, yeni |x|)]) dugumun kendi uzayinda
A={'tabanca_agir':('slide_talon_0',2.38,2.87,-11.02,-10.73,[(.20,.36)]),'tabanca_seri':('base_pistol1_0',9.77,10.21,-4.73,-4.48,[(.12,.29)]),'tufek_uclu':('base_smg45_0',14.4,15.3,-2.15,-1.84,[(.15,.30),(.38,.52),(.49,.62)])}
for ad,(dg,y0,y1,z0,z1,E) in A.items():
    b=bytearray(open(K+ad+'.glb','rb').read()); q=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+q]); s=0
    for pr in j['meshes'][next(x for x in j['nodes'] if x.get('name')==dg)['mesh']]['primitives']:
        a=j['accessors'][pr['attributes']['POSITION']]; v=j['bufferViews'][a['bufferView']]; o=28+q+v.get('byteOffset',0)+a.get('byteOffset',0); st=v.get('byteStride',12)
        for i in range(a['count']):
            x,y,z=struct.unpack_from('<3f',b,o+i*st)
            if y0<y<y1 and z0<z<z1:
                for e,n in E:
                    if abs(abs(x)-e)<.012: struct.pack_into('<f',b,o+i*st,n if x>0 else -n); s+=1; break
    open(K+ad+'.glb','wb').write(b); print(ad,'kose',s)
