# SEO copy sourced from the existing mdetailing.rs website; preview stays noindex.
import json, re, html
from pathlib import Path

def apply_seo(root):
    config=json.loads((root/'seo-copy.json').read_text(encoding='utf-8'))
    for route,(title,desc) in config['meta'].items():
        p=root/route
        s=p.read_text(encoding='utf-8')
        s=re.sub(r'<title>.*?</title>',lambda _: '<title>'+html.escape(title)+'</title>',s,count=1,flags=re.S)
        s=re.sub(r'<meta name="description" content="[^"]*">',lambda _: '<meta name="description" content="'+html.escape(desc,quote=True)+'">',s,count=1)
        for a,b in config['edits'].get(route,[]):
            s=s.replace(a,b)
        local=json.loads((root/'local-business.json').read_text(encoding='utf-8'))
        link='<a href="'+html.escape(local['hasMap'],quote=True)+'" target="_blank" rel="noopener">Google recenzije ↗</a>'
        email='<a href="mailto:mdetailingzr@gmail.com">mdetailingzr@gmail.com</a>'
        if link not in s:
            s=re.sub(r'(<footer\b[\s\S]*?)(<a href="https://www\.instagram\.com/mdetailing_zr/")',lambda m:m[1]+link+m[2],s,count=1)
        if email not in s:
            s=re.sub(r'(<footer\b[\s\S]*?<p>Valjevska 5, Zrenjanin</p>)',lambda m:m[1]+email,s,count=1)
        if route in ('index.html','kontakt/index.html') and 'id="md-local-business"' not in s:
            s=s.replace('</head>','<script type="application/ld+json" id="md-local-business">'+json.dumps(local,ensure_ascii=False,separators=(',',':'))+'</script></head>',1)
        p.write_text(s,encoding='utf-8')
