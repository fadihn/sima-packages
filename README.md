# SIMA featured products: handoff (Dec 23, 2026)

This `work` branch holds the working files for the SIMA featured-products project. **The site went live on Dec 23, 2026** (Fadi said «ارفعهم على الموقع»). This branch itself is not deployed: both Cloudflare Pages projects build only from `main` and preview deployments are off.

Talk to Fadi in Jordanian Arabic. Page text is Modern Standard Arabic (فصحى), with an English version. Propose changes before making them. Folder and file names are always in English.

## Where things stand

| Page | Draft (claude.ai artifact, public link) | Live site |
|---|---|---|
| Al Dar Incense Burner (مبخرة الدار) S-19229 / VIP S-19228 | https://claude.ai/artifact/5L7E42BgZUrqECg6FQqT3J | products.sima.sa/incense/dar/ (live Dec 23) |
| Thuluth Incense Burner (مبخرة الثلث) S-19311 | https://claude.ai/artifact/5Saw3R6snn2NPJiaspSNbR | products.sima.sa/incense/thuluth/ (live Dec 23) |
| Products home + Heritage gifts (هدايا تراثية) | https://claude.ai/artifact/SbDbnXFru5aZ5a5xhD1cue (private) | products.sima.sa/ (live Dec 23) |
| Al Dar box alone (internal, private) | https://claude.ai/artifact/CTgfVC2Cmqt3TuCjBmgdQG | — |
| Kunooz (كنوز السعودية) S-19300 | https://claude.ai/artifact/Vr8M72VHmM8J2QkooRUg4w (private) | products.sima.sa/kunooz/ (live Dec 23) |

Artifact slugs: Dar `230f85c8-1a32-49ad-8689-9819150c669d`, Thuluth `23f70f61-1aac-4be6-8e00-1614d918be98`, Dar box `5cce4e8b-436b-4526-ad42-c0a46873836d`, products home `cf3b8500-e1da-4ce9-99f0-994860fa8859`, Kunooz `e99bdacf-37bc-478e-9ed2-ec6a58a26fd8`. Dar and Thuluth are shared as public, so republishing needs `shared_live: "public"` and the artifact title.

## Agreed plan (Fadi, Dec 23)

1. **products.sima.sa is a showcase for featured products only.** These are SIMA-designed or SIMA-made items, premium gifts and new products. The full catalogue stays in the store (simagifts.com / Odoo).
2. Structure:
   - **Home:** "New" and "Our pick" (اخترنا لكم) sections, plus collection cards (changed Dec 23, see "Products home page").
   - **Collection pages:** first collection is "Heritage gifts" (هدايا تراثية), holding the incense burners and Kunooz. Others will come later.
   - **Product pages:** "You may also like" is generated from the same collection.
3. **Data file:** one list of featured products with name, code, collection, tags, image and url. Home, collection pages and related cards are all built from it, so adding a product means adding one entry. A reusable skill (name starting with `sima-`) comes later.
4. **Build process:** build everything as artifacts first, then publish to products.sima.sa in one go, but only after Fadi says «ارفعها».
5. **Kunooz move:** Kunooz moves to products.sima.sa. Redirect packages.sima.sa/kunooz to the new address so لبيبة's links keep working. packages.sima.sa stays for welcome kits only.
6. Next steps: copy Kunooz into an artifact draft, then build the products home page and the Heritage gifts collection.

## Fixed rules for these pages

- **No prices anywhere on the pages.**
- **Al Dar text** comes from Fadi's Excel ("مبخرة الدار - Marketing Ver. Revised"). Keep the Excel wording, including «التعليب». The main description is the exception: Fadi gave a new one on Dec 23 (Eastern Province landmarks, Hasawi gypsum work, baghdeer houses, jalboot). Keep it word for word, except for the corrected spelling «الباقدير» / "Baghdeer"; the standard and VIP boxes share it.
  - Standard: 0.8 kg net, 1.4 kg with box; leather box 14.5 × 14.5 × 13 cm with product information and gift cards 8 × 10 cm (gift card size since changed by Fadi, see Gift card); UV print on the box lid, 11 × 11 cm.
  - VIP: box 22 × 14.5 × 12 cm with accessories (gold tongs); print area 17 × 11 cm; 2.2 kg total.
- **Codes:** the code under the name follows the selected finish: S-19229D (gold) / S-19229S (silver); VIP S-19228D / S-19228S. There is no codes row in the specs table.
- **Logo:** colour UV print on the box only, never on the burner.
- **Box linings:** velvet (مخمل), not suede. The Thuluth box is cardboard with no velvet.
- **Finish picker:** gold or silver is chosen in one place at the top of the page. The 3D burner inside the box follows that choice.
- **Bronze:** add it as a third finish once Fadi sends the photos.
- **Gift card (Fadi, Dec 23):** white acrylic, 2 mm, printed with the design as Fadi sent it (beige background). Standard box: 8 × 10 cm since Dec 27 (was 10 × 10), inside the lid in place of the pocket; image `box/tex/card-8x10.webp`. This change was published straight to `main` (commit 7cc64c8) by a session outside this project and copied back here the same day. VIP box: 8 × 10 cm, lying over the tongs; it rises with the burner so the tongs show (Fadi changed this from 12 × 12 in the lid). The lid pocket is hidden in both 3D boxes. The product information card is not shown in 3D; it is added at manufacturing.
  - Images: `dar/page/box/tex/card.webp` (standard) and `dar/page/vip/card.webp` (VIP). Added in the page code by `giftCard()` and the `gift` line in `window.BOX`; the GLB and the Blender builders still have the old pocket, which the page hides.
  - The opening sentence was corrected on the image to «تعبيرًا عن تقديرنا وامتناننا». The name and company are placeholders («الاسم الكريم», «اسم شركتكم»). The print file is Fadi's and still needs the same correction.
  - Standard: the burner rises less than modelled (`RISE`) so it does not hide the card. VIP: `poseGift()` ties the card to the burner's lift. In the model the tray opening is exactly 80 mm wide, so the card rests on the tray rim. Check: `tools/tests/t_card.js`.
- **Page titles:** «مبخرة الدار» / «Al Dar Incense Burner», with no code in the title.
- **English:** American spelling.

## Products home page

- `home/page/` is the full artifact: `index.html` (page and code), `products.json` (the data file) and `img/`.
- **Adding a product** means adding one entry to `products.json` plus its image (transparent background, trimmed). `tags`: `new` shows a «جديد» label on its card. `collection` puts it in that collection. `size` is the image width and height.
- The display at the top takes the first three products in the file. All stand on one floor line at the same height; a product with a wide image goes in the middle and gets a full-row card.
- **Kunooz is always shown in its case** (Fadi, Dec 23), never as separate models. Transparent image: `home/page/img/kunooz-case.webp`, cut from `kunooz/page/img/gal/closed.webp`. The name on the dedication plate is a generic sample and stays (Fadi, Dec 23).
- `url` is the address on products.sima.sa and `draft` is the one used everywhere else, so nothing changes in the page when it goes live.
- Views use the hash: none, `#en`, `#heritage`, `#heritage-en`.
- Layout (Dec 23): the display, then one section per collection with its product cards. Fadi: **all three products are designed and made by SIMA**, so the page says it once under the title and there is no «من صنع سمة» or «اخترنا لكم» section. When a second collection is added, each section shows three products and a link to its own page.
- Not yet confirmed by Fadi: the «جديد» label on the two burners.
- Fadi (Dec 23): all pages may appear on Google; «ذهبي» stays as the finish name on Al Dar; the store button works.
- Dec 24: Fadi asked for Thuluth in gold on the home page, to match the others. Live since Dec 24 with the new share picture (commit 8e41dfc on `main`). The Thuluth page itself still opens on silver.
- `img/share.jpg` is the WhatsApp/social preview picture and `img/icon.svg` the tab icon. The share picture must be remade when the first three products change.
- With all pages served at their planned live addresses locally, every link on the home page and the collection opened the right page in both languages.
- Check: `python3 tools/tests/t_home.py <out dir>`.

## Nomas catalogue links (draft, Dec 30)

- Fadi asked for links to the Nomas 2027 catalogue (products.sima.sa/nomas/) on the home page and the three product pages. **Not live: waits for «ارفعها».** The placement is Claude's suggestion, not yet confirmed: a «كتالوج نوماس» link in the header, and a section before the footer (larger on the home page, after the product cards).
- `tools/nomas.py` writes both into the four pages; change the text or look there and run it again. The link opens Nomas in the page's language (`?lang=ar` / `?lang=en`).
- On phones the Kunooz header has no room beside its price button, so only the section shows there.
- The home page pictures are catalogue photos without a customer's name or logo.
- The Nomas page is made outside this project and lives only on `main` (`products/nomas/`). `build_site.py` leaves it alone.
- Finish codes changed on `main` outside this project (commits 3f90d9c, 3a6ca25): -GD gold, -SL silver, -BZ bronze. Copied back here Dec 30; older code notes in this file (D/S/Z) are out of date. The live Al Dar WhatsApp message still says S-19229D / S; fixed in the draft.
- Check: `tools/tests/t_nomas.js`.

## Publishing

First published on Dec 23, 2026 (commits 67ef5ea and ae9e11a on `main`): the home page and all three products went to products.sima.sa, and Kunooz came off packages.sima.sa. **Every later update also needs Fadi's «ارفعها».** To publish one:

1. Check out `main` in a separate folder and run `python3 tools/build_site.py <that folder>` from this branch. It rebuilds `products/`, deletes `kunooz/`, and writes both `_redirects` files. It does not commit or push.
2. Review the diff. `main` can hold changes that this branch does not have: if the diff undoes anything, copy it back here first. Then commit and push to `main`. Both sites build from it: packages.sima.sa from the root, products.sima.sa from `products/`.
3. Open the live pages, the old Kunooz links (`packages.sima.sa/kunooz` and `/kunooz/en.html`) and the old Thuluth English link.

Checked live on Dec 23: every page and file, the links between them, the redirects, and the box opening by a press on all three products. The packages.sima.sa home page has no link to Kunooz, so nothing else changes there. The old Kunooz link opens the new page only once products.sima.sa has finished building, so check that first.

## Kunooz page (draft, Dec 23)

- `kunooz/page/` is the full artifact, copied from the live page (`kunooz/` on `main`), with the same design and Arabic text.
- Arabic and English are now one page (`#en`), like the other drafts. The live site has two files (`index.html`, `en.html`).
- Changed from the live page: added "You may also like" (Al Dar, Thuluth), American spelling, title without «سمة», gallery arrows fixed (they were reversed in Arabic), duplicate "Get a price" button removed in English, product code added to the WhatsApp message.
- The 3D model (`kunooz.json`) is unpacked inside the page because the claude.ai viewer blocks `fetch` of `data:` and `blob:` links. Keep `toGLB` and the `IMG_TEXTURES` plugin in `index.html`.
- Codes by finish (Fadi, Dec 27): S-19300D gold, S-19300S silver, S-19300Z bronze. The code on the page and in the WhatsApp message follows the chosen finish. Live since Dec 27 (commit 3f9815e on `main`). Cards on other pages keep the plain S-19300, as they do for Al Dar.
- Fadi (Dec 27): the numbered landmark buttons under the 3D box run left to right in Arabic too (1 on the left), matching the models in the case. The five name buttons under the photo gallery follow the same order (Claude's choice, told to Fadi). Live since Dec 27 (commit 8ef1a0e on `main`).
- Fadi (Dec 23): wherever Kunooz is shown on other pages, show it in its box. The related cards use `home/page/img/kunooz-case.webp`, on the same light blue background as the home page.
- The dedication plate keeps its name in all Kunooz photos: it is a generic sample name that shows a name goes there (Fadi, Dec 23). Do not remove it.
- Pressing the box opens and closes it, like the other product pages (Fadi, Dec 23). A tap during the landmarks tour only stops the tour; pressing a model opens its story.
- Check: `tools/tests/t_kunooz.js` (usage is on its first line).

## Folder map

- `dar/page/` is the full Al Dar artifact.
  - `index.html` is the page.
  - `box/` is the standard box 3D page (embedded with `?embed=1`).
  - `vip/` is the VIP box 3D page; it uses `../box/tex`.
  - `cut/` holds the 360 frames: gold g01–08, silver s01–06.
- `dar/box-page/` is the standalone Al Dar box artifact.
- `dar/3d/` holds the Al Dar burner 3D files.
  - `dar_lo.stl` is the 160k-face model.
  - `bake_burner.py` splits the metal bowl into its own part and bakes the antique shading into vertex colours, giving `burner_baked.blend`.
  - The original 278 MB STL is in Dropbox: `/SIMA/Fadi 3d files/Dar Incense/`.
- `dar/build_dar.py` is the original page builder. It is outdated; edit `dar/page/index.html` directly instead.
- `thuluth/page/` is the full Thuluth artifact.
  - The 3D box uses design v4 (`box/*.jpg`, `front.png`).
  - `box/burner.js` holds the burner GLB as base64.
  - `thuluth/burner.glb` is the GLB file used on the live site.
- `thuluth/build_products.py` is the old builder that produced the live products/ pages.
- `boxes/` holds the box builders (headless Blender `bpy`, see the `sima-blender-3d-setup` skill).
  - `build_bx03_dar.py` builds the standard box (BX-03).
  - `build_bx01_vip.py` builds the VIP cabinet (BX-01 shape, with tongs).
  - `sima_lib.py`, `tex/` (ROW-1401B9 leather, ROW-1402C lining) and `models/*.glb` are also here.
  - Run: `SIMA_TEX=<tex dir> python3 -c "import sys;sys.argv=['x','--','<out>','ROW-1401B9','ROW-1402C','BX-03_Dar','D','1404'];exec(open('build_bx03_dar.py').read())"`.
  - Then base64 the GLB into `model.js` as `window.SIMA_GLB="..."`.
  - The Box Library in Dropbox (`/SIMA/Fadi 3d files/3d claude files/Box Library/`) has copies of the scripts and models.
- `tools/related.py` builds the "You may also like" card section. `tools/tests/` holds the Playwright checks; they serve three@0.146.0 from a local node_modules.

## Box details

- Padded rounded leather edges (bevel 5 mm), with a seam groove between lid and body.
- No stitching and no visible hinges.
- A leather spine on the back hinge, and on the VIP front-drop hinge.
- Clicking the 3D box (without dragging) opens or closes it. The iframe tells the parent page with `{sima:'boxstate', open}`.
- Box section on the Al Dar page: a "Standard box / VIP box" toggle that swaps the iframe.
- In VIP mode the page shows a VIP badge, and these change: the code, specs rows 4–6, the box text and the WhatsApp message.

## Still open

- Spelling, decided by Fadi: «الباقدير» everywhere. English is "Baghdeer", as on the Kunooz page and plate (coordinator's call).

Review of the three product pages before publishing (Dec 23), sent to Fadi and answered:
- Decided by Fadi: the Thuluth box text now says the drawings are «على جانبيها» / "Both sides" (done in the draft).
- Decided by Fadi: no dimensions or weight on the Kunooz page for now. Kunooz should appear in Google (`noindex` removed from the draft).
- Decided by Fadi: Kunooz moves to products.sima.sa with the two burners and comes off packages.sima.sa.
- Done in the drafts (Dec 23): the WhatsApp message carries the chosen finish (Dar also gets the D/S letter in its code), the Dar and Thuluth box hint says that pressing opens the box, and all three pages have a link preview (`share.jpg`, made by `tools/share.js`) and a tab icon. The preview only works from products.sima.sa, not from the drafts. Check: `tools/tests/t_wa.js`.
- Added Dec 23 to the three drafts: a link at the top back to the products home page, «→ كل المنتجات المميزة». This link and the related cards choose draft or live addresses by `location.hostname==='products.sima.sa'`, so they need no edit at publishing (`/`, `/incense/dar/`, `/incense/thuluth/`, `/kunooz/`). On the Dar and Thuluth drafts the Kunooz card opens the live packages.sima.sa/kunooz, because its draft is private. Checks: `tools/tests/t_links.js`, `tools/tests/t_kunooz_touch.js`.
- Not done: English has no address of its own, so a shared `#en` link previews in Arabic and Google sees mainly the Arabic pages.


- Build the "You may also like" cards on the product pages from `products.json`; they are still written by hand.
- "You may also like" links: the Dar and Thuluth pages now have a Kunooz card. It opens the live packages.sima.sa/kunooz, because those two drafts are public and the Kunooz draft is private. On products.sima.sa the cards switch to the site's own pages by themselves. Check: `tools/tests/t_relk.js`.
- The text printed on the Thuluth box itself (from the v4 PDF) is the old long description. That is Fadi's design file, so any change happens there.
- Bronze finish for Al Dar.
- لبيبة knowledge file: see the next section.

## لبيبة knowledge file (first draft, Dec 23)

- `labiba/featured-products.md` covers the three products in one Arabic file, with short English descriptions. Respond.io accepts `.md` files (20 MB each). It replaces the earlier Thuluth draft.
- **This repo is public, so prices never go in it.** The copy here has no prices. The full draft with prices is the main one: `labiba/featured-products.md` in the claude.ai project files. Make text changes in both.
- Prices came from Fadi's `new items.xlsx` (Dec 23), entered exactly as in the sheet. `[غير مؤكد]` marks what Fadi still has to answer: currency, VAT, and the store price of the standard Al Dar (differs by code). Kunooz codes are S-19300D gold, S-19300S silver, S-19300Z bronze (Fadi, Dec 27). Also open: the Kunooz bronze price, whether Al Dar comes in bronze (the sheet has a Z code for it, left out of the file), and whether S-19311GD / S-19311SL replace S-19311 (the file uses the page code). While a mark stands in a price section, لبيبة is told not to quote that product.
- Decided by Fadi (Dec 23, later message, replaces the earlier plan): لبيبة has only the store (B2C) price. The quantity prices are out of the file and must not go back in. Sending quantity and company requests to a sales employee is Claude's suggestion.
- Fadi has not reviewed it. It is **not in Respond.io**; show Fadi the final text before it goes there.
- `[ناقص]` marks what no source states: lead time, delivery, payment, whether the Al Dar gift card text can be customized, the Thuluth logo print area and gift card, and selling one Kunooz model alone. Do not guess these. The file tells لبيبة to pass such questions to an employee.
- The transfer rules and the details collected before a transfer are Claude's proposal, not Fadi's decision.
- All links in the file are live (checked Dec 23, after publishing), so only Fadi's review and the missing details hold back the upload. Update the English links if English gets its own address.
- When a product page changes, change this file too.
