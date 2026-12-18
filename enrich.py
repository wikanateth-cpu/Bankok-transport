import csv,json,pandas as pd
import os
U=os.environ.get('GTFS_DIR','gtfs').rstrip('/')+'/'
d=json.load(open('data.json'))
st=pd.read_csv(U+'stop_times.txt',dtype=str,usecols=['stop_id']);used=sorted(set(st.stop_id));sid={k:i for i,k in enumerate(used)}
rd=lambda n:list(csv.reader(open(U+n+'.txt',encoding='utf-8'),quotechar="'",skipinitialspace=True))
A={};K={};TC=[];IC={'bts.png':4,'train.png':1,'boat.png':2,'mrt.png':3}
for x in rd('namtang-stop'):
    k=str(int(x[0][1:]))
    if k not in sid:continue
    i=sid[k];a=x[6] if len(x)==19 else ', '.join(x[6:len(x)-12+1+0][:1]) 
    if a:A[i]=a
    if x[13] in IC:K[i]=IC[x[13]]
    if any('__namtang_tc' in c for c in x[14:]):TC.append(i)
PK=[]
for x in rd('namtang-parking'):
    parts=x[6].split('<br>')
    PK.append([x[1],x[2],round(float(x[3]),5),round(float(x[4]),5),parts[0],parts[1:],x[11]])
d.update(A=A,K=K,TC=TC,PK=PK)
j=json.dumps(d,ensure_ascii=False,separators=(',',':'));open('data2.json','w').write(j)
print(len(j)/1e6,len(A),len(K),len(TC),len(PK));print(PK[1])
