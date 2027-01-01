"""Regression checks for the standalone prototype. Requires Python 3 and Node.js."""
import base64, json, re, subprocess, tempfile
from pathlib import Path
from importlib import import_module
sync=import_module('sync-design')
root=Path(__file__).resolve().parent.parent
shell=(root/'index.html').read_text()
def read_embed(html,key,b64=False):
    value=json.loads(re.search(r'(?:const|let) '+key+r'\s*=\s*("(?:[^"\\]|\\.)*")',html)[1])
    return base64.b64decode(value).decode() if b64 else value
reg=read_embed(shell,'REGISTER_HTML_B64',True)
agenda=read_embed(reg,'AGENDA_SOURCE',True)
views={'shell':shell,'registration':reg,'agenda':agenda,'mobile-detail':read_embed(shell,'FICHA_HTML'),'desktop-detail':read_embed(shell,'FICHA_DESKTOP_HTML')}
assert sync.sync_all(shell)==shell, 'Shared CSS must be synchronized'
with tempfile.TemporaryDirectory() as t:
    for name,html in views.items():
        styles='\n'.join(re.findall(r'<style\b[^>]*>(.*?)</style>',html,re.S))
        assert html.count('id="cs-shared-design"')==1
        for token in sync.TOKENS:
            assert len(re.findall(re.escape(token)+r'\s*:',styles))==1,(name,token)
        for i,js in enumerate(re.findall(r'<script\b[^>]*>(.*?)</script>',html,re.S)):
            file=Path(t)/f'{name}-{i}.js';file.write_text(js)
            subprocess.run(['node','--check',file],check=True)
    def line(html,start):
        return next(x for x in html.splitlines() if x.startswith(start))
    logic=[]
    for start in ('function isPersonal','const completeItem','const itemHasData','const hasEnteredItem','const count','const title','const meta','function moneyValue','const fmt=','const paymentItems','const paymentCount','const amounts','function currencyText','function priceValid','function renderSummary'):
        logic.append(line(reg,start))
    logic.append(re.search(r'function groupedPaymentItems\(\)\{.*?\n\}',reg,re.S)[0])
    logic.append(line(reg,'const COUNTRIES='))
    logic.append(re.search(r'const fullPhone=.*?\n\};',reg,re.S)[0])
    tests=r'''
const assert=require('node:assert/strict');
const state={type:'personal',source:'tienda',currency:'COP',deposit:'20000',items:[]};
const esc=s=>String(s);const nodes={summary:{innerHTML:''}};const $=id=>nodes[id];const updateTotals=()=>{};
const blank={id:'a',prenda:'',etiqueta:'',talla:'',horma:'',color:'',qty:1,note:'',price:''};
const garment={...blank,prenda:'Franela',etiqueta:'AS',talla:'M',horma:'Caballero',color:'Negro',price:'30000',qty:2};
state.items=[blank];assert.equal(count(),0);assert.equal(paymentCount(),0);assert.equal(amounts().total,0);renderSummary();assert(!nodes.summary.innerHTML.includes('summary-row'));
state.items=[{...blank,qty:2}];assert.equal(count(),2);assert.equal(paymentCount(),2);assert(amounts().pending);assert(Number.isNaN(amounts().total));renderSummary();assert(nodes.summary.innerHTML.includes('Pendiente'));assert(nodes.summary.innerHTML.includes('Prenda sin completar'));
state.items=[garment,{...garment,id:'b',qty:1}];assert.equal(groupedPaymentItems().length,1);assert.equal(groupedPaymentItems()[0].qty,3);assert.equal(count(),3);assert.equal(paymentCount(),3);assert.equal(amounts().total,9000000);assert.equal(amounts().balance,7000000);renderSummary();assert(nodes.summary.innerHTML.includes('90.000'));assert(nodes.summary.innerHTML.includes('c/u 30.000'));
state.items=[{...garment,qty:1}];renderSummary();assert(!nodes.summary.innerHTML.includes('c/u'));assert(nodes.summary.innerHTML.includes('30.000'));
state.items=[garment,{...garment,id:'b',note:'otra nota'},{...garment,id:'c',price:'35000'}];assert.equal(groupedPaymentItems().length,3);assert.equal(amounts().total,19000000);
state.items=[garment,{...blank,id:'b',color:'Azul'}];assert.equal(paymentCount(),3);assert(amounts().pending);assert(Number.isNaN(amounts().total));renderSummary();assert(nodes.summary.innerHTML.includes('Pendiente'));
assert(fullPhone('0414 000 0000','58').ok);assert(fullPhone('4140000000','58').ok);assert.equal(fullPhone('0414 000 0000','58').international,'+584140000000');assert(!fullPhone('0414000000','58').ok);assert(!fullPhone('41400000000','58').ok);
console.log('Registration: counts, grouped subtotal, notes, unit price, pending totals, and phone passed');
'''
    file=Path(t)/'register-tests.js';file.write_text('\n'.join(logic)+'\n'+tests)
    subprocess.run(['node',file],check=True)
    for name,html in [('shell',shell),('agenda',agenda)]:
        week=line(html,'const weekDates=')
        date=line(html,'const localDate=')
        dates=line(html,'const today=').replace('localDate(new Date())',"'2027-01-03'")
        file=Path(t)/f'{name}-week.js';file.write_text(date+'\n'+dates+'\n'+week+"\nrequire('node:assert/strict').deepEqual(weekDates(),['2026-12-28','2026-12-29','2026-12-30','2026-12-31','2027-01-01','2027-01-02','2027-01-03']);console.log('Calendar: Monday through Sunday passed')")
        subprocess.run(['node',file],check=True)
    # Same semantic deadlines and the yellow text meets WCAG regular-text contrast.
    def lum(hexcode):
        vals=[int(hexcode[i:i+2],16)/255 for i in (1,3,5)]
        return sum(w*(v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4) for w,v in zip((.2126,.7152,.0722),vals))
    ratio=(lum('#FEF9C3')+.05)/(lum('#806600')+.05)
    assert ratio>=4.5,ratio
    print(f'Today text contrast: {ratio:.2f}:1')
print('All five documents: JS syntax and shared-token sync passed.')

# Approved v2.36 contract: compare the complete effective declaration map for
# the protected families, including all media/supports contexts; not screenshots.
import hashlib
clean=import_module('consolidate-css')
baseline=json.loads((root/'scripts'/'approved-ui-v236.json').read_text())
protected=r'(?i)(focus|\.day-dot|\.deadline-dot|\.day-indicators|\.agenda-legend|\.date-chip|\.state-chips|\.type-tab|\.filters-bar|\.filter-right|\.cs-input|\.pick\b|\.searchbox|\.phone-row|\.select-trigger|\.client-field|textarea|input\[|\binput\b)'
for name,h in views.items():
    d={}
    for m in clean.STYLE.finditer(h[:h.index('</head>')]):
        if 'cs-shared-design' in m[1]:continue
        for _,_,ctx,sel,ds in clean.rules(m[2]):
            if re.search(protected,sel):
                for _,_,prop,val in ds:d[(ctx,sel,prop)]=val
    digest=hashlib.sha256(json.dumps(sorted((k,v) for k,v in d.items()),ensure_ascii=False).encode()).hexdigest()
    assert [len(d),digest]==baseline[name],(name,'Protected approved rules changed',len(d),digest)
    assert 'filter-scroll' not in h and 'exitRegistration' not in h,(name,'Rejected UI returned')
for name,pattern in [('renderOrders',r'^function renderOrders\(.*?(?=\n(?:function |const |let |/\*|</script>)|\Z)'),('STATUS_FILTERS',r'^const STATUS_FILTERS=[^\n]+;$')]:
    actual=hashlib.sha256(re.search(pattern,shell,re.M|re.S)[0].strip().encode()).hexdigest()
    assert actual==baseline['filters_js'][name],(name,'Approved filter JS changed')
assert '--cs-focus:#C2410C' in sync.CSS
assert '--cs-today-dot:#EAB308' in sync.CSS
assert '--cs-control-border:var(--cs-gray-mid)' in sync.CSS
assert '--cs-gray-mid:#A0A0A0' in sync.CSS
assert "btn('Eliminar cliente','client-delete-confirm','danger solid','trash'" in shell
assert "btn('Eliminar aviso','confirm-delete-notice','danger solid','trash'" in shell
assert "'client-delete-cancel','outline'" in shell
assert "'cs-confirm'" in reg and 'id="confirmAction"' in reg
for name in ['mobile-detail','desktop-detail']:
    assert "classList.toggle('cs-confirm',destructive)" in views[name]
    assert "actions.filter(a=>a[1]==='danger')" in views[name]
    assert 'id="utility-close"' in views[name]
assert clean.process(shell)[0]==shell,'Historical cleanup must be idempotent'
print('Approved v2.36 contract: 1,379 effective CSS declarations and original filter functions; shared confirmation variants; cleanup idempotence passed.')

# Structural contract: every document owns a single canonical layout layer.
roles={'shell':'shell','registration':'registration','agenda':'agenda','mobile-detail':'mobile-detail','desktop-detail':'desktop-detail'}
for name,h in views.items():
    assert re.search(r'<body\b[^>]*data-cs-view="'+roles[name]+r'"',h),name
    assert h[:h.index('</head>')].count('--cs-section-gap:')==1,name
for role in ('--cs-row-avatar','--cs-dialog-body-gap','--cs-list-qty','--cs-row-gap','--cs-copy-gap'):
    assert role+':' in sync.CSS,role
assert '.topbar .heading-line{align-items:baseline' in sync.CSS
assert 'align-self:last baseline' in sync.CSS
assert 'body[data-cs-view="registration"] #pago.pay-page{gap:var(--cs-section-gap)}' in sync.CSS
assert 'body[data-cs-view="registration"] #contactResults .contact' in sync.CSS
print('Structural contract: document scoping, common spacing, baseline and customer list passed.')
assert '.client-view .client-view-copy{display:grid;min-width:0;flex:1;gap:var(--cs-copy-gap)}' in sync.CSS
assert '<strong>'+chr(39)+'+esc(c.name)+'+chr(39)+'</strong><span>'+chr(39)+'+esc(phone)+'+chr(39)+'</span>' in shell
assert "Se eliminará a '+esc(c.name)+'. Sus pedidos se conservarán." in shell
print('Client modal: stacked identity, concise confirmation, and shared layout passed.')
