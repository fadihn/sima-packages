"""Put the approved pages into a checkout of `main`, ready to review and commit. It never commits or pushes.

Run only after Fadi says «ارفعها»:  python3 tools/build_site.py <main checkout>
- products/ is rebuilt from the page folders here (products.sima.sa); folders in KEEP are made elsewhere and stay as they are on main
- kunooz/ is removed from packages.sima.sa, and its old addresses redirect to the new page
"""
import pathlib, shutil, sys
ROOT = pathlib.Path(__file__).resolve().parents[1]
PAGES = {'': 'home/page', 'incense/dar': 'dar/page', 'incense/thuluth': 'thuluth/page', 'kunooz': 'kunooz/page'}
KEEP = {'nomas'}
PRODUCTS = '''/en /#en 301
/en/ /#en 301
/en/incense/thuluth /incense/thuluth/#en 301
/en/incense/thuluth/ /incense/thuluth/#en 301
'''
NEW = 'https://products.sima.sa/kunooz/'
PACKAGES = f'''/kunooz {NEW} 301
/kunooz/ {NEW} 301
/kunooz/en {NEW}#en 301
/kunooz/en.html {NEW}#en 301
/kunooz/* {NEW} 301
'''
def main(dest):
    dest = pathlib.Path(dest).resolve()
    if dest == ROOT or not (dest / 'products').is_dir() or (dest / 'home').exists():
        sys.exit(f'{dest} is not a checkout of main')
    if (dest / '_redirects').exists() and (dest / '_redirects').read_text() != PACKAGES:
        sys.exit('main already has a _redirects file: merge it by hand')
    for old in (dest / 'products').iterdir():
        if old.name in KEEP: continue
        shutil.rmtree(old) if old.is_dir() else old.unlink()
    for path, src in PAGES.items():
        shutil.copytree(ROOT / src, dest / 'products' / path, dirs_exist_ok=True)
    (dest / 'products/_redirects').write_text(PRODUCTS)
    shutil.rmtree(dest / 'kunooz', ignore_errors=True)
    (dest / '_redirects').write_text(PACKAGES)
if __name__ == '__main__':
    main(sys.argv[1])
