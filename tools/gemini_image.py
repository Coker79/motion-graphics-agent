import json,sys,base64,urllib.request
model,prompt,out,ar=sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4]
refs=sys.argv[5:]
parts=[{'text':prompt}]+[{'inline_data':{'mime_type':'image/png','data':base64.b64encode(open(r,'rb').read()).decode()}} for r in refs]
body={'contents':[{'parts':parts}],'generationConfig':{'responseModalities':['IMAGE'],'imageConfig':{'aspectRatio':ar}}}
r=urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent',data=json.dumps(body).encode(),headers={'Content-Type':'application/json','x-goog-api-key':'proxy-injected'})
try:d=json.load(urllib.request.urlopen(r,timeout=180))
except urllib.error.HTTPError as e:print(e.read().decode()[:500]);sys.exit(1)
for c in d.get('candidates',[]):
  for p in c['content']['parts']:
    if 'inlineData' in p: open(out,'wb').write(base64.b64decode(p['inlineData']['data']));print('saved',out,d.get('usageMetadata'));sys.exit(0)
print(json.dumps(d)[:500])
