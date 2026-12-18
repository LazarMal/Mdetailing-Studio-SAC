"""Source for the isolated Studio 13 liquid vehicle detail study."""
import html

def vehicle_page(media, details):
    def image(k, priority=False, hero=False):
        m=media[k]
        url=m['url']
        srcset=', '.join(f'{html.escape(url.replace("w=2400",f"w={w}"),quote=True)} {w}w' for w in (640,960,1200,1800,2400))
        sizes='(max-width:760px) 55vw, 34vw' if hero else '(max-width:760px) 90vw, 45vw'
        attrs='loading="eager" fetchpriority="high"' if priority else ('loading="eager"' if hero else 'loading="lazy"')
        return f'<img src="{html.escape(url,quote=True)}" srcset="{srcset}" sizes="{sizes}" data-fallback="{m["fallback"]}" alt="{html.escape(m["label"],quote=True)} — ilustrativna fotografija" decoding="async" {attrs}>'
    planes=''.join(f'<div class="liquid-plane" style="--n:{i};--accent:{media[k]["accent"]}"><div class="liquid-plane-inner">{image(k,i==0,True)}</div></div>' for i,k in enumerate((0,2,6,8)))
    pictures=''.join(f'<div class="liquid-service-image{" is-active" if i==0 else ""}" aria-hidden="{"false" if i==0 else "true"}">{image(k)}</div>' for i,k in enumerate((13,12,8,10)))
    treatments=''.join(f'<button class="liquid-treatment" type="button" aria-pressed="{"true" if i==0 else "false"}"><strong>{html.escape(title)}</strong><span class="liquid-desc">{html.escape(desc)}</span></button>' for i,(title,desc) in enumerate(details))
    return f'''<section class="liquid-opening" aria-labelledby="liquid-title">
    <div class="liquid-hero">
      <div class="liquid-hero-copy">
        <a class="liquid-back" href="../index.html">Sve usluge</a>
        <h1 id="liquid-title"><span>Automobili</span><span>i vozila.</span></h1>
        <p>Profesionalno dubinsko pranje, poliranje i zaštita vozila u Zrenjaninu.</p>
        <a class="pill" href="../../kontakt/index.html">Zakažite termin <i class="detail-arrow" aria-hidden="true"></i></a>
      </div>
      <div class="liquid-visual">{planes}<p class="liquid-photo-credit">Ilustrativne fotografije</p></div>
      <a class="liquid-scroll" href="#tretmani">Pogledajte tretmane</a>
    </div>
  </section>
  <section class="liquid-section" id="tretmani" aria-labelledby="liquid-treatments-title">
    <div class="liquid-section-heading"><h2 id="liquid-treatments-title">Pažljivo prema<br>materijalu.</h2><p>Odaberite tretman prema stanju vozila i željenom rezultatu.</p></div>
    <div class="liquid-treatments">
      <div class="liquid-service-visual" aria-label="Ilustrativni prikaz tretmana">{pictures}</div>
      <div class="liquid-treatment-list" role="group" aria-label="Tretmani vozila">{treatments}</div>
    </div>
    <div class="liquid-price"><a class="pill" href="../../cenovnik/index.html">Pogledajte cene <i class="detail-arrow" aria-hidden="true"></i></a><a href="../../kontakt/index.html">Dogovorite termin</a></div>
  </section>'''
