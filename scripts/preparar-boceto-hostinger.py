#!/usr/bin/env python3
"""Package the latest three-language design for /boceto without changing the domain root."""
from pathlib import Path
import re, shutil, zipfile
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'hostinger-boceto'
OUT.mkdir(exist_ok=True)
files={'es':'boceto-4-taller.html','en':'boceto-4-taller-en.html','fr':'boceto-4-taller-fr.html'}
urls={'es':'/boceto/','en':'/boceto/en/','fr':'/boceto/fr/'}
assets=set()
for lang,source in files.items():
 s=(ROOT/source).read_text()
 # Keep the draft non-indexable and all links within the preview directory.
 assert '<meta name="robots" content="noindex,follow">' in s
 s=re.sub(r'<link rel="alternate"[^>]*>','',s)
 for code,file in files.items():s=s.replace('href="'+file+'"','href="'+urls[code]+'"')
 assets.update(re.findall(r'(?:src|href)="assets/([^"]+)"',s))
 s=re.sub(r'((?:src|href)=")assets/',r'\1/boceto/assets/',s)
 styles=re.findall(r'<link rel="stylesheet"[^>]*>',s)
 s=re.sub(r'<link rel="stylesheet"[^>]*>','',s)
 cut=s.index('<aside');head=s[:cut].replace(f'<html lang="{lang}" data-design="taller">',f'<html lang="{lang}" data-design="taller"><head>',1)
 s=head+''.join(styles)+'</head><body>'+s[cut:].removesuffix('</html>')+'</body></html>'
 p=OUT/({'es':'index.html','en':'en/index.html','fr':'fr/index.html'}[lang]);p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s)
for name in assets:
 p=OUT/'assets'/name;p.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(ROOT/'assets'/name,p)
# This only applies to /boceto; do not install a robots.txt at the domain root.
(OUT/'.htaccess').write_text('DirectoryIndex index.html\n<IfModule mod_headers.c>\nHeader set X-Robots-Tag "noindex, follow"\n</IfModule>\n')
if (ROOT/'assets/favicon-tablao-v1.ico').is_file():
    shutil.copyfile(ROOT/'assets/favicon-tablao-v1.ico', OUT/'favicon.ico')
with zipfile.ZipFile(ROOT/'tablao-boceto-hostinger.zip','w',zipfile.ZIP_DEFLATED) as z:
 for p in OUT.rglob('*'):
  if p.is_file():z.write(p,p.relative_to(OUT))
print('Built preview package:',len(assets),'assets; root index, en/index, fr/index; all noindex.')
