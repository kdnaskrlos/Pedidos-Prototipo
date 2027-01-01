"""One-time structural ownership migration. Local geometry now owned by
design-system.css is removed only for explicit selector/property/context pairs.
Protected fields, focus, filters, dots, transitions and JS are not rewritten."""
from pathlib import Path
from importlib import import_module
import re
sync=import_module('sync-design')
clean=import_module('consolidate-css')
ROOT=Path(__file__).resolve().parent.parent
# Only properties unconditionally supplied by the common rule for this selector.
# Avoid shorthand deletion when a component variant can depend on its other sides.
shell={
 '.topbar .heading-line':{'align-items'},
 '.client-copy':{'display','gap','min-width','flex'},
 '.client-row':{'display','align-items','gap','min-height','padding','min-width','width','flex-shrink'},
 '.client-view-copy':{'display','gap'},
 '.client-view-identity':{'align-items','gap'},
 '.client-view-contact':{'margin-top','padding'},
 '#dialog.client-view .client-view-contact':{'margin'},
 '#dialog.client-view .dialog-body':{'padding','gap'},
 '#dialog.client-view .dialog-footer':{'padding','gap'},
 '.notice-stepper-dialog .dialog-top .iconbtn':{'width','height'},
}
registration={
 '.contact-copy':{'display','gap','min-width','flex','text-align'},
 '.contact-avatar':{'width','height','display','place-items','flex'},
 '.garment-bar':{'align-items','gap'},
 '.summary-row':{'grid-template-columns','align-items'},
 '.pay-fields':{'grid-template-columns','gap'},
 '#pago.pay-page':{'gap'},
 '.summary-list':{'gap'},
 '.ref-strip':{'gap'},
 '.footer':{'gap'},
 '.steps':{'grid-template-columns'},
 '.step':{'justify-items','align-content'},
}
detail={
 '.order-payment-actions':{'margin-inline','padding-inline'},
 '.order-sheet-body>section:not([hidden])~section:not([hidden]):not(.cs-no-references)':{'margin-top'},
}
def transform(html,view):
    html=re.sub(r'<body(?![^>]*data-cs-view)(?=[\s>])',f'<body data-cs-view="{view}"',html,count=1)
    owners=shell if view in ('shell','agenda') else registration if view=='registration' else detail if view=='mobile-detail' else {}
    end=html.index('</head>'); head=html[:end]; removed=0
    def migrate(m):
        nonlocal removed
        if 'cs-shared-design' in m[1]:return m[0]
        css=m[2]; edits=[]
        for a,b,ctx,sel,ds in clean.rules(css):
            props=owners.get(sel,set())
            # Preserve intentional contextual variants except summary grid (shared across widths).
            if ctx and sel not in ('.summary-row','.notice-stepper-dialog .dialog-top .iconbtn'):continue
            hits=[(x,y) for x,y,p,v in ds if p in props]
            removed+=len(hits)
            if hits and len(hits)==len(ds):edits.append((a,b))
            else:edits.extend(hits)
        for a,b in sorted(edits,reverse=True):css=css[:a]+css[b:]
        return m[1]+css+'</style>'
    html=clean.STYLE.sub(migrate,head)+html[end:]
    print(view,'migrated',removed,'local declarations')
    return html
def run(html):
    for key,view in [('FICHA_DESKTOP_HTML','desktop-detail'),('FICHA_HTML','mobile-detail')]:
        html=sync.embedded(html,key,lambda h:transform(h,view))
    html=sync.embedded(html,'REGISTER_HTML_B64',lambda h:transform(sync.embedded(h,'AGENDA_SOURCE',lambda a:transform(a,'agenda'),True),'registration'),True)
    return transform(html,'shell')
if __name__=='__main__':
    path=ROOT/'index.html'
    path.write_text(run(path.read_text()).replace('2.38.1','2.39.0'))
