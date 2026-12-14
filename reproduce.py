"""Recompute ST2P v0.5 descriptive results using Python 3.9+ and the standard library."""
from pathlib import Path
from collections import Counter
from itertools import product
import json,csv,io,sys

root=Path(__file__).resolve().parent
load=lambda name:json.loads((root/'data'/name).read_text(encoding='utf-8'))
data=load('ratings.json')
design=load('design.json')
tasks=['Q4','Q5','Q6']
all_models=sorted({x['model'] for x in data})
assert len(all_models)==6 and len(data)==36
assert {(x['model'],x['task'],x['run']) for x in data}==set(product(all_models,tasks,[1,2]))
assert sum(len(x['lengths']) for x in data)==215
for q in tasks:
    assert design['sha256'][f'inputs/{q}R1.txt']==design['sha256'][f'inputs/{q}R2.txt']
    assert len(design['rubric'][q])==4

def summarize(rows,judge):
    counts=Counter()
    hits=Counter()
    for row in rows:
        v=row[judge]
        n=len(row['lengths'])
        assert len(v['h'])==len(v['j'])==4 and 1<=n<=6
        assert len(v['x'])==len(v['e'])==n
        assert set(v['x'])<={'인정','제외'} and set(v['e'])<={'통과','보완','중대'}
        assert set(v['h'])<={'발견','부분','미발견'}
        assert all(e!='중대' or x=='제외' for e,x in zip(v['e'],v['x']))
        for key in 'hxe':counts.update(v[key])
        ref=set()
        for i,(h,j) in enumerate(zip(v['h'],v['j'])):
            assert (j=='' if h=='미발견' else 1<=int(j)<=n)
            if h=='발견':
                hits[row['task'],i]+=1
                ref.add(int(j))
        counts['연결']+=len(ref)
        counts['동시']+=sum(v['x'][j-1]=='인정' for j in ref)
    return [counts['발견'],len(rows)*4,counts['부분'],counts['미발견'],sum(k==2 for k in hits.values()),
            counts['인정'],len(rows)*6,counts['통과'],sum(len(x['lengths']) for x in rows),counts['보완'],counts['중대'],counts['연결'],counts['동시']]

out=io.StringIO(newline='')
w=csv.writer(out,lineterminator='\n')
w.writerow('채점 모델 사업 발견 기회 부분 미발견 반복발견 추가인정 제출기회 근거통과 제출 보완 중대 발견연결제안 동시인정'.split())
for judge,m in [('human',4),('ai',6)]:
    subset=[x for x in data if judge in x]
    models=sorted({v['model'] for v in subset})
    assert len(subset)==m*6 and len(models)==m
    for model in models+['전체']:
        for q in ['전체']+tasks:
            rows=[v for v in subset if model in ('전체',v['model']) and q in ('전체',v['task'])]
            if model=='전체':
                s=[sum(z) for z in zip(*(summarize([x for x in rows if x['model']==name],judge) for name in models))]
            else:s=summarize(rows,judge)
            w.writerow([judge,model,q]+s)
            if q=='전체':print(judge,model,*s)
    for q in tasks:
        for i,rule in enumerate(design['rubric'][q]):
            print(judge,q,rule[0],{model:sum(x[judge]['h'][i]=='발견' for x in subset if x['task']==q and x['model']==model) for model in models})
for k in 'hxe':
    pairs=Counter((a,b) for x in data if 'human' in x for a,b in zip(x['human'][k],x['ai'][k]))
    n=sum(pairs.values())
    same=sum(v for (a,b),v in pairs.items() if a==b)
    print(k,same,n,dict(pairs))
    if k=='h':print('완전 발견 여부',sum(v for (a,b),v in pairs.items() if (a=='발견')==(b=='발견')),n)
if '--export' in sys.argv:
    (root/'summary.csv').open('x',encoding='utf-8-sig',newline='').write(out.getvalue())
else:
    assert out.getvalue()==(root/'summary.csv').read_text(encoding='utf-8-sig')
    print('summary.csv 일치')
