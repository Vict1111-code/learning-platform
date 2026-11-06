#!/usr/bin/env python3
import hashlib, json, sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]/'curriculum/00-Piscines/piscine-js/quest-06-browser-dom-and-interaction'
folder=root/'alternate-official-versions'
manifest=json.loads((folder/'SOURCE-MANIFEST.json').read_text())
errors=[]
def sha(b): return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
for v in manifest['variants']:
  slug=v['slug']
  p=folder/slug/'README.md'
  body=p.read_text()
  separator='\n\n---\n\n## Reconstruction learning guide'
  if body.count(separator)!=1: errors.append(slug+' invalid guide boundary')
  elif sha(body.split(separator)[0].encode())!=v['readme']: errors.append(slug+' modified original statement')
  for name,expected in v['files'].items():
    file=folder/slug/name
    if not file.is_file() or sha(file.read_bytes())!=expected: errors.append(slug+'/'+name+' mismatch')
  if './'+slug+'/README.md' not in (folder/'README.md').read_text(): errors.append(slug+' missing index')
quest=(root/'README.md').read_text()
parent=(root.parent/'QUESTS.md').read_text()
if './alternate-official-versions/README.md' not in quest: errors.append('quest missing optional variant link')
if './quest-06-browser-dom-and-interaction/alternate-official-versions/README.md' not in parent: errors.append('parent missing optional variant link')
for e in errors: print('ERROR:',e)
print('Official DOM variants:',len(manifest['variants']),'errors:',len(errors))
sys.exit(bool(errors))
