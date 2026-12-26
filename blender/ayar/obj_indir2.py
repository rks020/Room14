import json,gzip,sys,subprocess,glob
B='/Users/kerem.sari/Desktop/apps/fear-oyun/kaynak/objaverse/'; p=json.load(gzip.open(B+'object-paths.json.gz')); k=sys.argv[1:]
for f in glob.glob(B+'meta/*.gz'):
    for u,m in json.load(gzip.open(f)).items():
        if any(u.startswith(q) for q in k): print(u,m['name'],'|',m['license'],'|',m['viewerUrl'],'|',m['user']['username'],'|',(m.get('description') or '')[:200].replace('\n',' ')); subprocess.run(['curl','-sL','-A','Mozilla/5.0','-o',B+'glb/'+u[:8]+'.glb','https://huggingface.co/datasets/allenai/objaverse/resolve/main/'+p[u]])
