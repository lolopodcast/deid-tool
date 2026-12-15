"""Build the offline full version (OCR pack embedded) from index.html.  Usage: python3 build_offline.py [out.html]"""
import re, glob, sys
import os
HERE=os.path.dirname(os.path.abspath(__file__))
src=os.path.join(HERE,'index.html'); dst=sys.argv[1] if len(sys.argv)>1 else os.path.join(HERE,'DeID_offline.html')
ver=re.search(r'· (v[0-9.]+) ·',open(src,encoding='utf-8').read()).group(1)
s=open(src,encoding='utf-8').read(); data={}
for f in sorted(glob.glob(os.path.join(HERE,'ocr','dz-ocr-*.js'))):
    m=re.search(r'\["([a-z_]+#\d+)"\]="([A-Za-z0-9+/=]+)"',open(f).read()); data[m.group(1)]=m.group(2)
emb='<script>/* DeID offline full: OCR pack embedded */window.__DZOCR={'+','.join(f'"{k}":"{v}"' for k,v in data.items())+'};window.__DZOCR_EMBEDDED=true;</script>\n'
i=s.find('<script type="text/plain" id="dz-ocr-glue">'); s=s[:i]+emb+s[i:]
assert s.count(f'· {ver} ·')==1 and s.count(f'Version 2026.12.15 ({ver})')==1
s=s.replace(f'· {ver} ·',f'· {ver} 離線完整版 ·').replace(f'Version 2026.12.15 ({ver})',f'Version 2026.12.15 ({ver} offline full)')
open(dst,'w',encoding='utf-8').write(s); print('built',dst,round(len(s.encode())/1048576,1),'MB')
