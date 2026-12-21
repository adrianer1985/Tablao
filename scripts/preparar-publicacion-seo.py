#!/usr/bin/env python3
"""Build the reviewed design for the final domain. Does not upload or change hosting."""
from pathlib import Path
from html.parser import HTMLParser
from html import escape, unescape
import json, re, shutil, zipfile
ROOT = Path(__file__).resolve().parents[1]
DOMAIN = 'https://tablaoflamencoportatil.com'
OUT = ROOT / 'produccion-seo'
URLS = {'es': DOMAIN+'/', 'en': DOMAIN+'/en/', 'fr': DOMAIN+'/fr/'}
SOURCES = {'es':'boceto-4-taller.html','en':'boceto-4-taller-en.html','fr':'boceto-4-taller-fr.html'}
class FAQParser(HTMLParser):
    def __init__(self):
        super().__init__(); self.details=False; self.summary=False; self.q=[]; self.a=[]; self.items=[]
    def handle_starttag(self,tag,attrs):
        if tag=='details':self.details=True;self.q=[];self.a=[]
        if self.details and tag=='summary':self.summary=True
    def handle_endtag(self,tag):
        if tag=='summary':self.summary=False
        if tag=='details':
            self.items.append({'@type':'Question','name':' '.join(self.q),'acceptedAnswer':{'@type':'Answer','text':' '.join(self.a)}})
            self.details=False
    def handle_data(self,data):
        if self.details and data.strip():(self.q if self.summary else self.a).append(data.strip())

def graph(html, lang):
    parser=FAQParser();parser.feed(html)
    models=[('Karmen',398,'150 × 100 cm','75 × 100 cm',13.5,'karmen.jpg'),('Peter',316,'120 × 100 cm','60 × 100 cm',11.3,'peter.jpg'),('Lola',215,'100 × 75 cm','50 × 75 cm',7.5,'lola.jpg')]
    catalog=[]
    terms={
      'es':('Tablao flamenco plegable','Abierto','Cerrado','Tablero fenólico de abedul de 9 capas y 12 mm, con capa antideslizante.'),
      'en':('Folding flamenco dance floor','Open','Folded','12 mm, nine-layer phenolic birch plywood with a non-slip surface.'),
      'fr':('Plancher de flamenco pliable','Ouvert','Plié','Contreplaqué de bouleau filmé phénolique de 9 plis et de 12 mm, avec surface antidérapante.')}
    name,opened,closed,material=terms[lang]
    for i,(model,price,open_size,folded,weight,image) in enumerate(models,1):
        catalog.append({'@type':'ListItem','position':i,'item':{
          '@type':'Product','name':name+' '+model,'url':URLS[lang]+'#modelos',
          'image':DOMAIN+'/assets/'+image,'description':material,
          'brand':{'@type':'Brand','name':'Tablao Flamenco Portátil'},
          'manufacturer':{'@id':DOMAIN+'/#organization'},'material':material,
          'weight':{'@type':'QuantitativeValue','value':weight,'unitCode':'KGM'},
          'additionalProperty':[{'@type':'PropertyValue','name':opened,'value':open_size},{'@type':'PropertyValue','name':closed,'value':folded}],
          'offers':{'@type':'Offer','price':str(price),'priceCurrency':'EUR','url':URLS[lang]+'#modelos','seller':{'@id':DOMAIN+'/#organization'}}}})
    title=unescape(re.search(r'<title>(.*?)</title>',html).group(1))
    return {'@context':'https://schema.org','@graph':[
      {'@type':'Organization','@id':DOMAIN+'/#organization','name':'Tablao Flamenco Portátil','url':DOMAIN+'/',
       'logo':DOMAIN+'/assets/logo-aprobado.jpg','telephone':'+34691178977','email':'tarimaflamenca@gmail.com',
       'founder':{'@id':DOMAIN+'/#richard'},'sameAs':['https://www.instagram.com/tablaoflamencoportatil/','https://www.facebook.com/TablaosPortatilesyTarimasFlamencas/','https://www.tiktok.com/@tablaoflamencoportatil']},
      {'@type':'Person','@id':DOMAIN+'/#richard','name':'Richard Jiménez','worksFor':{'@id':DOMAIN+'/#organization'}},
      {'@type':'WebSite','@id':DOMAIN+'/#website','name':'Tablao Flamenco Portátil','url':DOMAIN+'/', 'publisher':{'@id':DOMAIN+'/#organization'},'inLanguage':['es','en','fr']},
      {'@type':'CollectionPage','@id':URLS[lang]+'#webpage','url':URLS[lang],'name':title,'inLanguage':lang,'isPartOf':{'@id':DOMAIN+'/#website'},'about':{'@id':DOMAIN+'/#organization'},'mainEntity':{'@id':URLS[lang]+'#catalog'}},
      {'@type':'ItemList','@id':URLS[lang]+'#catalog','itemListElement':catalog},
      {'@type':'FAQPage','@id':URLS[lang]+'#faq','inLanguage':lang,'mainEntity':parser.items}
    ]}

OUT.mkdir(exist_ok=True)
assets=set()
for lang, source in SOURCES.items():
    s=(ROOT/source).read_text()
    s=re.sub(r'<link rel="alternate"[^>]*>','',s)
    s=s.replace('content="noindex,follow"','content="index,follow,max-image-preview:large"')
    for code,file in SOURCES.items():s=s.replace('href="'+file+'"','href="'+URLS[code]+'"')
    # Public launch copy should not call itself a draft.
    s=s.replace('Richard Jiménez · Boceto Taller vivo','Richard Jiménez · Tablao Flamenco Portátil').replace('Richard Jiménez · The living workshop design','Richard Jiménez · Tablao Flamenco Portátil').replace('Richard Jiménez · Maquette L’atelier vivant','Richard Jiménez · Tablao Flamenco Portátil')
    title=re.search(r'<title>(.*?)</title>',s).group(1)
    desc=re.search(r'<meta name="description" content="([^"]*)"',s).group(1)
    alt=''.join('<link rel="alternate" hreflang="'+code+'" href="'+url+'">' for code,url in {**URLS,'x-default':URLS['es']}.items())
    locale={'es':'es_ES','en':'en_GB','fr':'fr_FR'}[lang]
    metadata=(f'<link rel="canonical" href="{URLS[lang]}">'+alt+
        f'<meta property="og:type" content="website"><meta property="og:site_name" content="Tablao Flamenco Portátil"><meta property="og:title" content="{escape(unescape(title),quote=True)}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{URLS[lang]}"><meta property="og:locale" content="{locale}"><meta property="og:image" content="{DOMAIN}/assets/portada-alta-calidad.jpg"><meta name="twitter:card" content="summary_large_image">'+
        '<script type="application/ld+json">'+json.dumps(graph(s,lang),ensure_ascii=False).replace('</','<\\/')+'</script>')
    styles=re.findall(r'<link rel="stylesheet"[^>]*>',s)
    s=re.sub(r'<link rel="stylesheet"[^>]*>','',s)
    # Put all metadata and styles inside a valid head, before the document body.
    split=s.index('<aside')
    start=s[:split].replace(f'<html lang="{lang}" data-design="taller">',f'<html lang="{lang}" data-design="taller"><head>',1)
    body=s[split:].removesuffix('</html>')
    s=start+''.join(styles)+metadata+'</head><body>'+body+'</body></html>'
    assets.update(re.findall(r'(?:src|href)="assets/([^"]+)"',s))
    s=re.sub(r'((?:src|href)=")assets/',r'\1/assets/',s)
    path=OUT/({'es':'index.html','en':'en/index.html','fr':'fr/index.html'}[lang]);path.parent.mkdir(parents=True,exist_ok=True);path.write_text(s)
for name in assets:
    dest=OUT/'assets'/name;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(ROOT/'assets'/name,dest)
(OUT/'robots.txt').write_text('User-agent: *\nAllow: /\n\nUser-agent: OAI-SearchBot\nAllow: /\n\nSitemap: '+DOMAIN+'/sitemap.xml\n')
(OUT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+url+'</loc></url>' for url in URLS.values())+'</urlset>\n')
if (ROOT/'assets/favicon-tablao-v1.ico').is_file():
    shutil.copyfile(ROOT/'assets/favicon-tablao-v1.ico', OUT/'favicon.ico')
with zipfile.ZipFile(ROOT/'tablao-produccion-seo.zip','w',zipfile.ZIP_DEFLATED) as z:
    for p in OUT.rglob('*'):
        if p.is_file():z.write(p,p.relative_to(OUT))
print('Prepared:',OUT,'—',len(assets),'assets. No hosting or DNS changed.')
