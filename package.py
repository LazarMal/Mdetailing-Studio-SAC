from pathlib import Path
import json, html, re, os
from zipfile import ZipFile, ZIP_DEFLATED
from liquid_auto import vehicle_page
D=Path(__file__).parent; out=D.parent; media=json.loads((D/'media.json').read_text()); css=(D/'style.css').read_text()+'\n'+(D/'mobile.css').read_text(); engine="if(matchMedia('(max-width:760px), (pointer:coarse) and (max-width:1024px)').matches){\n"+(D/'mobile.js').read_text()+"\n}else{\n"+(D/'engine.js').read_text()+"\n}\n"+(D/'mobile-icons.js').read_text(); base=(D/'home.template.html').read_text()
# Added editorial about/rental chapters in standalone preview and full build.
base=base.replace('<section id="archive"', '''<section class="normal services" id="about" style="padding-top:0"><div class="service-row"><div class="service-photo"><img data-photo="2" alt="Profesionalni postupak poliranja"><small>Ilustrativna fotografija</small></div><div class="service-copy"><span class="service-index">MDetailing / Zrenjanin</span><h3>Pažnja je u postupku.</h3><p>Svaki posao počinje razgovorom o stanju materijala i očekivanom rezultatu. Odabir odgovarajućeg postupka važniji je od brzine.</p><a class="pill" href="__ABOUT_DETAIL__">Upoznajte nas <span>↗</span></a></div></div><div class="service-row" id="rental"><div class="service-photo"><img data-photo="13" alt="Dubinsko pranje sedišta"><small>Ilustrativna fotografija</small></div><div class="service-copy"><span class="service-index">Iznajmljivanje</span><h3>Uradite sami.</h3><p>Iznajmite mašinu za dubinsko pranje nameštaja ili vozila. Proverite dostupnost i potrebnu opremu.</p><a class="pill" href="__RENT__">Detalji iznajmljivanja <span>↗</span></a></div></div></section><section id="archive"''')
rows=[('auto',0,'01 / Vozila','Automobili i vozila.','Dubinsko pranje enterijera, poliranje karoserije, keramička zaštita i poliranje farova. Od gradskog automobila do komercijalnog vozila.','automobili'),('home',1,'02 / Enterijeri','Nameštaj i enterijeri.','Dubinsko pranje garnitura, fotelja, stolica, dušeka i drugih tapaciranih površina u domu i poslovnom prostoru.','namestaj'),('floor',3,'03 / B2B','Podovi i prostori.','Profesionalno mašinsko pranje i poliranje podova u lokalima, kancelarijama, magacinima i industrijskim halama.','podovi')]

def row_html(preview):
 return ''.join(f'<article class="service-row" id="{id}"><div class="service-photo"><img data-photo="{k}" alt="{html.escape(title)}"><small>Ilustrativna fotografija</small></div><div class="service-copy"><span class="service-index">{ind}</span><h3>{title}</h3><p>{desc}</p><a class="pill" href="{"#prices" if preview else "usluge/"+slug+"/index.html"}">{"Pogledajte cene" if preview else "Detalji usluge"} <span>↗</span></a></div></article>' for id,k,ind,title,desc,slug in rows)
# detailed price list within preview
base=base.replace('<p class="price-note">','''<details class="price-details" id="fullprice" style="margin-top:24px"><summary style="font-size:18px;font-weight:600;cursor:pointer">Ceo cenovnik ↓</summary><div class="subdetails" style="margin:30px 0"><div><h3>Vozila</h3><p>Komplet detailing 70–90 €<br>Premium detailing 120–140 €<br>Poliranje od 120 €<br>Keramička zaštita po dogovoru</p></div><div><h3>Nameštaj</h3><p>Ugaona / sedalno mesto 1.000 RSD<br>Trosed 3.000 RSD · Dvosed 2.000 RSD<br>Fotelja 1.000 RSD · Stolica / tabure 500 RSD<br>Veliki / mali jastuk 300 / 200 RSD<br>Bračni krevet / dušek obostrano 3.000 RSD<br>Single dušek obostrano 2.000 RSD · Baby dušek 800 RSD</p></div><div><h3>Iznajmljivanje</h3><p>24 h — 3.000 RSD<br>48 h — 5.750 RSD<br>72 h — 8.500 RSD<br>Dostava u Zrenjaninu 500 RSD<br>Dodatnih 0,5 l hemije 500 RSD</p></div><div><h3>Podovi i poslovni prostori</h3><p>Individualna ponuda prema kvadraturi, vrsti i stanju poda.</p></div></div></details><p class="price-note">''')
# Preview links remain functional; package offers actual routes.
for preview in (True,False):
 routes=['#auto','#home','#floor','#rental'] if preview else ['usluge/automobili/index.html','usluge/namestaj/index.html','usluge/podovi/index.html','usluge/iznajmljivanje-masina/index.html']
 reps={'__CSS__':css,'__ENGINE__':engine,'__MEDIA__':json.dumps(media,ensure_ascii=False),'__ROUTES__':json.dumps(routes),'__ROWS__':row_html(preview),'__ABOUT__':'#about' if preview else 'o_nama/index.html','__ABOUT_DETAIL__':'#kontakt' if preview else 'o_nama/index.html','__PRICE__':'#fullprice' if preview else 'cenovnik/index.html','__RENT__':'#fullprice' if preview else routes[3],'__CONTACT__':'tel:+381612117615' if preview else 'kontakt/index.html'}
 page=base
 for k,v in reps.items():page=page.replace(k,v)
 if not preview:
  page=page.replace('<nav id="nav"><a href="#usluge">','<nav id="nav"><a href="usluge/index.html">').replace('<a href="galerija/index.html">Galerija</a><a href="#prices">Cenovnik</a>','<a href="galerija/index.html">Galerija</a><a href="cenovnik/index.html">Cenovnik</a>',1).replace('<a href="#kontakt">Kontakt</a></nav>','<a href="kontakt/index.html">Kontakt</a></nav>')
 (out/'MDetailing_Studio_13_Mobile_Preview.html' if preview else D/'index.html').write_text(page)
# independent static pages with same brand/navigation, not iframe app.
footer='''<footer class="end" id="kontakt"><h2>Vratimo<br>stari sjaj.</h2><a class="pill" href="tel:+381612117615">Pozovite 061 211 7615 ↗</a><div class="end-grid"><div><p>Valjevska 5, Zrenjanin</p><a href="{root}kontakt/index.html">Kontakt ↗</a></div><div><a href="{root}usluge/index.html">Usluge</a><a href="{root}galerija/index.html">Galerija</a><a href="{root}cenovnik/index.html">Cenovnik</a></div><div><a href="https://www.instagram.com/mdetailing_zr/">Instagram · vozila ↗</a><a href="https://www.instagram.com/dubinskopranjezr/">Instagram · nameštaj ↗</a></div></div><div class="end-foot">© MDetailing · Nezavisni prototip. Fotografije su ilustrativne.</div></footer>'''

def img(k,cl=''):
 m=media[k]; return f'<img class="{cl}" src="{html.escape(m["url"],quote=True)}" data-fallback="{m["fallback"]}" alt="{html.escape(m["label"])} — ilustrativna fotografija" loading="lazy" decoding="async" srcset="{html.escape(m["url"].replace("w=2400","w=960"),quote=True)} 960w, {html.escape(m["url"],quote=True)} 2400w" sizes="(max-width: 760px) 92vw, 50vw">'

def wrap(path,title,desc,body,liquid=False):
 target=D/path/'index.html';target.parent.mkdir(parents=True,exist_ok=True); root='../'*len(Path(path).parts)
 nav=f'''<header><a class="brand" href="{root}index.html"><i class="mark"></i>mdetailing.</a><nav id="nav"><a href="{root}usluge/index.html">Usluge</a><a href="{root}galerija/index.html">Galerija</a><a href="{root}cenovnik/index.html">Cenovnik</a><a href="{root}o_nama/index.html">O nama</a><a href="{root}kontakt/index.html">Kontakt</a></nav><div class="top-action"><button class="mobile-nav" aria-expanded="false">Meni</button><a class="pill" href="{root}kontakt/index.html">Zakažite ↗</a></div></header>'''
 js='''document.querySelector('.mobile-nav').onclick=e=>{let n=document.querySelector('#nav');let s=n.classList.toggle('open');e.currentTarget.setAttribute('aria-expanded',s)};document.querySelectorAll('img[data-fallback]').forEach(i=>{let f=()=>{i.onerror=null;i.src=i.dataset.fallback};i.onerror=f;if(i.complete&&!i.naturalWidth)f()});'''
 main=f'<main class="liquid-detail">{body}</main>' if liquid else f'<main class="subpage"><h1>{title}</h1><p>{desc}</p>{body}</main>'
 extra_css=f'<link rel="stylesheet" href="{root}liquid-detail.css">' if liquid else ''
 extra_js=f'<script src="{root}liquid-detail.js"></script>' if liquid else ''
 if liquid:
  # Clear srcset before fallback, otherwise browsers may retry the failed candidate.
  js=js.replace('i.onerror=null;i.src=i.dataset.fallback','i.onerror=null;i.removeAttribute("srcset");i.src=i.dataset.fallback')
  nav=nav.replace('aria-expanded="false"','aria-expanded="false" aria-controls="nav"')
 target.write_text(f'<!doctype html><html lang="sr-Latn"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>{title} | MDetailing Zrenjanin</title><meta name="description" content="{html.escape(desc,quote=True)}"><link rel="stylesheet" href="{root}style.css"><link rel="stylesheet" href="{root}mobile.css">{extra_css}</head><body>{nav}{main}{footer.format(root=root)}<script>{js}</script><script src="{root}mobile-icons.js"></script>{extra_js}</body></html>')
# editorial service detail pages
for slug,title,desc,k,details in [
 ('automobili','Automobili i vozila.','Profesionalno dubinsko pranje, poliranje i zaštita vozila u Zrenjaninu.',0,[('Dubinsko pranje','Dubinsko pranje sedišta, naslona, tepiha i podova, čišćenje plastike i uklanjanje neprijatnih mirisa.'),('Korekcija laka','Jednoslojno, dvoslojno ili višeslojno poliranje prema stanju laka.'),('Keramička zaštita','Keramička zaštita laka, felni, stakala, plastike i tkanine prema izabranom tretmanu.'),('Farovi','Poliranje farova i uklanjanje površinske zamućenosti.')]),
 ('namestaj','Nameštaj i enterijeri.','Dubinsko pranje tapaciranog nameštaja, za dom i poslovni prostor.',1,[('Garniture','Ugaone garniture, trosedi i dvosedi.'),('Fotelje i stolice','Tretman tapaciranih površina prema vrsti materijala.'),('Dušeci i kreveti','Dubinsko pranje prema dogovoru i vrsti površine.'),('Poslovni enterijeri','Stolice, garniture i drugi komadi u poslovnim prostorima.')]),
 ('podovi','Podovi i poslovni prostori.','Profesionalno mašinsko pranje i poliranje podova u firmama, halama i magacinima.',3,[('Procena površine','Vrsta poda, kvadratura, stanje i pristup objektu.'),('Mašinsko pranje','Odabir opreme i postupka prema površini.'),('Poliranje','Prema vrsti poda i željenom rezultatu.'),('Ponuda','Individualni dogovor o obimu, terminu i ceni.')]),
 ('iznajmljivanje-masina','Iznajmljivanje mašina.','Mašina za dubinsko pranje nameštaja i vozila, uz dogovor o opremi i terminu.',13,[('24 sata','3.000 RSD'),('48 sati','5.750 RSD'),('72 sata','8.500 RSD'),('Dodatno','Dostava u Zrenjaninu 500 RSD; dodatnih 0,5 l hemije 500 RSD.')])]:
 det=''.join(f'<div><h3>{t}</h3><p>{d}</p></div>' for t,d in details)
 body=f'<div class="subhero">{img(k)}<div><h2>Pažljivo prema materijalu.</h2><p>{desc}</p><a class="pill" href="../../kontakt/index.html">Zakažite termin ↗</a></div></div><div class="subdetails">{det}</div><a class="pill" href="../../cenovnik/index.html">Pogledajte cene ↗</a>'
 if slug=='iznajmljivanje-masina': body+='''<form id="calc"><h2>Orijentacioni obračun</h2><label>Trajanje<select id="days"><option value="3000">24 sata</option><option value="5750">48 sati</option><option value="8500">72 sata</option></select></label><label>Dostava<select id="delivery"><option value="0">Bez dostave</option><option value="500">Dostava u Zrenjaninu</option></select></label><output id="total">3.000 RSD</output></form><script>const calc=document.getElementById('calc');calc.oninput=()=>document.getElementById('total').textContent=(Number(document.getElementById('days').value)+Number(document.getElementById('delivery').value)).toLocaleString('sr-RS')+' RSD';</script>'''
 wrap('usluge/'+slug,title,desc,vehicle_page(media,details) if slug=='automobili' else body,liquid=slug=='automobili')
wrap('usluge','Usluge.','Profesionalna nega automobila, nameštaja i poslovnih prostora.', '<div class="linkgrid">'+''.join(f'<a href="{slug}/index.html">{title} ↗</a>' for _,_,_,title,_,slug in rows)+'<a href="iznajmljivanje-masina/index.html">Iznajmljivanje ↗</a></div><div class="subhero">'+img(2)+'<div><h2>Odaberite pravi tretman.</h2><p>Za zahtevnije poslove razgovaramo o stanju i željenom rezultatu.</p><a class="pill" href="../kontakt/index.html">Kontakt ↗</a></div></div>')
wrap('o_nama','Pažnja je u detalju.','MDetailing — detailing i dubinsko pranje u Zrenjaninu.','<div class="subhero">'+img(2)+'<div><h2>Pristup prilagođen površini.</h2><p>Za vozila, nameštaj i velike poslovne objekte. Prvo sagledavamo materijal, zatim dogovaramo odgovarajući tretman.</p><a class="pill" href="../kontakt/index.html">Razgovarajmo ↗</a></div></div>')
wrap('galerija','Galerija radova — dubinsko pranje','Radovi dubinskog pranja nameštaja i vozila u Zrenjaninu — fotografije pre i posle tretmana.','<div class="gallery" style="margin-top:45px">'+''.join(f'<a class="artwork" href="{html.escape(m["source"],quote=True)}" target="_blank" rel="noopener"><div class="art-image">{img(i)}</div><div class="art-caption">{html.escape(m["label"])}</div></a>' for i,m in enumerate(media))+'</div>')
wrap('cenovnik','Cenovnik.','Orijentacione cene iz prethodnog cenovnika. Potvrdite iznos i termin pre zakazivanja.','')
price_target=D/'cenovnik'/'index.html'
price_html=price_target.read_text()
price_html=re.sub(r'<main class="subpage">.*?</main>',lambda _: (D/'price-body.html').read_text(),price_html,flags=re.S)
price_html=price_html.replace('</head>','<link rel="stylesheet" href="../price-studio.css"></head>').replace('i.onerror=null;i.src=i.dataset.fallback','i.onerror=null;i.removeAttribute("srcset");i.src=i.dataset.fallback')
price_target.write_text(price_html)
wrap('kontakt','Razgovarajmo.','Zakažite termin ili zatražite individualnu ponudu.','''<div class="subdetails"><div><h3><a href="tel:+381612117615">061 211 7615 ↗</a></h3><p>Valjevska 5, Zrenjanin<br>Pon–pet 08–20 h · Subota 09–15 h<br>Radno vreme potvrditi telefonom.</p></div><div><h3>Pripremite upit</h3><p>Popunite podatke i kopirajte poruku. Upit se ne šalje automatski.</p></div></div><form id="inquiry"><label>Usluga<select id="kind"><option>Dubinsko pranje vozila</option><option>Poliranje vozila</option><option>Dubinsko pranje nameštaja</option><option>Podovi i poslovni prostori</option><option>Iznajmljivanje</option></select></label><label>Ime<input id="name" required></label><label>Telefon<input id="phone" type="tel"></label><label>Detalji<textarea id="details" required></textarea></label><button class="pill" type="submit">Pripremi upit ↗</button><textarea id="message" readonly hidden></textarea><output id="msg"></output></form><script>document.getElementById('inquiry').onsubmit=async e=>{e.preventDefault();let t=['Usluga: '+document.getElementById('kind').value,'Ime: '+document.getElementById('name').value,'Telefon: '+document.getElementById('phone').value,'Detalji: '+document.getElementById('details').value].join('\\n');let a=document.getElementById('message');a.hidden=false;a.value=t;a.select();try{await navigator.clipboard.writeText(t);document.getElementById('msg').textContent='Upit kopiran. Pošaljite ga putem izabranog kanala.'}catch{document.getElementById('msg').textContent='Kopirajte pripremljeni tekst.'}};</script>''')


# Apply shared studio pages and global contact overlay after all route generation.
studio_bodies=json.loads((D/'studio-bodies.json').read_text())
for route in ['index.html',*studio_bodies,'usluge/automobili/index.html','cenovnik/index.html','kontakt/index.html']:
 studio_target=D/route
 studio_html=studio_target.read_text()
 if route in studio_bodies:
  studio_html=re.sub(r'<main class="subpage">.*?</main>',lambda _:studio_bodies[route],studio_html,flags=re.S)
 def studio_header(match):
  h=match.group(0)
  h=re.sub(r'<a href="(?:[^"]*kontakt/index\.html|#kontakt)">Kontakt</a>','',h)
  return re.sub(r'(<a\b[^>]*class="pill"[^>]*>)Zakažite(?=\s|<)',r'\1Kontakt',h)
 studio_html=re.sub(r'<header.*?</header>',studio_header,studio_html,count=1,flags=re.S)
 prefix='../'*(len(Path(route).parts)-1)
 studio_html=studio_html.replace('</head>',f'<link rel="stylesheet" href="{prefix}studio-pages.css"></head>').replace('</body>',f'<script src="{prefix}studio-pages.js"></script></body>')
 studio_target.write_text(studio_html)

# Apply source-grounded SEO copy to the generated routes.
from seo_copy import apply_seo
apply_seo(D)

from local_content import apply_local_content
apply_local_content(D)
