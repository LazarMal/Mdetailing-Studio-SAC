# MDetailing — Studio 12.8 / Opening Choreography

Nadogradnja verzije 12.7. Otvoriti `index.html` ili samostalni preview. `package.py` generiše preview i zasebne stranice. `localize_photos.py` služi za lokalizaciju fotografskih referenci.

## Promene u uvodu
- Hero: 2.85 → 4.65 visina viewporta; prelaz u fotografski zid: 2.55 → 3.35. Ukupno 2.6 dodatnih visina ekrana. Dužine ostalih poglavlja nepromenjene.
- Pri prvom prikazu fotografije ulaze postepeno nezavisnim putanjama, uz odvojeno otkrivanje naslova i opisa. Skrol ostaje dostupan.
- Potpuno formirana kružna kompozicija ima zasebnu fazu rotacije i postepenog približavanja. Fotografije se potom nezavisno odvajaju od kruga i prelaze u nagnuti zid, sa zakašnjenjima i zakrivljenim putanjama; naslov desne polovine ulazi kasnije.
- Miš deluje lokalno na obližnje kartice u lebdećem uvodu; odmiču se i vraćaju prigušenim pokretom. Bez klikanja. Na dodirnim ekranima nema te reakcije.
- Suptilni per-card rubni efekti, hromatsko razdvajanje i halacija zavisni od dubine i pokreta; CPU fallback ima jednostavniji optički prikaz.
- Zadržani ostali sadržaj, fotografije, automatska optička demonstracija, ekrani, telefoni, navigacija i zasebne stranice. Javni sajt nije menjan, noindex ostaje aktivan.

## Ograničenja
Nezavisna rekonstrukcija prema snimcima, ne identičan izvorni kod Premotio-a. Fotografije su spoljne ilustrativne reference iz prethodne verzije. Lokalni Chromium nije omogućio WebGL kontekst; CPU mesh testiran sa zamenjenim testnim teksturama. Hardverske performanse i učitavanje fotografija proveriti na fizičkom uređaju.


## Studio 12.9 — Seven formations
Changes restricted to the seven-service spatial index. Reference recording 07:34, 27–38s: carousel, concentric rings, vertical grid, curved roll, field, nested reveal, and sweeping trail. All seven service labels remain. Main cards are opaque; depth accents remain secondary. Scroll holds and independent staggered trajectories are reversible. Opening and later scenes retained from 12.8. External photography unchanged.

## Studio 13 — Mobile native motion
- Dedicated touch storyboard below 760px and on coarse-pointer devices up to 1024px; original desktop renderer retained byte-for-byte. Mobile does not instantiate either WebGL context, uses 14 independently moving photo elements and compositor transforms, one native sticky sequence for opening/7 formations, a shared screen-to-fullscreen-to-screen surface and separate phone/format choreography. Scroll follows the browser, without wheel/touch interception. Stable `svh` heights avoid iOS address-bar resize jitter. Rendering pauses offscreen or when the page is hidden. Reduced-motion option retained.
- Mobile headings, photo positions, screens and taps laid out specifically for portrait; arrows rendered as CSS icons, no emoji glyphs. Direct CDN photos 960/1200px (gallery zoom 1600px), lazy loading, same-category fallback; no 520px cropped mobile GPU textures. Static detail pages use responsive srcset. Remote original photos are not bundled; test network blocked downloading them. Physical Safari performance and real image quality need verification on the phone. No production domain or SEO changes.
 
## Development — Liquid detail study 01 (vehicles)
Experimental design isolated to `usluge/automobili/index.html`. Existing main landing renderer, styles, remaining pages and contact/price routes remain unchanged. The new hero uses four photographic planes with independent entrance and reversible scroll transforms; on touch screens the scene follows native scroll without sticky holds. A press/focus/hover treatment selector changes the large image while keeping all original treatment descriptions readable. Reduced-motion and offscreen handling are included. Image assets are existing illustrative Pexels references; the source is in `liquid_auto.py`, `liquid-detail.css` and `liquid-detail.js`. `package.py` regenerates this page without reverting the study. Visual and real-device testing are required before merge.
