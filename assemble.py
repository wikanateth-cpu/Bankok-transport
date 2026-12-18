t=open('tools/template.html',encoding='utf-8').read()
open('index.html','w',encoding='utf-8').write(t.replace('/*DATA*/',open('data2.json',encoding='utf-8').read()))
print('index.html updated')
