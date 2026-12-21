import datetime
P_=json.load(open('posts.json'))
CAT={4:('Guides','guides'),5:('Ideas and Insights','ideas-and-insights'),6:('Life','life')}
SUM={174:'Buying a home or a car, picking funds, insurance and tax basics.',152:'Small habits I try to keep up every day.',128:'Shortcuts, pivot tables, Power Query, formulas and DAX.',122:'Food, supplements, training, mobility and fixing aches.',1:'Short thoughts on business, habits and learning.',102:'Why everyone looks fine on social media, and what to do about it.',114:'Common doubts about Bitcoin, earning in crypto and Ethereum staking.',112:'Campaign structure, audiences, budgets, pixel tracking and ad copy.',106:'Keywords, conversion tracking, bidding, audiences and negative keywords.'}
posts=[]
for i,d in P_.items():
    c=d['categories'][0]; c=4 if c==1 else c
    dt=datetime.datetime.fromisoformat(d['date'])
    posts.append(dict(id=d['id'],t=html.unescape(d['title']).replace(' - ',': ') if False else html.unescape(d['title']),s=d['slug'],dt=dt,ds=f'{dt.day} {dt:%B %Y}',c=c,x=SUM[d['id']],body=re.sub(r'<!-- /?wp:.*?-->\n?','',d['content'],flags=re.S)))
posts.sort(key=lambda q:q['dt'],reverse=True)

# ---- block-theme templates (what WordPress will use) ----
QUERY='''<!-- wp:query {"query":{"perPage":10,"postType":"post","order":"desc","orderBy":"date","inherit":true},"className":"lb-list"} -->
<div class="wp-block-query lb-list"><!-- wp:post-template -->
<!-- wp:post-title {"level":2,"isLink":true} /-->
<!-- wp:post-excerpt {"showMoreOnNewLine":false} /-->
<!-- wp:group {"className":"lb-meta"} --><div class="wp-block-group lb-meta"><!-- wp:post-terms {"term":"category"} /--><!-- wp:post-date /--></div><!-- /wp:group -->
<!-- /wp:post-template -->
<!-- wp:query-pagination --><!-- wp:query-pagination-previous /--><!-- wp:query-pagination-numbers /--><!-- wp:query-pagination-next /--><!-- /wp:query-pagination -->
<!-- wp:query-no-results --><!-- wp:paragraph --><p>Nothing matches that. Try a shorter word, or go back to all posts.</p><!-- /wp:paragraph --><!-- /wp:query-no-results --></div>
<!-- /wp:query -->'''
HEAD='<!-- wp:template-part {"slug":"header","tagName":"header"} /-->\n'; FOOT='\n<!-- wp:template-part {"slug":"footer","tagName":"footer"} /-->'
SEARCH='<!-- wp:search {"label":"Search posts","buttonText":"Search"} /-->'
CATS='<!-- wp:categories {"className":"lb-cats"} /-->'
def bloghead(title,intro): return group('lb-bloghead',group('lb-hero-text',h(title,1)+(p(intro) if intro else ''))+group('lb-props',img(A('notebook'),'','',170,90)+img(A('chai'),'','',90,120)))+table
BI='Things I’ve learnt and wanted to remember. Some posts are finished, others are rough notes I keep adding to.'
import os
os.makedirs('site/templates',exist_ok=True)
W=lambda n,s:open('site/templates/'+n,'w').write(s)
W('home.html',HEAD+group('lb-blog',bloghead('Notes and writing',BI)+group('lb-tools',CATS+SEARCH)+QUERY,'main')+FOOT)
W('archive.html',HEAD+group('lb-blog',group('lb-plain','<!-- wp:query-title {"type":"archive","showPrefix":false} /-->')+group('lb-tools',CATS+SEARCH)+QUERY,'main')+FOOT)
W('search.html',HEAD+group('lb-blog',group('lb-plain','<!-- wp:query-title {"type":"search"} /-->')+group('lb-tools',CATS+SEARCH)+QUERY,'main')+FOOT)
ASK=group('lb-ask',p('Spotted a mistake or have a question? Write to me at '+lk('contact@lateshbayad.com','mailto:contact@lateshbayad.com')+'.'))
W('single.html',HEAD+group('lb-article',group('lb-article-head','<!-- wp:post-title {"level":1} /-->'+group('lb-meta','<!-- wp:post-terms {"term":"category"} /--><!-- wp:post-date /-->'))+'<!-- wp:post-content /-->'+ASK+group('lb-nextprev','<!-- wp:post-navigation-link {"type":"previous","label":"Older","showTitle":true} /--><!-- wp:post-navigation-link {"label":"Newer","showTitle":true} /-->'),'main')+FOOT)
W('page.html',HEAD+group('lb-article',group('lb-article-head','<!-- wp:post-title {"level":1} /-->')+'<!-- wp:post-content /-->','main')+FOOT)
n404=group('lb-404',img(A('spill'),'','',300,150))+table+group('lb-404-text',h('This page isn’t here.',1)+p('The link may be old, or I may have moved things around. My projects and notes are still where they were.')+buttons(('Go to the homepage','/',''),('Read the blog','/blog/','outline')))
W('404.html',HEAD+group('lb-lost',n404,'main')+FOOT)

def ul(*x): return '<!-- wp:list -->\n<ul class="wp-block-list">'+''.join(f'<!-- wp:list-item --><li>{i}</li><!-- /wp:list-item -->' for i in x)+'</ul>\n<!-- /wp:list -->\n'
M=lk('contact@lateshbayad.com','mailto:contact@lateshbayad.com')
UPD=p('Last updated: 22 December 2026')
privacy=UPD+p('This is a personal website. It has no accounts, no contact form, no ads and no visitor tracking tools. This page explains the little information that is still involved.')+\
 h('What gets collected')+ul('<strong>If you email me:</strong> I get your email address and whatever you write. I use it only to reply to you.','<strong>When you open a page:</strong> the company that hosts this site may keep standard server logs, such as your IP address, browser type and the page you asked for. These are used to keep the site running and secure.','<strong>Fonts:</strong> the two fonts on this site load from jsDelivr, a free file network. Like any website you open, it sees your IP address when your browser asks for them.')+\
 h('Cookies')+p('I don’t use cookies to track you. WordPress, which runs this site, sets cookies for people who log in to manage it. Visitors can’t create an account, so this doesn’t affect you.')+\
 h('Links to other sites')+p('My projects, client websites and social profiles are on other websites, and some posts link to videos or tools. Once you click through, their privacy policies apply.')+\
 h('Sharing')+p('I don’t sell or rent your information. I’d share it only if the law required me to.')+\
 h('Your choices')+p('You can ask me what I have about you, ask me to correct it, or ask me to delete our emails. Write to '+M+'.')+\
 h('Changes')+p('If I add something new, such as analytics or a contact form, I’ll update this page and the date at the top.')
terms=UPD+p('By using lateshbayad.com, you agree to these terms. I’ve kept them short.')+\
 h('My notes are not professional advice')+p('I write about money, tax, insurance, crypto, fitness and food from my own learning. I’m not a financial adviser, tax expert, doctor or trainer. Rules and prices change, and I may be wrong. Please check with a qualified person before you act on anything here.')+\
 h('Using my content')+p('The writing, photo and drawings on this site are mine unless I say otherwise. You can quote a short part and link back to the page. Please ask me before you copy a full post or use my photo.')+\
 h('Work I show here')+p('Client names, logos and website designs belong to their owners. I show them only as examples of work I did. The property pages were made for channel or marketing partners, and this site is not an official site of any builder or brand shown.')+\
 h('Projects and code')+p('My projects are shared for learning and may have bugs or stop working. If a code repository has its own licence, that licence applies to the code.')+\
 h('Other websites')+p('I link to websites I don’t control, so I’m not responsible for what’s on them.')+\
 h('Responsibility')+p('I try to keep the site accurate and running, but I can’t promise it always will be. As far as the law allows, I’m not responsible for losses that come from using it.')+\
 h('Law')+p('These terms follow the laws of India.')+\
 h('Contact')+p('Questions about these terms? Write to '+M+'.')
W('../page-privacy-policy.html',privacy); W('../page-terms.html',terms); W('../page-home.html',page(True))

# ---- preview: same markup, pages switched by address hash ----
strip=lambda s:re.sub(r'<!-- /?wp:.*?-->\n?','',s,flags=re.S)
def meta(q): return f'<div class="wp-block-group lb-meta"><div class="wp-block-post-terms"><a href="#/category/{CAT[q["c"]][1]}">{CAT[q["c"]][0]}</a></div><div class="wp-block-post-date"><time datetime="{q["dt"].date()}">{q["ds"]}</time></div></div>'
rows=''.join(f'<li data-cat="{CAT[q["c"]][1]}"><h2 class="wp-block-post-title"><a href="#/{q["s"]}">{E(q["t"])}</a></h2><div class="wp-block-post-excerpt"><p>{q["x"]}</p></div>{meta(q)}</li>' for q in posts)
cats=''.join(f'<li><a href="#/category/{s}">{n}</a> ({sum(q["c"]==k for q in posts)})</li>' for k,(n,s) in CAT.items())
blog=strip(bloghead('Notes and writing',BI))+f'''<div class="wp-block-group lb-tools"><ul class="wp-block-categories lb-cats"><li><a href="#/blog">All posts</a> ({len(posts)})</li>{cats}</ul>
<form role="search" class="wp-block-search"><label class="wp-block-search__label" for="q">Search posts</label><div class="wp-block-search__inside-wrapper"><input id="q" type="search" class="wp-block-search__input"><button class="wp-block-search__button wp-element-button">Search</button></div></form></div>
<div class="wp-block-query lb-list"><p class="lb-status" role="status"></p><ul class="wp-block-post-template">{rows}</ul><p class="lb-none" hidden>Nothing matches that. Try a shorter word, or go back to <a href="#/blog">all posts</a>.</p></div>'''
views=[('home','Latesh Bayad: projects, websites and notes',strip(page(True)),''),('blog','Notes and writing: Latesh Bayad',blog,'lb-blog')]
for i,q in enumerate(posts):
    o=posts[i+1] if i+1<len(posts) else None; n=posts[i-1] if i else None
    np=''.join(f'<div class="post-navigation-link-{k} wp-block-post-navigation-link"><span class="post-navigation-link__label">{l}</span> <a href="#/{z["s"]}">{E(z["t"])}</a></div>' for z,k,l in((o,'previous','Older'),(n,'next','Newer')) if z)
    bd=q['body'].replace('<img ','<img loading="lazy" ')
    views.append((q['s'],q['t']+': Latesh Bayad',f'<div class="wp-block-group lb-article-head"><h1 class="wp-block-post-title">{E(q["t"])}</h1>{meta(q)}</div><div class="entry-content wp-block-post-content">{bd}</div>{strip(ASK)}<div class="wp-block-group lb-nextprev">{np}</div>','lb-article'))
for s,t,b_ in(('privacy-policy','Privacy policy',privacy),('terms','Terms of use',terms)):
    views.append((s,t+': Latesh Bayad',f'<div class="wp-block-group lb-article-head"><h1 class="wp-block-post-title">{t}</h1></div><div class="entry-content wp-block-post-content">{strip(b_)}</div>','lb-article'))
views.append(('404','Page not found: Latesh Bayad',strip(n404),'lb-lost'))
body=''.join(f'<main class="{c}" data-view="{s}" data-title="{E(t)}" hidden>{b_}</main>' for s,t,b_,c in views)
body=body.replace('href="/blog/"','href="#/blog"').replace('href="/"','href="#/"')
css=open('site/style.css').read()
def b64(f): return base64.b64encode(open(f,'rb').read()).decode()
# each picture is stored once and reused
used=sorted(set(re.findall(r'src="((?:img|art)/[^"]+)"',body)))
mt=lambda f:'image/svg+xml' if f.endswith('svg') else 'image/webp'
seen=set()
def emb(m):
    f=m.group(1)
    if f in seen: return f'data-src="{f}"'
    seen.add(f); return f'data-key="{f}" src="data:{mt(f)};base64,{b64("site/"+f)}"'
body=re.sub(r'src="((?:img|art)/[^"]+)"',emb,body)
F='npm/node_modules/@fontsource-variable/platypi/files/platypi-latin-wght-normal.woff2'
FX='npm/node_modules/@fontsource/ysabeau-office/files/ysabeau-office-latin-%s-normal.woff2'
faces=f"@font-face{{font-family:Platypi;font-weight:300 800;src:url(data:font/woff2;base64,{b64(F)})}}"+''.join(f"@font-face{{font-family:'Ysabeau Office';font-weight:{w};src:url(data:font/woff2;base64,{b64(FX%w)})}}" for w in(400,600,700))
nav=[('Projects','#projects'),('Websites','#websites'),('My path','#journey'),('Blog','#/blog'),('Contact','#contact')]
links=''.join(f'<li><a href="{u}">{t}</a></li>' for t,u in nav)
doc=f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Latesh Bayad: projects, websites and notes</title>
<meta name="description" content="Latesh Bayad, MBA student at IIM Lucknow. AI projects, client websites and notes.">
<style>{faces}</style><style>{css}</style></head><body>
<a class="skip" href="#content">Skip to content</a>
<header class="lb-header"><a class="lb-name" href="#/">Latesh Bayad</a>
<nav aria-label="Main"><button class="lb-menu" type="button" aria-expanded="false" aria-controls="menu">Menu</button><ul id="menu">{links}</ul></nav></header>
<div id="content" tabindex="-1">{body}</div>
<footer class="lb-footer"><p>© Latesh Bayad 2026</p><ul><li><a href="#/blog">Blog</a></li><li><a href="#/privacy-policy">Privacy policy</a></li><li><a href="#/terms">Terms of use</a></li></ul></footer>
<script>
document.querySelectorAll('[data-src]').forEach(i=>i.src=document.querySelector('[data-key="'+i.dataset.src+'"]').src);
const b=document.querySelector('.lb-menu'),n=b.parentNode,V=[...document.querySelectorAll('[data-view]')],rows=[...document.querySelectorAll('.lb-list li')];
const set=o=>{{n.classList.toggle('open',o);b.setAttribute('aria-expanded',o);b.textContent=o?'Close':'Menu'}};
b.onclick=()=>set(!n.classList.contains('open'));
n.addEventListener('keydown',e=>{{if(e.key==='Escape'){{set(false);b.focus()}}}});
function show(cat,q){{let k=0;q=(q||'').trim().toLowerCase();rows.forEach(r=>{{const ok=(!cat||r.dataset.cat===cat)&&(!q||r.textContent.toLowerCase().includes(q));r.hidden=!ok;k+=ok}});
 document.querySelector('.lb-none').hidden=k>0;document.querySelector('.lb-status').textContent=q?k+(k===1?' post':' posts')+' for “'+q+'”':'';
 document.querySelectorAll('.lb-cats a').forEach(a=>{{const on=!q&&a.getAttribute('href')===(cat?'#/category/'+cat:'#/blog');on?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current')}})}}
function go(first){{let h=decodeURIComponent(location.hash);if(h==='#content')return;set(false);
 let v='home',c='';if(h.startsWith('#/')){{v=h.slice(2)||'home';if(v.startsWith('category/')){{c=v.slice(9);v='blog'}}}}
 let m=V.find(x=>x.dataset.view===v)||V.find(x=>x.dataset.view==='404');
 V.forEach(x=>x.hidden=x!==m);document.title=m.dataset.title;if(v==='blog'){{document.getElementById('q').value='';show(c)}}
 const t=h&&!h.startsWith('#/')&&document.querySelector(h);t?t.scrollIntoView():scrollTo({{top:0,behavior:'instant'}});}}
addEventListener('hashchange',()=>go());
document.querySelector('.wp-block-search').onsubmit=e=>{{e.preventDefault();show('',document.getElementById('q').value)}};
document.querySelectorAll('.entry-content a[href^="#"]').forEach(a=>a.onclick=e=>{{const t=document.getElementById(decodeURIComponent(a.hash.slice(1)));if(t){{e.preventDefault();t.scrollIntoView()}}}});
go();
</script></body></html>'''
open('site/preview.html','w').write(doc); print(len(doc)//1024,'KB'); 
mine=strip(page(True))+privacy+terms+n404+BI+' '.join(SUM.values()); print('em dashes in my text:',mine.count('—'))
