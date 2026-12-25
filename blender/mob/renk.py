# glb kose rengi: Blender dolgu rengini COLOR_0'a yaziyor; gercek renk COLOR_1'den alinir, gereksiz olanlar atilir
import json,struct,glob,os
for f in glob.glob(os.path.expanduser('~/Desktop/apps/fear-oyun/oyun/mob/*.glb')):
    b=open(f,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n]); d=False; og=any('_o' in x.get('name','') and x['name'].startswith('kol') for x in j['nodes'])
    for m in j['meshes']:
        for p in m['primitives']:
            a=p['attributes']; c1=a.pop('COLOR_1',None)
            if c1 is None: continue
            d=True; ad=j['materials'][p['material']]['name'] if 'material' in p else ''
            if og or ad in('boyali','sisecam','kartonr'): a['COLOR_0']=c1
            else: a.pop('COLOR_0',None)
    if d: s=json.dumps(j,separators=(',',':')).encode(); s+=b' '*(-len(s)%4); r=b[20+n:]; open(f,'wb').write(b[:8]+struct.pack('<I',20+len(s)+len(r))+struct.pack('<I4s',len(s),b'JSON')+s+r)
