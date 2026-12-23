import re, html, os, shutil
os.chdir('/home/claude/mab2')
src=open('index.html').read()
B='/incense/thuluth/'
rep=[("dir:'cut/f'",f"dir:'{B}cut/f'"),("dir:'cut/g'",f"dir:'{B}cut/g'"),("TL.load('box/'+n",f"TL.load('{B}box/'+n"),('<image href="sketch.webp"',f'<image href="{B}sketch.webp"')]
for a,b in rep:
    assert a in src,a; src=src.replace(a,b)
i=src.index("pending++;{const done=()=>{if(--pending===0)document.getElementById('bxl')?.remove();kick()};const sc=")
e="sc.onerror=done;document.body.appendChild(sc)}"; j=src.index(e,i)+len(e)
src=src[:i]+f"pending++;{{const done=()=>{{if(--pending===0)document.getElementById('bxl')?.remove();kick()}};new THREE.GLTFLoader().load('{B}box/burner.glb',g=>{{g.scene.traverse(o=>{{if(o.isMesh){{o.geometry.computeVertexNormals();cylUV(o.geometry);o.material=bM}}}});burner.add(g.scene);done()}},undefined,done)}}"+src[j:]
for a,b in [("function setLang(){LANG=location.hash==='#en'?'en':'ar';","function setLang(){LANG=document.documentElement.lang==='en'?'en':'ar';"),
 ("lg.href=LANG==='en'?'#':'#en';","lg.href=LANG==='en'?'/incense/thuluth/':'/en/incense/thuluth/';"),
 ("addEventListener('hashchange',setLang);setLang();","setLang();")]:
    assert a in src,a; src=src.replace(a,b)
m=re.search(r"const T=\{\s*ar:(\{.*?\}),\s*en:(\{.*?\})\};",src,re.S)
def parse(o):
    d={}
    for mm in re.finditer(r"(\w+):(?:'((?:[^'\\]|\\.)*)'|\"((?:[^\"\\]|\\.)*)\")",o):
        d[mm.group(1)]=(mm.group(2) if mm.group(2) is not None else mm.group(3)).replace("\\'","'")
    return d
T={'ar':parse(m.group(1)),'en':parse(m.group(2))}
meta={'ar':('مبخرة الثلث – S-19311 | سمة','مبخرة الثلث من سمة: مبخرة من الريزن بتشطيب فضي أو ذهبي معتّق، بنقوش الخط العربي بأسلوب خط الثلث، مع عرض 360 درجة وعلبة كرتونية بدرج.'),
      'en':('Thuluth Incense Burner – S-19311 | SIMA','SIMA Thuluth Incense Burner: a resin incense burner in antique silver or gold with Thuluth-style Arabic calligraphy, with a 360° view and a pull-out drawer box.')}
def build(lang):
    s=src.replace('<html lang="ar" dir="rtl">',f'<html lang="{lang}" dir="{"ltr" if lang=="en" else "rtl"}">')
    t,d=meta[lang]
    s=re.sub(r'<title>.*?</title>',f'<title>{html.escape(t)}</title>',s,count=1)
    extra=f'\n<meta name="description" content="{html.escape(d)}">\n<link rel="canonical" href="https://products.sima.sa{"/en" if lang=="en" else ""}/incense/thuluth/">\n<link rel="alternate" hreflang="ar" href="https://products.sima.sa/incense/thuluth/">\n<link rel="alternate" hreflang="en" href="https://products.sima.sa/en/incense/thuluth/">'
    k=s.index('<meta name="claude:search"'); k=s.index('>',k)+1; s=s[:k]+extra+s[k:]
    s=re.sub(r'(<[^>]*data-k="(\w+)"[^>]*>)(</)',lambda mm:mm.group(1)+html.escape(T[lang].get(mm.group(2),''))+mm.group(3),s)
    s=s.replace('id="lng" href="#en">English</a>','id="lng" href="#en">'+('العربية' if lang=='en' else 'English')+'</a>')
    s=s.replace('id="lng" href="#en">',f'id="lng" href="{"/incense/thuluth/" if lang=="en" else "/en/incense/thuluth/"}">')
    return s
R='/home/claude/sima-packages/products'
os.makedirs(R+'/incense/thuluth/box',exist_ok=True); os.makedirs(R+'/en/incense/thuluth',exist_ok=True)
open(R+'/incense/thuluth/index.html','w').write(build('ar'))
open(R+'/en/incense/thuluth/index.html','w').write(build('en'))
shutil.copytree('cut',R+'/incense/thuluth/cut',dirs_exist_ok=True)
shutil.copy('sketch.webp',R+'/incense/thuluth/sketch.webp')
for f in ['top.jpg','back.jpg','bottom.jpg','sideL.jpg','sideR.jpg','front.png','metal_g.jpg','metal_s.jpg','burner.glb']:
    shutil.copy('box/'+f,R+'/incense/thuluth/box/'+f)
open(R+'/_redirects','w').write('/ /incense/thuluth/ 302\n/en /en/incense/thuluth/ 302\n/en/ /en/incense/thuluth/ 302\n')
print('ok',len(T['ar']),len(T['en']))
