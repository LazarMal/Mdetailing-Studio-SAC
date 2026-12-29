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
        p.write_text(s,encoding='utf-8')
