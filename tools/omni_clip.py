#!/usr/bin/env python3
"""Image-to-video clip with Gemini Omni 1.2 Flash (Interactions API). omni_clip.py in.jpg out.mp4 "motion prompt"   (~$0.07/s at 720p)"""
import json,base64,sys,urllib.request
img,out,prompt=sys.argv[1:4]
body={'model':'gemini-omni-1.2-flash','input':[{'type':'text','text':prompt+" Keep the exact art style, characters and composition of this illustration. Vertical 9:16, about 6 seconds. No text, no letters, no dialogue."},{'type':'image','data':base64.b64encode(open(img,'rb').read()).decode(),'mime_type':'image/jpeg'}],'response_modalities':['video']}
r=urllib.request.Request('https://generativelanguage.googleapis.com/v1beta/interactions',data=json.dumps(body).encode(),headers={'Content-Type':'application/json','x-goog-api-key':'proxy-injected','Api-Revision':'2026-05-20'})
try:d=json.load(urllib.request.urlopen(r,timeout=900))
except urllib.error.HTTPError as e:print('HTTP',e.code,e.read().decode()[:600]);sys.exit(1)
def walk(o):
  if isinstance(o,dict):
    if isinstance(o.get('data'),str) and len(o['data'])>1000 and 'video' in str(o.get('mime_type','video')): open(out,'wb').write(base64.b64decode(o['data']));return True
    return any(walk(v) for v in o.values())
  if isinstance(o,list): return any(walk(v) for v in o)
  return False
print('saved' if walk(d.get('steps')) else 'no video',out,d.get('usage',{}).get('total_output_tokens'))
