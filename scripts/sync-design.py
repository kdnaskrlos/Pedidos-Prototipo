"""Synchronize shared semantic CSS into every embedded view in index.html.
Usage: python scripts/sync-design.py [index.html] (no third-party dependencies).
"""
import base64, json, re, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
CSS=(ROOT/'design-system.css').read_text()
TOKENS=re.findall(r'(--[\w-]+)\s*:',CSS)
def sync(html):
    html=re.sub(r'<style id="cs-shared-design">.*?</style>','',html,flags=re.S)
    def clean(m):
        # Remove only the canonical definitions, not the consumers or local layout tokens.
        style=re.sub(r'(?<![\w-])(?:'+ '|'.join(map(re.escape,TOKENS))+r')\s*:[^;}]+;?', '',m[2])
        return m[1]+style+'</style>'
    html=re.sub(r'(<style\b[^>]*>)(.*?)</style>',clean,html,flags=re.S)
    return html.replace('</head>','<style id="cs-shared-design">'+CSS+'</style></head>',1)
def js_string(value):return json.dumps(value,ensure_ascii=False).replace('<','\\u003c')
def embedded(html,key,transform,encoded=False):
    m=re.search(r'(?:const|let) '+key+r'\s*=\s*("(?:[^"\\]|\\.)*")',html)
    if not m:raise ValueError(key)
    value=json.loads(m[1])
    if encoded:value=base64.b64decode(value).decode()
    value=transform(value)
    if encoded:value=base64.b64encode(value.encode()).decode()
    return html[:m.start(1)]+js_string(value)+html[m.end(1):]
def sync_all(html):
    for key in ('FICHA_DESKTOP_HTML','FICHA_HTML'):
        html=embedded(html,key,sync)
    html=embedded(html,'REGISTER_HTML_B64',lambda x:sync(embedded(x,'AGENDA_SOURCE',sync,True)),True)
    return sync(html)
if __name__=='__main__':
    target=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/'index.html'
    target.write_text(sync_all(target.read_text()))
