#!/usr/bin/env python3
"""Generate optional hu-HU neural voice files using third-party edge-tts.
Requires internet access. Check provider terms before public/commercial use.
"""
import asyncio, json, pathlib, hashlib
try:
 import edge_tts
except ImportError:
 raise SystemExit('Missing dependency: install edge-tts in your Python environment')
ROOT=pathlib.Path(__file__).resolve().parent
PHRASES=json.loads((ROOT/'phrases.json').read_text(encoding='utf-8'))
def voice_id(s):
 h=2166136261
 for b in s.strip().encode('utf-8'):
  h=(h^b)*16777619 & 0xffffffff
 return f'{h:08x}'
async def main():
 manifest={}
 for i,text in enumerate(PHRASES,1):
  stem=voice_id(text)
  # Select female by default; customize the character voice assignment later.
  voice='hu-HU-NoemiNeural'
  files={}
  for key,rate in [('normal','+0%'),('slow','-25%')]:
   name=f'{stem}_{key}.mp3';out=ROOT/name
   if not out.exists() or out.stat().st_size<1000:
    await edge_tts.Communicate(text,voice,rate=rate).save(str(out))
   if out.stat().st_size<1000:raise RuntimeError('Invalid MP3: '+name)
   files[key]=name
  manifest[stem]=files
  print(f'{i}/{len(PHRASES)}: {text}')
 (ROOT/'manifest.js').write_text('window.BUDAPEST_VOICE_ASSETS = '+json.dumps(manifest,ensure_ascii=False,indent=2)+';\n',encoding='utf-8')
 print('Finished. Review Hungarian pronunciation before publishing.')
asyncio.run(main())
