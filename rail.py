"""อ่าน tools/network.json (จาก tha-metro-mini-3d) แล้วใส่เลเยอร์รางรถไฟฟ้าลงใน data2.json (คีย์ N)
ใช้: python tools/rail.py   (รันหลัง enrich.py และก่อน assemble.py)"""
import json,sys
TY={'sukhumvit':0,'silom':0,'gold':0,'arl':0,'apm':0}
def make(path):
    d=json.load(open(path,encoding='utf-8'));out=[]
    for l in sorted(d['lines'],key=lambda x:not x.get('preRevenue')):
        tr=l['track'];xy=[];ug=[];i0=None
        for i,p in enumerate(tr):
            xy+= [round(p[0],5),round(p[1],5)]
            u=len(p)>3 and p[3]=='underground'
            if u and i0 is None:i0=i
            if not u and i0 is not None:ug.append([i0,i-1]);i0=None
        if i0 is not None:ug.append([i0,len(tr)-1])
        sts=[[s.get('nameTh') or s['name'],s['name'],round(s['position'][1],5),round(s['position'][0],5)] for s in l['stations']]
        ty=TY.get(l['key'],2 if l['key'].startswith('red') else 1)
        out.append([l['key'],l['nameTh'],l['name'],l['color'],1 if l.get('preRevenue') else 0,xy,ug,sts,ty])
    return out
if __name__=='__main__':
    D=json.load(open('data2.json',encoding='utf-8'));D['N']=make('tools/network.json')
    json.dump(D,open('data2.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'));print('lines',len(D['N']))
