"""Conservative CSS cascade cleanup for the five standalone HTML documents.

Only declarations with identical selector and conditional context can be pruned;
identical values or earlier supported scalar declarations superseded by a later
literal are safe. Keep alternate syntax, shorthand fallbacks, keyframes, font faces,
scoped tokens and all selectors with different specificity. No HTML or JS rewriting
except serializing the existing embedded documents.
"""
import re, sys
from pathlib import Path
from importlib import import_module
sync=import_module('sync-design')
ROOT=Path(__file__).resolve().parent.parent
STYLE=re.compile(r'(<style\b[^>]*>)(.*?)</style>',re.S)
COMMENT=re.compile(r'/\*.*?\*/',re.S)
# Strictly scalar properties whose later literal is supported by all target browsers.
SCALAR={'color','background-color','border-color','border-top-color','border-bottom-color',
        'border-left-color','border-right-color','font-size','font-weight','line-height',
        'opacity','border-radius','min-height','min-width','max-width','max-height',
        'width','height','gap','row-gap','column-gap','padding-top','padding-bottom',
        'padding-left','padding-right','margin-top','margin-bottom','margin-left','margin-right'}
LITERAL=re.compile(r'(?:#[0-9a-fA-F]{3,8}|(?:\d+(?:\.\d+)?|\.\d+)(?:px|rem|em|%|s|ms)?|0|transparent|white|black)\s*(?:!important)?$',re.I)
def scan(s,start,end,targets):
    """Find delimiters outside comments, strings, URLs and selectors/functions."""
    i=start;quote=None;par=br=0
    while i<end:
        c=s[i]
        if quote:
            if c=='\\':i+=2;continue
            if c==quote:quote=None
        elif s.startswith('/*',i):
            j=s.find('*/',i+2);i=end if j<0 else j+2;continue
        elif c in "'\"":quote=c
        elif c=='\\':i+=2;continue
        elif c=='(':par+=1
        elif c==')':par=max(0,par-1)
        elif c=='[':br+=1
        elif c==']':br=max(0,br-1)
        elif not par and not br and c in targets:return i
        i+=1
    return end
def block_end(s,start,end):
    depth=1;i=start
    while i<end:
        j=scan(s,i,end,'{}')
        if j==end:break
        depth+=1 if s[j]=='{' else -1
        if not depth:return j
        i=j+1
    raise ValueError('Unbalanced CSS block')
def normalized(s):return re.sub(r'\s+',' ',COMMENT.sub('',s)).strip()
def declarations(s,a,b):
    i=a
    while i<b:
        j=scan(s,i,b,';')
        k=scan(s,i,j,':')
        if k<j:
            prop=normalized(s[i:k]);val=normalized(s[k+1:j])
            if re.fullmatch(r'(?:--)?[\w-]+',prop) and val:
                yield (i,min(j+1,b),prop,val)
        i=j+1
def rules(s,a=0,b=None,ctx=()):
    if b is None:b=len(s)
    i=a
    while i<b:
        j=scan(s,i,b,'{;')
        if j==b:break
        if s[j]==';':i=j+1;continue
        k=block_end(s,j+1,b);sel=normalized(s[i:j])
        if sel.startswith(('@media','@supports','@container','@starting-style')):
            yield from rules(s,j+1,k,ctx+(sel,))
        elif not sel.startswith('@') and sel:
            yield (i,k+1,ctx,sel,list(declarations(s,j+1,k)))
        i=k+1
def cleanup(html,stats):
    # Only parse real HTML styles in the document head; never script text or embedded source.
    end=html.index('</head>');head=html[:end];styles=list(STYLE.finditer(head))
    seen={};edits=[[] for _ in styles];stat=0
    for idx in range(len(styles)-1,-1,-1):
        m=styles[idx]
        # The generated, authoritative shared file must stay byte-for-byte identical.
        if 'cs-shared-design' in m[1]:continue
        css=m[2]
        for a,b,ctx,sel,ds in reversed(list(rules(css))):
            removed=[];local=set()
            for x,y,p,v in reversed(ds):
                importance=bool(re.search(r'!\s*important\s*$',v,re.I))
                key=(ctx,sel,p,importance);later=seen.get(key,[])
                # Different syntax in the same rule may be an intentional fallback.
                redundant=(v in later or (p in SCALAR and p not in local and LITERAL.fullmatch(v) and any(LITERAL.fullmatch(z) for z in later)))
                if redundant:removed.append((x,y));stat+=1
                else:seen.setdefault(key,[]).append(v)
                local.add(p)
            if (ds and len(removed)==len(ds)) or (not ds and not COMMENT.sub('',css[css.index('{',a)+1:b-1]).strip()):
                edits[idx].append((a,b));stats['rules']+=1
            else:edits[idx].extend(removed)
    for idx in range(len(styles)-1,-1,-1):
        m=styles[idx];css=m[2]
        for a,b in sorted(edits[idx],reverse=True):css=css[:a]+css[b:]
        # Empty wrappers/comments don't need a separate historical style tag.
        if 'cs-shared-design' not in m[1] and not COMMENT.sub('',css).strip():rep=''
        else:rep=m[1]+css+'</style>'
        head=head[:m.start()]+rep+head[m.end():]
    stats['declarations']+=stat
    # Coalesce adjacent historical style elements while preserving exact cascade order.
    # Do not cross other elements or merge styles with custom media/attributes.
    pair=re.compile(r'(<style(?: id=["\'][^"\']+["\'])?>)([\s\S]*?)</style>\s*(<style(?: id=["\'][^"\']+["\'])?>)([\s\S]*?)</style>')
    # A narrow adjacency pattern avoids swallowing other tags and protects shared source.
    pair=re.compile(r'(<style(?: id=["\'][^"\']+["\'])?>)((?:(?!</style>)[\s\S])*)</style>\s*(<style(?: id=["\'][^"\']+["\'])?>)((?:(?!</style>)[\s\S])*)</style>')
    while True:
        found=False
        for m in pair.finditer(head):
            if 'cs-shared-design' in m[1] or 'cs-shared-design' in m[3]:continue
            # Keep an ID if referenced from the rest of the document.
            ids=re.findall(r'id=["\']([^"\']+)["\']',m[1]+m[3])
            if any(re.search(r'["\']'+re.escape(i)+r'["\']',html[end:]) for i in ids):continue
            head=head[:m.start()]+'<style id="cs-view-style">'+m[2]+'\n'+m[4]+'</style>'+head[m.end():]
            stats['blocks']+=1;found=True;break
        if not found:break
    number=0
    def unique(m):
        nonlocal number
        number+=1
        return '<style id="cs-view-style-'+str(number)+'">'
    head=re.sub(r'<style id="cs-view-style(?:-\d+)?">',unique,head)
    return head+html[end:]
def process(html):
    stats={}
    def run(s,n):
        st=stats[n]={'rules':0,'declarations':0,'blocks':0}
        return cleanup(s,st)
    for k,n in [('FICHA_DESKTOP_HTML','desktop-detail'),('FICHA_HTML','mobile-detail')]:
        html=sync.embedded(html,k,lambda s:run(s,n))
    html=sync.embedded(html,'REGISTER_HTML_B64',lambda s:run(sync.embedded(s,'AGENDA_SOURCE',lambda a:run(a,'agenda'),True),'registration'),True)
    return run(html,'shell'),stats
if __name__=='__main__':
    p=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/'index.html'
    result,stats=process(p.read_text());p.write_text(result)
    for n,st in stats.items():print(n,st)
