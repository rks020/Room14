import json,gzip,glob,re,concurrent.futures as cf
B='/Users/kerem.sari/Desktop/apps/fear-oyun/kaynak/objaverse/'
P=re.compile(r'1911|glock|m9\b|beretta|usp|p226|sig|\.45|pistol|handgun|double.?barrel|sawed|coach|shotgun|saiga|aa-?12|spas|m1014|benelli|auto.?shotgun|fn ?fal|\bfal\b|g3\b|m14|scar|m1a|sks|battle rifle|aug|famas|burst|an-?94|m16|g36|rifle|syringe|injector|stim|epi.?pen|medkit|needle|arms|hands|viewmodel',re.I)
def f(p):
    r=[]
    for u,m in json.load(gzip.open(p)).items():
        t=m['name']+' '+' '.join(x['name'] for x in m.get('tags',[]))
        if m.get('license') in('by','cc0') and m.get('animationCount') and (((m.get('user') or {}).get('username') in('bumstrum','DJMaesen')) or (P.search(t) and re.search(r'fps|first.?person|viewmodel|reload|syringe|injector|stim|pistol|shotgun|rifle|gun|weapon',t,re.I))): r.append((m.get('likeCount') or 0,u,m['license'],m.get('animationCount'),m.get('faceCount'),(m.get('user') or {}).get('username'),m['name'][:60]))
    return r
if __name__=='__main__':
    with cf.ProcessPoolExecutor(5) as e: a=sum(e.map(f,sorted(glob.glob(B+'meta/*.gz'))),[])
    a.sort(key=lambda x:-x[0]); print(len(a)); d=[x for x in a if x[5] in('bumstrum','DJMaesen')]; [print(*x) for x in d]; print('--diger'); [print(*x) for x in [x for x in a if x not in d][:170]]
