"""Put the Nomas catalogue link (header link + section before the footer) into the four pages.
Run from any folder: python3 tools/nomas.py   Safe to run again: it replaces what it added before. Edit the text here, not in the pages."""
import pathlib, re
ROOT = pathlib.Path(__file__).resolve().parents[1]
A, Z = '<!-- nomas -->', '<!-- /nomas -->'
def two(ar, en): return f'data-ar="{ar}" data-en="{en}">{ar}'
# On phones the Kunooz header (.small) has no room beside its price button, so only the section shows there
CSS = '''<style>
.nm{padding-block:clamp(26px,4vw,48px)}
.nm .in{display:flex;align-items:center;gap:clamp(18px,3vw,34px);background:#12284a;border:1px solid var(--line);border-radius:16px;padding:clamp(18px,2.4vw,28px) clamp(18px,3vw,36px);color:var(--ink);text-align:start}
.nm img{display:block;height:auto;border-radius:6px}
.nm .cv{width:112px;flex:none;box-shadow:0 12px 30px rgba(0,0,0,.45);transform:rotate(-3deg)}
.nm .t{flex:1}.nm small{display:block;color:#f6b061;font-size:14px;font-weight:700}
.nm h2{font-size:clamp(22px,2.4vw,28px)!important;margin:2px 0 4px}
.nm p{margin:0;color:var(--mute);font-size:16px;max-width:34em}
.nm .btn{flex:none}
.nm.big .cv{width:clamp(150px,17vw,200px)}
.nm.big .t .btn{margin-top:20px}
.nm .pics{display:flex;gap:12px;flex:0 1 420px}.nm .pics img{flex:1 1 0;width:0;border-radius:10px}
@media(max-width:860px){.nm.big .in{flex-wrap:wrap}.nm.big .cv{width:112px}.nm.big .t{flex:1 1 130px}.nm .pics{flex:1 1 100%}}
@media(max-width:700px){.nm:not(.big) .in{flex-wrap:wrap}.nm:not(.big) .cv{width:84px}.nm:not(.big) .btn{flex:1 1 100%}.hd .nmh{padding-inline:12px}.hd .nmh.small{display:none}}
@media(max-width:380px){.hd{gap:6px}.hd .btn{padding-inline:10px}}
</style>
'''
# Nomas opens in the page's language (?lang=); in the drafts it opens in a new tab
JS = '''<script>{const f=()=>{const l=/(^#|-)en$/.test(location.hash)?'en':'ar',live=location.hostname==='products.sima.sa';
document.querySelectorAll('[data-nomas]').forEach(a=>{a.href=(live?'':'https://products.sima.sa')+'/nomas/?lang='+l;if(!live){a.target='_blank';a.rel='noopener'}});
document.querySelectorAll('.nmh,.nm [data-ar]').forEach(e=>e.textContent=e.dataset[l])};addEventListener('hashchange',f);f()}</script>
'''
HREF = 'data-nomas href="https://products.sima.sa/nomas/?lang=ar"'
def section(big, img):
    # Catalogue photos that show no customer's name or logo
    btn = f'<a class="btn line" {HREF} {two("تصفّح الكتالوج", "Browse the catalog")}</a>'
    pics = ''.join(f'<img src="{img}nomas-{c}.webp" alt="" width="360" height="508" loading="lazy">' for c in ('S-19061', 'S-19020', 'S-19225'))
    return (f'{A}{CSS}<section class="sec nm{" big" if big else ""}"><div class="wrap"><div class="in">'
            f'<img class="cv" src="{img}nomas-cover.webp" alt="" width="400" height="565" loading="lazy"><div class="t">'
            f'<small {two("كتالوج 2027", "2027 catalog")}</small><h2 {two("كتالوج نوماس", "Nomas catalog")}</h2>'
            f'<p {two("دروع وهدايا تذكارية من تصميم سمة وتصنيعها.", "Trophies and souvenirs, designed and made by SIMA.")}</p>'
            + (f'{btn}</div><div class="pics">{pics}</div>' if big else f'</div>{btn}')
            + f'</div></div></section>\n{JS}{Z}\n')
def put(page, before, big=False, img='', link_cls='btn line lng'):
    f = ROOT / page / 'index.html'; h = f.read_text()
    h = re.sub(re.escape(A) + '.*?' + re.escape(Z) + r'\n?', '', h, flags=re.S)
    h = re.sub(r'<a class="[^"]*\bnmh"[^>]*>[^<]*</a>', '', h)
    lng = re.search(r'<a class="[^"]*" id="lng"', h)
    h = h[:lng.start()] + f'<a class="{link_cls} nmh" {HREF} {two("كتالوج نوماس", "Nomas catalog")}</a>' + h[lng.start():]
    assert h.count(before) == 1, (page, before)
    f.write_text(h.replace(before, section(big, img) + before))
if __name__ == '__main__':
    put('home/page', '<section class="sec"><div class="wrap"><div class="store">', True, 'img/', 'btn line')
    put('dar/page', '<footer><div data-k="foot">')
    put('thuluth/page', '<footer><div data-k="foot">')
    put('kunooz/page', '<footer><div data-k="t47">', link_cls='btn line small')
