import json,base64,re,sys,html
E=html.escape
def attrs(d): return (' '+json.dumps(d,ensure_ascii=False)) if d else ''
def group(cls,inner,tag='div',anchor=None):
    a={'className':cls}
    if tag!='div': a={'tagName':tag,**a}
    i=f' id="{anchor}"' if anchor else ''
    return f'<!-- wp:group{attrs(a)} -->\n<{tag}{i} class="wp-block-group {cls}">{inner}</{tag}>\n<!-- /wp:group -->\n'
def h(t,l=2,cls=''):
    a={}
    if l!=2:a['level']=l
    if cls:a['className']=cls
    return f'<!-- wp:heading{attrs(a)} -->\n<h{l} class="wp-block-heading{" "+cls if cls else ""}">{t}</h{l}>\n<!-- /wp:heading -->\n'
def p(t,cls=''):
    return f'<!-- wp:paragraph{attrs({"className":cls} if cls else {})} -->\n<p{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}>{t}</p>\n<!-- /wp:paragraph -->\n'
def img(src,alt,cls='',w=None,hh=None,link=None,cap=None,eager=False):
    a={'sizeSlug':'full'}
    if link:a['linkDestination']='custom'
    if cls:a['className']=cls
    d=f' width="{w}" height="{hh}"' if w else ''
    lo=' fetchpriority="high"' if eager else ' loading="lazy"'
    m=f'<img src="{src}" alt="{E(alt)}"{d}{lo}/>'
    if link:m=f'<a href="{link}">{m}</a>'
    c=f'<figcaption class="wp-element-caption">{cap}</figcaption>' if cap else ''
    return f'<!-- wp:image{attrs(a)} -->\n<figure class="wp-block-image size-full{" "+cls if cls else ""}">{m}{c}</figure>\n<!-- /wp:image -->\n'
def buttons(*bs):
    o=''
    for t,u,s in bs:
        k=f' is-style-{s}' if s else ''
        o+=f'<!-- wp:button{attrs({"className":k.strip()} if s else {})} -->\n<div class="wp-block-button{k}"><a class="wp-block-button__link wp-element-button" href="{u}">{t}</a></div>\n<!-- /wp:button -->'
    return f'<!-- wp:buttons -->\n<div class="wp-block-buttons">{o}</div>\n<!-- /wp:buttons -->\n'
A=lambda n:f'art/{n}.svg'
I=lambda n:f'img/{n}.webp'
def lk(t,u): return f'<a href="{u}">{t}</a>'

hero=group('lb-hero',
 group('lb-hero-text',
  h('Hi, I’m Latesh.<br>I learn things by building them.',1)+
  p('I’m an MBA student at IIM Lucknow, Batch of 2027. These days I mostly build with AI. Before this I scaled an online store and made websites for clients.')+
  buttons(('See my projects','#projects','')))+
 img(I('latesh'),'Latesh sitting at a wooden table outdoors, smiling','lb-photo',900,1019,eager=True)+
 group('lb-props',img(A('laptop'),'','',150,120)+img(A('chai'),'','',90,120)+img(A('notebook'),'','',170,90)+img(A('plant'),'','',130,170)),'section')
table=group('lb-table','')

def flow():
    s=[('calendar','Pick a free slot'),('approve','Each approver signs off'),('bell','Everyone gets notified'),('door','The room is booked')]
    return group('lb-flow',''.join(img(A(a),'','',120,120,cap=c) for a,c in s))
projects=group('lb-projects',
 group('lb-head',h('Things I’ve built with AI')+p('A mix of college projects and things I’ve built on my own.'))+
 group('lb-p2 lb-first',
  group('lb-p-text',h('Assessment Intelligence',3)+p('It finds out why students got an answer wrong.','lb-lead')+
   p('A teacher adds a question, a marking rubric and up to 50 student answers. The app groups the answers by the misunderstanding behind them, quotes the words that gave it away, and suggests one short lesson to fix it. The teacher approves, edits or rejects the plan.')+
   p(lk('Open the live site','https://assessment-intelligence.vercel.app/')+' '+lk('Code on GitHub','https://github.com/lateshb/Assessment-Intelligence'),'lb-links'))+
  img(I('assessment'),'Home page of Assessment Intelligence','lb-shot',1100,592,link='https://assessment-intelligence.vercel.app/'))+
 group('lb-call',
  img(A('calling'),'Drawing of a phone call where the agent asks about the home and the budget, then books a visit','lb-call-art',620,400)+
  group('lb-p-text',h('AI calling agent for real estate',3)+p('It calls people who asked about a property and finds out who is serious.','lb-lead')+
   p('The agent talks in Hindi or English and asks about area, budget and when they plan to buy. If the person is interested, it books a site visit. If not, it notes a better time to call or passes the call to a human.')+
   p('I built this one on my own.')))+
 group('lb-p2',
  group('lb-p-text',h('When AI does the grocery shopping',3)+p('Do shopping agents fall for the same tricks we do?','lb-lead')+
   p('We made 900 shopping tasks from real Zepto products and prices, and gave them to four Google AI models. Told to buy only what was on the list, they never added a snack. But tags like “Bestseller” and “% OFF” still changed what they picked.')+
   p(lk('Code and findings on GitHub','https://github.com/lateshb/qcom-agent-shopping'),'lb-links'))+
  img(I('shopping'),'Replay of one test: the AI agent picks the flour pack with the lowest price per kg','lb-shot',1100,493,link='https://github.com/lateshb/qcom-agent-shopping'))+
 group('lb-p3',
  group('lb-p-text',h('Campus venue booking',3)+p('One place to find a free room at IIM Lucknow and get it approved.','lb-lead')+
   p('A request moves through each approver in order, and every step is saved. Eighteen of us built it in three teams over about six weeks, with AI writing first drafts of the code from specs we had agreed on.')+
   p(lk('Code on GitHub','https://github.com/lateshb/venuemanagementsystem'),'lb-links'))+
  flow()),'section','projects')

store=group('lb-store',group('lb-in',
 group('lb-store-text',h('The online store I scaled')+
  p('I built Antivirus Bazaar from scratch in 2021. It sells antivirus licence keys, and the key reaches the customer’s email about a minute after they pay.')+
  p('I tried different ways to market it, kept what worked, and took it past 1,000 orders a year.')+
  p(lk('Visit antivirusbazaar.in','https://antivirusbazaar.in/'),'lb-links'))+
 img(I('antivirus'),'Home page of the Antivirus Bazaar store','lb-shot',1100,552,link='https://antivirusbazaar.in/')),'section','store')

sites=[('anp','ANP Privado','Property page for a channel partner, Pune','https://anpcorp.co.in/'),
('lodha','Lodha Massimo','Property page for a channel partner, Pune','https://lodhamassimo.bharatpropertyguide.com/'),
('kabinet','Kabinet Depot','Kitchen cabinet showroom, Newark, USA','https://kabinetdepot.projectenquiry.in/'),
('kohinoor','Kohinoor Westview Reserve','Property page for a marketing partner, Pune','https://kohinoorpune.projectenquiry.in/'),
('watershapes','Custom Watershapes','Pool builder, Florida, USA','https://www.customwatershapes.com/'),
('window','Window Repair Guys','Window repair, St. Catharines, Canada','https://windowrepair.projectenquiry.in/'),
('builder','Home builder site','Renovations and new homes, Townsville, Australia','https://constructions.projectenquiry.in/')]
web=group('lb-web',
 group('lb-head',h('Websites I made for clients')+
  p('I did website design and SEO as a freelancer, including under '+lk('Growth Samurai Studio','https://growthsamuraistudio.com/')+'. I worked with real estate channel partners, dental clinics and home service businesses. These are some of the sites I designed.'))+
 group('lb-sites',''.join(img(I(k),f'Home page of {n}','',760,362,link=u,cap=f'<strong>{n}</strong> {d}') for k,n,d,u in sites)),'section','websites')

steps=[('pencil','In school','Started freelancing','My first online gig was turning photos into sketches. Then I moved to websites and SEO.'),
('key','2021','Antivirus Bazaar','Built the store and learnt marketing, pricing and support by doing them.'),
('browser','2024 to 2025','Growth Samurai Studio','Did SEO and websites for clients, including dental clinics in the US.'),
('books','2025','IIM Lucknow','Joined the MBA programme, Batch of 2027.'),
('router','Summer 2026','Reliance Industries','Interned with Jio Home, on the portal its partners use.'),
('laptop','Now','Exploring AI','Trying new models, keeping up with what’s changing and building my own projects.')]
journey=group('lb-journey',
 group('lb-in',h('How I got here')+
 group('lb-steps',''.join(group('lb-step',img(A(a),'','',120,120)+p(y,'lb-when')+h(t,3)+p(d)) for a,y,t,d in steps))),'section','journey')

about=group('lb-about',
 h('About me')+
 group('lb-about-text',
 p('Business caught my interest early, and I started freelancing while I was still in school. That led to a store, then client work, then an MBA. On the way I picked up design, SEO, ads and enough code to ship my own ideas.')+
 p('I like work I can follow all the way, from a rough idea to someone using it. Right now most of that is AI: I try new models, build my own projects with them and see where they fall short.')+
 p('Outside work I go to the gym, read, and write down what I learn.')),'section','about')

writing=group('lb-writing',
 img(A('notebook'),'','lb-writing-art',170,90)+
 group('lb-writing-text',h('Notes and writing')+
  p('I write down what I learn, from Excel and ads to personal finance, fitness and life in general. Some of it is polished, a lot of it is rough notes.')+
  buttons(('Read the blog','/blog/',''))),'section','writing')

connect=group('lb-connect',group('lb-in',
 h('Let’s talk')+p('If you’re hiring, building something with AI, or curious about anything on this page, write to me. I’d like to hear what you’re working on.')+
 buttons(('contact@lateshbayad.com','mailto:contact@lateshbayad.com',''))+
 p(lk('LinkedIn','https://www.linkedin.com/in/lateshbayad')+' '+lk('GitHub','https://github.com/lateshb')+' '+lk('X','https://x.com/LateshBayad')+' '+lk('YouTube','https://www.youtube.com/@lateshbayad7116'),'lb-links'))+
 group('lb-props',img(A('chai-light'),'','',90,120)+img(A('chai-light'),'','',90,120)),'section','contact')
def page(preview): return hero+table+projects+store+web+journey+about+writing+connect+table
exec(open('pages.py').read())
