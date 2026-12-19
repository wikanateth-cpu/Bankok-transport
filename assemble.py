import re
t=open('tools/template.html',encoding='utf-8').read()
x=t.replace('/*DATA*/',open('data2.json',encoding='utf-8').read())
x=re.sub(r'(<link rel="icon" type="image/png" sizes="64x64" href=")data:[^"]*"',r'\1favicon.png"',x)
x=re.sub(r'<link rel="apple-touch-icon" href="data:[^"]*">','<link rel="apple-touch-icon" href="apple-touch-icon.png">\n<link rel="manifest" href="manifest.webmanifest">',x)
m='<script>\nconst D='
x=x.replace(m,'<script src="config.js"></script>\n'+m,1)
open('index.html','w',encoding='utf-8').write(x)
print('index.html updated')
