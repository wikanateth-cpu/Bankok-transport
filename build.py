import pandas as pd, json, numpy as np
import os
U=os.environ.get('GTFS_DIR','gtfs').rstrip('/')+'/'
rd=lambda n:pd.read_csv(U+n+'.txt',dtype=str,keep_default_na=False)
r,t,f,st,s=rd('routes'),rd('trips'),rd('frequencies'),rd('stop_times'),rd('stops')
st['seq']=st.stop_sequence.astype(int);st=st.sort_values(['trip_id','seq'])
sec=lambda x:int(x[:2])*3600+int(x[3:5])*60+int(x[6:8])
st['a']=st.arrival_time.map(sec)
used=sorted(set(st.stop_id));sid={k:i for i,k in enumerate(used)}
s=s.set_index('stop_id').loc[used]
S=[[n,round(float(a),5),round(float(b),5)] for n,a,b in zip(s.stop_name,s.stop_lat,s.stop_lon)]
t=t[t.trip_id.isin(st.trip_id)]
rids=sorted(set(t.route_id),key=int);rix={k:i for i,k in enumerate(rids)}
r=r.set_index('route_id').loc[rids]
R=[[a,b.split(';')[0]+(';'+b.split(';')[1] if ';' in b else ''),int(ty),'#'+c.lstrip('#') if c else '#555',ag] for a,b,ty,c,ag in zip(r.route_short_name,r.route_long_name,r.route_type,r.route_color,r.agency_id)]
fw={}
for a in f.itertuples():fw.setdefault(a.trip_id,[]).append([sec(a.start_time),sec(a.end_time),int(a.headway_secs)])
g={k:(list(v.stop_id),list(v.a)) for k,v in st.groupby('trip_id')}
shp=rd('shapes');shp['q']=shp.shape_pt_sequence.astype(int);shp=shp.sort_values(['shape_id','q'])
need=set(t.shape_id);shg={k:v for k,v in shp[shp.shape_id.isin(need)].groupby('shape_id')}
def rdp(p,e):
    p=np.array(p);keep=np.zeros(len(p),bool);keep[[0,-1]]=True;st=[(0,len(p)-1)]
    while st:
        i,j=st.pop()
        if j<=i+1:continue
        a,b=p[i],p[j];d=b-a;n=np.hypot(*d)
        q=p[i+1:j]-a
        dist=np.hypot(*q.T) if n==0 else np.abs(d[0]*q[:,1]-d[1]*q[:,0])/n
        m=dist.argmax()
        if dist[m]>e:k=i+1+m;keep[k]=True;st+= [(i,k),(k,j)]
    return p[keep].tolist()
H=[];hix={}
def shape(k,ty):
    if k not in hix:
        v=shg.get(k)
        if v is None:return -1
        pts=list(zip(v.shape_pt_lat.astype(float),v.shape_pt_lon.astype(float)))
        if len(pts)>2:pts=rdp(pts,0.00006 if ty<3 else 0.0004)
        p=[(round(a*1e5),round(b*1e5)) for a,b in pts];o=[p[0][0],p[0][1]]
        for i in range(1,len(p)):o+= [p[i][0]-p[i-1][0],p[i][1]-p[i-1][1]]
        hix[k]=len(H);H.append(o)
    return hix[k]
P={}
for a in t.itertuples():
    ids,ar=g[a.trip_id];ri=rix[a.route_id];ty=R[ri][2]
    o=[x-ar[0] for x in ar];key=(ri,tuple(sid[i] for i in ids),tuple(o),a.trip_headsign.split(';')[0],a.direction_id)
    e=P.setdefault(key,{'sh':shape(a.shape_id,ty),'tr':set()})
    e['tr'].add((a.service_id,json.dumps(fw[a.trip_id]) if a.trip_id in fw else str(ar[0])))
PL=[[k[0],k[3],v['sh'],list(k[1]),list(k[2]),[[int(sv),json.loads(w)] for sv,w in sorted(v['tr'])]] for k,v in P.items() for _ in [0]]
c=rd('calendar');C={a.service_id:[int(a.monday),int(a.tuesday),int(a.wednesday),int(a.thursday),int(a.friday),int(a.saturday),int(a.sunday),a.start_date,a.end_date] for a in c.itertuples()}
X=[[a.service_id,a.date,int(a.exception_type)] for a in rd('calendar_dates').itertuples()]
fa=rd('fare_attributes').set_index('fare_id').price.astype(float);fr=rd('fare_rules')
fr['p']=fr.fare_id.map(fa);fr=fr[fr.route_id.isin(rix)]
RF={};F={}
for k,v in fr.groupby('route_id').p:RF[rix[k]]=[float(v.min()),float(v.max())]
rail=fr[fr.route_id.map(lambda x:R[rix[x]][2]<3)]
for a in rail.itertuples():
    if a.origin_id in sid and a.destination_id in sid:F[f"{rix[a.route_id]}|{sid[a.origin_id]}|{sid[a.destination_id]}"]=a.p
ag=rd('agency');D={'S':S,'R':R,'P':PL,'H':H,'C':C,'X':X,'F':F,'RF':RF}
j=json.dumps(D,ensure_ascii=False,separators=(',',':'))
open('data.json','w').write(j);print(len(j)/1e6,'MB',len(S),len(R),len(PL),len(H),len(F))
