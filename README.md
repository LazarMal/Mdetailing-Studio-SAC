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
