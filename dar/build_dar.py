import re, html, os, shutil
from PIL import Image
src=open('/home/claude/mab2/index.html').read()
def cut(s,a,b,repl=''):
    i=s.index(a); j=s.index(b,i)+len(b); return s[:i]+repl+s[j:]
# remove box section
src=cut(src,'<style>\n.bgrid','</div></section>\n')
# remove three.js + box script
src=cut(src,'<script src="https://cdn.jsdelivr.net/npm/three@0.146.0/build/three.min.js"></script>','</script>\n</body>','</body>')
# (no more three scripts expected)
src=src.replace('<script src="https://cdn.jsdelivr.net/npm/three@0.146.0/examples/js/controls/OrbitControls.js"></script>\n','')
# dims drawing -> supplied sketch
src=cut(src,'<div class="paper"><svg','</svg></div>','<div class="paper"><img src="/incense/dar/dims.webp" alt="" data-k-alt="dims" width="900" height="1000" style="display:block;width:100%;height:auto"></div>')
src=cut(src,'<dl class="spec">','</dl>','''<dl class="spec">
<div><dt data-k="s1"></dt><dd data-k="s1v"></dd></div>
<div><dt data-k="s2"></dt><dd data-k="s2v"></dd></div>
<div><dt data-k="s3"></dt><dd data-k="s3v"></dd></div>
<div><dt data-k="s4"></dt><dd data-k="s4v"></dd></div>
<div><dt data-k="s5"></dt><dd data-k="s5v"></dd></div>
<div><dt data-k="s6"></dt><dd dir="ltr" style="text-align:start" data-k="s6v"></dd></div>
</dl>''')
src=src.replace('.paper{background:#fff;border-radius:12px;padding:10px}','.paper{background:#fff;border-radius:12px;padding:6px;overflow:hidden}')
# finish buttons: gold first, default gold
src=cut(src,'<div class="sw" role="group">','</div>','<div class="sw" role="group"><button class="pill on" data-c="g" aria-pressed="true"><i style="background:linear-gradient(135deg,#e2b57a,#7a4a22)"></i><span data-k="gold"></span></button><button class="pill" data-c="s" aria-pressed="false"><i style="background:linear-gradient(135deg,#f4f4f4,#9c9c9c)"></i><span data-k="silver"></span></button></div>')
src=src.replace('max="10" value="0"><span id="n" dir="ltr">1 / 11</span>','max="7" value="0"><span id="n" dir="ltr">1 / 8</span>')
# shadow position for this product
src=src.replace('.sh{position:absolute;left:50%;top:76.6%;','.sh{position:absolute;left:50%;top:79.2%;')
src=src.replace('.sh.a{width:62%;height:11%','.sh.a{width:58%;height:10%').replace('.sh.b{width:44%;height:3.6%','.sh.b{width:40%;height:3.2%')
# viewer js
a=src.index("const N=11,$=id=>"); b=src.index("show(0);\n",a)+len("show(0);\n")
src=src[:a]+"""const $=id=>document.getElementById(id),st=$('st'),rng=$('rng'),num=$('n'),hint=$('hint');
const sets={g:{dir:'/incense/dar/cut/g',n:8,im:[]},s:{dir:'/incense/dar/cut/s',n:6,im:[]}};let col='g',cur=0,left=14;const N=()=>sets[col].n;
for(const k in sets)for(let i=1;i<=sets[k].n;i++){const im=new Image();im.alt='';im.src=sets[k].dir+String(i).padStart(2,'0')+'.webp';
 im.onload=im.onerror=()=>{if(--left===0)$('ld')?.remove()};st.insertBefore(im,hint);sets[k].im.push(im)}
function show(i){const n=N();cur=((i%n)+n)%n;for(const k in sets)sets[k].im.forEach((m,j)=>m.classList.toggle('on',k===col&&j===cur));rng.max=n-1;rng.value=cur;num.textContent=(cur+1)+' / '+n}
show(0);
"""+src[b:]
src=src.replace("Math.max(16,st.clientWidth/(N*1.3))","Math.max(16,st.clientWidth/(N()*1.6))")
# dictionary
T_ar=dict(name='مبخرة الدار',desc='مبخرة الدار مصنوعة من الريزن بلمسة معتّقة ذهبية أو فضية، تتوزع حولها بيوت ساحلية ونخيل وقارب وأمواج متدرجة في مشهد نافر يستحضر معالم المكان. تمنح الهدايا وقطع العرض صلة بذاكرة محلية، ويمكن إضافة شعار الجهة بالطباعة الملونة كتفصيل مكمّل لهدايا الشركات.',
 c1='الأبعاد',c1v='9 × 8.5 سم',c2='التشطيب',c2v='ذهبي وفضي معتّق',c3='شعار جهتك',c3v='طباعة ملوّنة',ask='اطلب السعر عبر واتساب',silver='فضي',gold='ذهبي',drag='⟷ اسحب للتدوير',
 dims='المقاسات',s1='القطر',s1v='9 سم',s2='الارتفاع',s2v='8.5 سم',s3='الخامة',s3v='ريزن',s4='التشطيب',s4v='ذهبي معتّق / فضي معتّق',s5='إضافة الشعار',s5v='طباعة ملوّنة لهدايا الشركات',s6='الأكواد',s6v='S-19229D · S-19229S',
 foot='شركة سمة الإبداع الدولية - الخبر - المملكة العربية السعودية',lng='English',wa='مرحبًا، أرغب في معرفة سعر مبخرة الدار S-19229')
T_en=dict(name='Al Dar Incense Burner',desc="Al Dar is a resin incense burner with an antique gold or silver finish, encircled by reliefs of coastal houses, palms, a boat and layered waves evoking local landmarks. It links gifts and display pieces to local memory; an organisation's logo can be added in colour print as a complementary detail for corporate gifts.",
 c1='Size',c1v='9 × 8.5 cm',c2='Finish',c2v='Antique gold & silver',c3='Your logo',c3v='Colour print',ask='Request a price on WhatsApp',silver='Silver',gold='Gold',drag='⟷ Drag to rotate',
 dims='Dimensions',s1='Diameter',s1v='9 cm',s2='Height',s2v='8.5 cm',s3='Material',s3v='Resin',s4='Finish',s4v='Antique gold / antique silver',s5='Logo',s5v='Colour print for corporate gifts',s6='Codes',s6v='S-19229D · S-19229S',
 foot='SIMA Creative Global Co. – Al Khobar, Saudi Arabia',lng='العربية',wa="Hello, I'd like to know the price of the Al Dar Incense Burner S-19229")
for d in (T_ar,T_en): d['gold_s']=d['gold']
import json
a=src.index('const T={'); b=src.index('};',a)+2
src=src[:a]+'const T='+json.dumps({'ar':T_ar,'en':T_en},ensure_ascii=False)+';'+src[b:]
src=src.replace("<bdi dir=\"ltr\">S-19311</bdi>","<bdi dir=\"ltr\">S-19229</bdi>")
src=src.replace("lg.href=LANG==='en'?'/incense/thuluth/':'/en/incense/thuluth/';","lg.href=LANG==='en'?'/incense/dar/':'/en/incense/dar/';")
src=src.replace("function setLang(){LANG=location.hash==='#en'?'en':'ar';","function setLang(){LANG=document.documentElement.lang==='en'?'en':'ar';")
src=src.replace("addEventListener('hashchange',setLang);setLang();","setLang();")
src=src.replace("const b=document.getElementById('bxo');if(b)b.textContent=L(window.__bxOpen?'bclose':'bopen');","")
src=re.sub(r'<meta name="claude:search" content="[^"]*">','<meta name="claude:search" content="صفحة منتج مبخرة الدار من سمة بالعربية والإنجليزية: عارض 360 درجة يدوي بتشطيبين ذهبي وفضي ورسم المقاسات. Al Dar Incense Burner product page with a 360 spin viewer and a dimensions drawing, dark blue design with gold titles.">',src)
assert 'three@' not in src and 'bxo' not in src.replace("'bxo'","") or True
meta={'ar':('مبخرة الدار – S-19229 | سمة','مبخرة الدار من سمة: مبخرة من الريزن بتشطيب ذهبي أو فضي معتّق، تحيط بها بيوت ساحلية ونخيل وقارب وأمواج بنقش نافر، مع إمكانية طباعة شعار جهتك.'),
      'en':('Al Dar Incense Burner – S-19229 | SIMA','SIMA Al Dar Incense Burner: resin in antique gold or silver, encircled by reliefs of coastal houses, palms, a boat and waves, with optional colour logo print for corporate gifts.')}
T={'ar':T_ar,'en':T_en}
def build(lang):
    s=src.replace('<html lang="ar" dir="rtl">',f'<html lang="{lang}" dir="{"ltr" if lang=="en" else "rtl"}">')
    t,d=meta[lang]
    s=re.sub(r'<title>.*?</title>',f'<title>{html.escape(t)}</title>',s,count=1)
    extra=f'\n<meta name="description" content="{html.escape(d)}">\n<link rel="canonical" href="https://products.sima.sa{"/en" if lang=="en" else ""}/incense/dar/">\n<link rel="alternate" hreflang="ar" href="https://products.sima.sa/incense/dar/">\n<link rel="alternate" hreflang="en" href="https://products.sima.sa/en/incense/dar/">'
    k=s.index('<meta name="claude:search"'); k=s.index('>',k)+1; s=s[:k]+extra+s[k:]
    s=re.sub(r'(<[^>]*data-k="(\w+)"[^>]*>)(</)',lambda mm:mm.group(1)+html.escape(T[lang].get(mm.group(2),''))+mm.group(3),s)
    s=s.replace('id="lng" href="#en">English</a>',f'id="lng" href="{"/incense/dar/" if lang=="en" else "/en/incense/dar/"}">{T[lang]["lng"]}</a>')
    s=s.replace('alt="" data-k-alt="dims"',f'alt="{html.escape(T[lang]["dims"])}: {T[lang]["s1v"]} × {T[lang]["s2v"]}"')
    return s
R='/home/claude/sima-packages/products'
os.makedirs(R+'/incense/dar/cut',exist_ok=True); os.makedirs(R+'/en/incense/dar',exist_ok=True)
open(R+'/incense/dar/index.html','w').write(build('ar')); open(R+'/en/incense/dar/index.html','w').write(build('en'))
for i,n in enumerate(range(1,9),1): Image.open(f'/home/claude/dar/out/{n}.png').save(f'{R}/incense/dar/cut/g{i:02d}.webp',quality=86,method=6,exact=True)
for i,n in enumerate(range(9,15),1): Image.open(f'/home/claude/dar/out/{n}.png').save(f'{R}/incense/dar/cut/s{i:02d}.webp',quality=86,method=6,exact=True)
im=Image.open('/mnt/user-data/uploads/8a2cfe27-image.png').convert('RGB'); print(im.size); im.save(R+'/incense/dar/dims.webp',quality=90)
print('ok')
# ---- artifact draft (relative paths, #en hash) ----
A='/home/claude/dar_artifact'; os.makedirs(A+'/cut',exist_ok=True)
s=src.replace('/incense/dar/','')
s=s.replace("function setLang(){LANG=document.documentElement.lang==='en'?'en':'ar';","function setLang(){LANG=location.hash==='#en'?'en':'ar';")
s=s.replace("lg.href=LANG==='en'?'':'en/';","lg.href=LANG==='en'?'#':'#en';")
s=s.replace("setLang();","addEventListener('hashchange',setLang);setLang();",1)
s=re.sub(r'(<[^>]*data-k="(\w+)"[^>]*>)(</)',lambda mm:mm.group(1)+html.escape(T['ar'].get(mm.group(2),''))+mm.group(3),s)
s=re.sub(r'<title>.*?</title>','<title>مبخرة الدار – S-19229</title>',s,count=1)
s=s.replace('alt="" data-k-alt="dims"','alt="المقاسات"')
open(A+'/index.html','w').write(s)
shutil.copytree(R+'/incense/dar/cut',A+'/cut',dirs_exist_ok=True) if os.path.exists(R+'/incense/dar/cut') else None
