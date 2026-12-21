import json,os,re,html,glob,shutil
E_=html.escape
RAW='https://raw.githubusercontent.com/lateshb/latesh-site/main/assets/'
MEDIA=json.load(open('media.json')) if os.path.exists('media.json') else {}
def m(key):
    if key in MEDIA: return MEDIA[key]
    folder,name=key.split('/'); return {'id':0,'url':RAW+('images/'+name+'.webp' if folder=='img' else 'art/'+name+'.png')}
src=open('build.py').read()
src=src[:src.index("exec(open('pages.py')")]
a=src.index('def img('); b=src.index('def buttons(')
src=src[:a]+'''def img(key,alt,cls='',w=None,hh=None,link=None,cap=None,eager=False):
    md=m(key); at={}
    if md['id']: at['id']=md['id']
    at['sizeSlug']='full'; at['linkDestination']='custom' if link else 'none'
    if cls: at['className']=cls
    ic=f' class="wp-image-{md["id"]}"' if md['id'] else ''
    t=f'<img src="{md["url"]}" alt="{E(alt)}"{ic}/>'
    if link: t=f'<a href="{link}">{t}</a>'
    c=f'<figcaption class="wp-element-caption">{cap}</figcaption>' if cap else ''
    return f'<!-- wp:image{attrs(at)} -->\\n<figure class="wp-block-image size-full{" "+cls if cls else ""}">{t}{c}</figure>\\n<!-- /wp:image -->\\n'
'''+src[b:]
src=src.replace("A=lambda n:f'art/{n}.svg'","A=lambda n:'art/'+n").replace("I=lambda n:f'img/{n}.webp'","I=lambda n:'img/'+n")
src=src.replace("'/blog/'","'/blog/'")
exec(src)
ps=open('pages.py').read()
ps=ps[:ps.index('# ---- preview')]
T='"theme":"twentytwentyfive"'
OPEN='<!-- wp:group {"className":"lb-site","layout":{"type":"default"}} -->\n<div class="wp-block-group lb-site">'+f'<!-- wp:template-part {{"slug":"lb-header",{T},"tagName":"header"}} /-->\n'
CLOSE=f'\n<!-- wp:template-part {{"slug":"lb-footer",{T},"tagName":"footer"}} /--></div>\n<!-- /wp:group -->'
ps=ps.replace("""HEAD='<!-- wp:template-part {"slug":"header","tagName":"header"} /-->\\n'; FOOT='\\n<!-- wp:template-part {"slug":"footer","tagName":"footer"} /-->'""","HEAD=OPEN; FOOT=CLOSE")
ps=ps.replace('<!-- wp:post-date /-->','<!-- wp:post-date {"format":"j F Y"} /-->')
ps=ps.replace('<!-- wp:categories {"className":"lb-cats"} /-->','<!-- wp:categories {"showPostCounts":true,"className":"lb-cats"} /-->')
ps=ps.replace('<!-- wp:post-content /-->','<!-- wp:post-content {"layout":{"type":"default"}} /-->')
ps=ps.replace("os.makedirs('site/templates',exist_ok=True)","os.makedirs('out/templates',exist_ok=True)").replace("open('site/templates/'+n,'w')","open('out/templates/'+n,'w')")
ps=ps.replace("W('../page-privacy-policy.html',privacy); W('../page-terms.html',terms); W('../page-home.html',page(True))","")
os.makedirs('out/pages',exist_ok=True); os.makedirs('out/parts',exist_ok=True)
exec(ps)
assert 'slug":"header"' not in open('out/templates/single.html').read()
# blog preview page template: same as the blog index but not tied to the main query
open('out/templates/lb-blog.html','w').write(open('out/templates/home.html').read().replace('"inherit":true','"inherit":false'))
open('out/templates/lb-landing.html','w').write(OPEN+'<!-- wp:group {"tagName":"main","className":"lb-main"} -->\n<main class="wp-block-group lb-main"><!-- wp:post-content {"layout":{"type":"default"}} /--></main>\n<!-- /wp:group -->'+CLOSE)
open('out/templates/lb-page.html','w').write(open('out/templates/page.html').read())
nav=[('Projects','/#projects'),('Websites','/#websites'),('My path','/#journey'),('Blog','/blog/'),('Contact','/#contact')]
links=''.join(f'<!-- wp:navigation-link {{"label":"{t}","url":"{u}","kind":"custom","isTopLevelLink":true}} /-->' for t,u in nav)
open('out/parts/lb-header.html','w').write('<!-- wp:group {"className":"lb-header"} -->\n<div class="wp-block-group lb-header"><!-- wp:site-title {"level":0,"className":"lb-name"} /-->\n<!-- wp:navigation {"overlayMenu":"mobile","hasIcon":false,"className":"lb-nav","ariaLabel":"Main"} -->'+links+'<!-- /wp:navigation --></div>\n<!-- /wp:group -->')
open('out/parts/lb-footer.html','w').write(group('lb-footer',p('© Latesh Bayad 2026')+p(lk('Blog','/blog/')+' '+lk('Privacy policy','/privacy-policy/')+' '+lk('Terms of use','/terms/'),'lb-foot-links')))
open('out/pages/home.html','w').write(page(True))
open('out/pages/privacy-policy.html','w').write(privacy); open('out/pages/terms.html','w').write(terms)
json.dump({str(q['id']):q['x'] for q in posts},open('out/excerpts.json','w'),ensure_ascii=False,indent=1)

# styles: scope every rule to .lb-site so nothing else on the site changes
css=open('site/style.css').read().replace('.entry-content','.lb-article .entry-content')
extra='''
.lb-header{display:flex;justify-content:space-between;align-items:center;gap:1rem}
.lb-name{margin:0}.lb-name a{font-family:Platypi,serif;font-weight:500;font-size:1.5rem;text-decoration:none;display:inline-block;padding:.5rem 0}
.lb-nav .wp-block-navigation__container{gap:1.75rem}
.lb-nav .wp-block-navigation-item__content{display:block;padding:.6rem 0;font-weight:600;text-decoration:none}
.lb-nav .wp-block-navigation-item__content:hover{text-decoration:underline;text-decoration-color:var(--pink);text-decoration-thickness:2px}
.lb-nav .wp-block-navigation__responsive-container-open{font:700 1.0625rem "Ysabeau Office",sans-serif;color:var(--ink);border:3px solid var(--ink);border-radius:4px;padding:.5rem 1rem;min-height:44px;background:transparent}
.lb-nav .wp-block-navigation__responsive-container-open:hover{background:var(--ink);color:var(--paper)}
.lb-nav .wp-block-navigation__responsive-container.is-menu-open{background:var(--paper);color:var(--ink);padding:1.25rem var(--side)}
.lb-nav .is-menu-open .wp-block-navigation__container{gap:.25rem}
.lb-nav .is-menu-open .wp-block-navigation-item__content{font-size:1.5rem;padding:.6rem 0}
.lb-nav .wp-block-navigation__responsive-container-close{min-width:44px;min-height:44px;color:var(--ink)}
.lb-foot-links{display:flex;flex-wrap:wrap;gap:0 1.5rem}
.lb-foot-links a{display:inline-block;padding:.6rem 0}
.lb-flow img{width:7.5rem}
.lb-cats li{font-weight:600}
.wp-block-post-excerpt__excerpt{margin:0}
a:not(.wp-element-button):hover{text-decoration-line:underline}
.wp-block-button__link:hover{text-decoration:none}
.post-navigation-link__title{display:block}
'''
RESET=':is(.is-layout-flow,.is-layout-constrained)>*{margin-block-start:0;margin-block-end:0}\n'
def scope_sel(s):
    s=s.strip()
    if not s: return s
    if s.startswith(':root'): return '.lb-site'+s[5:]
    if s=='html': return 'html:has(.lb-site)'
    if s=='body': return '.lb-site'
    if s.startswith('.skip') or s.startswith('#content'): return None
    return '.lb-site '+s
def scope(block):
    out=[];i=0
    while i<len(block):
        j=block.find('{',i)
        if j<0: break
        head=block[i:j].strip(); depth=1;k=j+1
        while depth:
            depth+= {'{':1,'}':-1}.get(block[k],0); k+=1
        body=block[j+1:k-1]
        head=re.sub(r'/\\*.*?\\*/','',head,flags=re.S).strip()
        if head.startswith('@media'): out.append(head+'{'+scope(body)+'}')
        else:
            parts=[];d=0;cur=''
            for ch in head:
                d+=(ch=='(')-(ch==')')
                if ch==',' and d==0: parts.append(cur);cur=''
                else: cur+=ch
            parts.append(cur)
            if any(x in head for x in ('.lb-menu','.lb-header ul','.lb-header li','.open ul')): i=k; continue
            sels=[x for x in (scope_sel(s) for s in parts) if x]
            if sels: out.append(','.join(sels)+'{'+body+'}')
        i=k
    return '\n'.join(out)
scoped='body:has(.lb-site){background:#EEF1DF;margin:0}\n'+scope(RESET+css+extra)
open('out/site.css','w').write(scoped)
print('css bytes',len(scoped),'unscoped rules:',[l for l in scoped.split('\\n') if l and not (l.startswith('.lb-site') or l.startswith('@media') or l.startswith('html:has') or l.startswith('body:has'))][:5])
