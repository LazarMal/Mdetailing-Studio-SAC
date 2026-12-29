# Editorial content after SEO generation. No hero/animation modifications.
import json, re, html
from pathlib import Path

def apply_local_content(root):
    c=json.loads((root/'local-content.json').read_text(encoding='utf-8'))
    meta=json.loads((root/'seo-copy.json').read_text(encoding='utf-8'))
    wa='<a href="'+html.escape(c['wa'],quote=True)+'" target="_blank" rel="noopener">WhatsApp ↗</a>'
    for route in meta['meta']:
        p=root/route
        s=p.read_text(encoding='utf-8')
        if wa not in s:
            s=re.sub(r'(<a href="[^"]+" target="_blank" rel="noopener">Google recenzije ↗</a>)',lambda m:m[1]+wa,s,count=1)
        if route in c['snippets'] and 'class="md-editorial ' not in s:
            anchor='<footer class="end"' if route=='index.html' else '</main>'
            if anchor not in s: raise ValueError('Missing editorial insertion point: '+route)
            s=s.replace(anchor,c['snippets'][route]+anchor,1)
        p.write_text(s,encoding='utf-8')
