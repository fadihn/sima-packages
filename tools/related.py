"""Insert a 'related products' card section before <footer> in SIMA product pages."""
from PIL import Image
CSS = '''<style>
.rel{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(240px,100%),1fr));gap:18px;margin-top:16px}
.rc{display:block;text-decoration:none;color:var(--ink);background:var(--card);border:1px solid var(--line);border-radius:14px;overflow:hidden;box-shadow:0 0 22px rgba(51,85,173,.32);transition:transform .2s}
.rc:hover{transform:translateY(-3px)}.rc:focus-visible{outline:3px solid var(--gold);outline-offset:3px}
.rc .im{background:radial-gradient(circle at 50% 45%,#2b3f6b,#141e2e 70%);aspect-ratio:11/10}
.rc img{display:block;width:100%;height:100%;object-fit:contain}
.rc .tx{padding:12px 16px 16px}.rc b{display:block;color:var(--gold);font-size:18px}
.rc bdi{display:inline-block;color:var(--mute);font-size:13px;margin-top:2px}.rc span{display:block;margin-top:8px;color:var(--lab);font-weight:700;font-size:14px}
</style>
'''
def thumb(src, dst):
    im = Image.open(src); im.thumbnail((440, 400)); im.save(dst, 'WEBP', quality=86)
def section(title, name, code, img, href, cta, dk=None):
    k = (lambda x: f' data-k="{x}"') if dk else (lambda x: '')
    return (CSS + f'<section class="sec"><div class="wrap">\n<h2{k("rel")}>{title}</h2>\n<div class="rel">'
            f'<a class="rc" id="relA" href="{href}"><div class="im"><img src="{img}" alt="" width="440" height="400" loading="lazy"></div>'
            f'<div class="tx"><b{k("relN")}>{name}</b><bdi dir="ltr">{code}</bdi><span{k("relC")}>{cta}</span></div></a>'
            '</div>\n</div></section>\n\n')
def insert(html, sec):
    assert '<footer' in html and 'class="rel"' not in html
    return html.replace('<footer', sec + '<footer', 1)
