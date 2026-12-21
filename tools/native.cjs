// Builds the site as native blocks (colours, fonts, spacing in block settings).
require('global-jsdom/register');
globalThis.matchMedia ||= ()=>({matches:false,addListener(){},removeListener(){},addEventListener(){},removeEventListener(){}});
globalThis.ResizeObserver ||= class{observe(){}unobserve(){}disconnect(){}};
const fs=require('fs');
const {registerCoreBlocks}=require('@wordpress/block-library');
const {createBlock:B,serialize}=require('@wordpress/blocks');
registerCoreBlocks();
const M=JSON.parse(fs.readFileSync(__dirname+'/../wordpress/media.json','utf8'));
const OUT=__dirname+'/../build/'; fs.mkdirSync(OUT,{recursive:true});
const C=s=>`var:preset|color|${s}`, SP=s=>s==='0'?'0':`var:preset|spacing|${s}`;
const INK3={width:'3px',color:C('contrast'),radius:'4px',style:'solid'};

// ---------- helpers ----------
const sec=(inner,o={})=>B('core/group',{tagName:'section',align:'full',anchor:o.id,backgroundColor:o.bg,textColor:o.fg,
  layout:{type:'constrained'},
  style:{spacing:{margin:{top:'0',bottom:'0'},padding:{top:SP(o.pt??'80'),bottom:SP(o.pb??'80')}},
    ...(o.link?{elements:{link:{color:{text:C(o.link)}}}}:{})}},inner);
const grp=(inner,a={})=>B('core/group',{layout:{type:'default'},...a},inner);
const wide=(inner,a={})=>grp(inner,{align:'wide',...a});
const row=(inner,a={})=>B('core/group',{layout:{type:'flex',flexWrap:'wrap',...(a.flex||{})},...Object.fromEntries(Object.entries(a).filter(([k])=>k!=='flex'))},inner);
const h=(t,level=2,a={})=>B('core/heading',{level,content:t,...a});
const p=(t,a={})=>B('core/paragraph',{content:t,...a});
const lead=t=>p(t,{fontSize:'large',textColor:'accent-3',style:{typography:{fontWeight:'600',lineHeight:'1.35'}}});
const lk=(t,u)=>`<a href="${u}">${t}</a>`;
const links=(...l)=>p(l.map(([t,u])=>lk(t,u)).join(' &nbsp; '),{style:{typography:{fontWeight:'700'}}});
const img=(k,alt='',a={})=>B('core/image',{id:M[k].id,url:M[k].url,alt,sizeSlug:'full',linkDestination:a.href?'custom':'none',...a});
const shot=(k,alt,href)=>img(k,alt,{href,style:{border:INK3}});
const btns=(...bs)=>B('core/buttons',{},bs.map(b=>B('core/button',{text:b.t,url:b.u,...(b.a||{})})));
const cols=(colsArr,a={})=>B('core/columns',{align:'wide',style:{spacing:{blockGap:{left:SP('70'),top:SP('50')}}},...a},
  colsArr.map(([w,inner,ca])=>B('core/column',{width:w,...(ca||{})},inner)));
const mt=v=>({style:{spacing:{margin:{top:SP(v)}}}});
const table=()=>grp([],{align:'full',className:'lb-grain',backgroundColor:'wood',
  style:{dimensions:{minHeight:'52px'},spacing:{margin:{top:'0',bottom:'0'}},border:{top:{color:C('contrast'),width:'3px',style:'solid'}}}});

// ---------- homepage ----------
const prop=(k,w)=>img(k,'',{width:w+'px'});
const hero=sec([cols([
  ['58%',[
    grp([
      h('Hi, I’m Latesh.<br>I learn things by building them.',1),
      p('I’m an MBA student at IIM Lucknow, Batch of 2027. These days I mostly build with AI. Before this I scaled an online store and made websites for clients.',{fontSize:'large',style:{typography:{fontWeight:'400',lineHeight:'1.5'}}}),
      btns({t:'See my projects',u:'#projects'}),
    ],{style:{spacing:{blockGap:SP('40'),padding:{top:SP('60'),bottom:SP('50')}}}}),
    row([prop('art/laptop',130),prop('art/chai',70),prop('art/notebook',170),prop('art/plant',100)],
      {className:'lb-hide-mobile',flex:{verticalAlignment:'bottom',flexWrap:'nowrap'},style:{spacing:{blockGap:SP('50')}}}),
  ]],
  ['42%',[img('img/latesh','Latesh sitting at a wooden table outdoors, smiling',
     {style:{border:{radius:{topLeft:'160px',topRight:'0px',bottomLeft:'0px',bottomRight:'0px'}}}})],{verticalAlignment:'bottom'}],
],{style:{spacing:{blockGap:{left:SP('70'),top:SP('40')},margin:{bottom:'0'}}}})],{pt:'40',pb:'0'});

const flowStep=(k,c)=>img(k,'',{width:'110px',caption:c});
const projects=sec([
  wide([h('Things I’ve built with AI'),p('A mix of college projects and things I’ve built on my own.')],{style:{spacing:{blockGap:SP('30')}}}),
  cols([
    ['42%',[h('Assessment Intelligence',3),lead('It finds out why students got an answer wrong.'),
      p('A teacher adds a question, a marking rubric and up to 50 student answers. The app groups the answers by the misunderstanding behind them, quotes the words that gave it away, and suggests one short lesson to fix it. The teacher approves, edits or rejects the plan.'),
      links(['Open the live site','https://assessment-intelligence.vercel.app/'],['Code on GitHub','https://github.com/lateshb/Assessment-Intelligence'])]],
    ['58%',[shot('img/assessment','Home page of Assessment Intelligence','https://assessment-intelligence.vercel.app/')]],
  ],{verticalAlignment:'center',...mt('60')}),
  wide([cols([
    ['45%',[img('art/calling','Drawing of a phone call where the agent asks about the home and the budget, then books a visit')]],
    ['55%',[h('AI calling agent for real estate',3),
      p('It calls people who asked about a property and finds out who is serious.',{fontSize:'large',style:{typography:{fontWeight:'600',lineHeight:'1.35'}}}),
      p('The agent talks in Hindi or English and asks about area, budget and when they plan to buy. If the person is interested, it books a site visit. If not, it notes a better time to call or passes the call to a human.'),
      p('I built this one on my own.')]],
  ],{verticalAlignment:'center'})],{backgroundColor:'accent-1',style:{border:INK3,spacing:{padding:{top:SP('50'),bottom:SP('50'),left:SP('50'),right:SP('50')},margin:{top:SP('80')}}}}),
  cols([
    ['42%',[h('When AI does the grocery shopping',3),lead('Do shopping agents fall for the same tricks we do?'),
      p('We made 900 shopping tasks from real Zepto products and prices, and gave them to four Google AI models. Told to buy only what was on the list, they never added a snack. But tags like “Bestseller” and “% OFF” still changed what they picked.'),
      links(['Code and findings on GitHub','https://github.com/lateshb/qcom-agent-shopping'])]],
    ['58%',[shot('img/shopping','Replay of one test: the AI agent picks the flour pack with the lowest price per kg','https://github.com/lateshb/qcom-agent-shopping')]],
  ],{verticalAlignment:'center',...mt('80')}),
  cols([
    ['50%',[grp([flowStep('art/calendar','1. Pick a free slot'),flowStep('art/approve','2. Each approver signs off'),
      flowStep('art/bell','3. Everyone gets notified'),flowStep('art/door','4. The room is booked')],
      {layout:{type:'grid',columnCount:2},style:{spacing:{blockGap:SP('50')}}})]],
    ['50%',[h('Campus venue booking',3),lead('One place to find a free room at IIM Lucknow and get it approved.'),
      p('A request moves through each approver in order, and every step is saved. Eighteen of us built it in three teams over about six weeks, with AI writing first drafts of the code from specs we had agreed on.'),
      links(['Code on GitHub','https://github.com/lateshb/venuemanagementsystem'])]],
  ],{verticalAlignment:'center',...mt('80')}),
],{id:'projects'});

const store=sec([cols([
  ['42%',[h('The online store I scaled'),
    p('I built Antivirus Bazaar from scratch in 2021. It sells antivirus licence keys, and the key reaches the customer’s email about a minute after they pay.'),
    p('I tried different ways to market it, kept what worked, and took it past 1,000 orders a year.'),
    links(['Visit antivirusbazaar.in','https://antivirusbazaar.in/'])]],
  ['58%',[img('img/antivirus','Home page of the Antivirus Bazaar store',{href:'https://antivirusbazaar.in/',style:{border:{width:'3px',color:C('accent-1'),radius:'4px',style:'solid'}}})]],
],{verticalAlignment:'center'})],{id:'store',bg:'accent-3',fg:'accent-5',link:'accent-5'});

const sites=[['img/anp','ANP Privado','Property page for a channel partner, Pune','https://anpcorp.co.in/'],
['img/lodha','Lodha Massimo','Property page for a channel partner, Pune','https://lodhamassimo.bharatpropertyguide.com/'],
['img/kabinet','Kabinet Depot','Kitchen cabinet showroom, Newark, USA','https://kabinetdepot.projectenquiry.in/'],
['img/kohinoor','Kohinoor Westview Reserve','Property page for a marketing partner, Pune','https://kohinoorpune.projectenquiry.in/'],
['img/watershapes','Custom Watershapes','Pool builder, Florida, USA','https://www.customwatershapes.com/'],
['img/window','Window Repair Guys','Window repair, St. Catharines, Canada','https://windowrepair.projectenquiry.in/'],
['img/builder','Home builder site','Renovations and new homes, Townsville, Australia','https://constructions.projectenquiry.in/']];
const web=sec([
  cols([['45%',[h('Websites I made for clients')]],
    ['55%',[p('I did website design and SEO as a freelancer, including under '+lk('Growth Samurai Studio','https://growthsamuraistudio.com/')+'. I worked with real estate channel partners, dental clinics and home service businesses. These are some of the sites I designed.')]]]),
  wide(sites.map(([k,n,d,u])=>grp([shot(k,`Home page of ${n}`,u),
      p(n,{fontFamily:'platypi',fontSize:'large',style:{typography:{fontWeight:'500'},spacing:{margin:{top:SP('30')}}}}),
      p(d,{fontSize:'small',style:{spacing:{margin:{top:'0.25rem'}}}})])),
    {layout:{type:'grid',minimumColumnWidth:'20rem'},style:{spacing:{blockGap:SP('60'),margin:{top:SP('60')}}}}),
],{id:'websites'});

const steps=[['art/pencil','In school','Started freelancing','My first online gig was turning photos into sketches. Then I moved to websites and SEO.'],
['art/key','2021','Antivirus Bazaar','Built the store and learnt marketing, pricing and support by doing them.'],
['art/browser','2024 to 2025','Growth Samurai Studio','Did SEO and websites for clients, including dental clinics in the US.'],
['art/books','2025','IIM Lucknow','Joined the MBA programme, Batch of 2027.'],
['art/router','Summer 2026','Reliance Industries','Interned with Jio Home, on the portal its partners use.'],
['art/laptop','Now','Exploring AI','Trying new models, keeping up with what’s changing and building my own projects.']];
const journey=sec([
  wide([h('How I got here')]),
  wide(steps.map(([k,y,t,d])=>grp([
      row([img(k,'',{width:'96px'})],{style:{border:{bottom:{color:C('wood'),width:'12px',style:'solid'}},spacing:{padding:{bottom:'0'}}}}),
      p(y,{textColor:'accent-4',style:{typography:{fontWeight:'700'},spacing:{margin:{top:SP('40')}}}}),
      h(t,3,{fontSize:'large',style:{spacing:{margin:{top:'0.25rem'}}}}),
      p(d,{fontSize:'small',style:{spacing:{margin:{top:SP('20')}}}})])),
    {layout:{type:'grid',minimumColumnWidth:'14rem'},style:{spacing:{blockGap:SP('60'),margin:{top:SP('60')}}}}),
],{id:'journey',bg:'accent-5'});

const about=sec([cols([
  ['35%',[h('About me')]],
  ['65%',[p('Business caught my interest early, and I started freelancing while I was still in school. That led to a store, then client work, then an MBA. On the way I picked up design, SEO, ads and enough code to ship my own ideas.',{fontSize:'large'}),
    p('I like work I can follow all the way, from a rough idea to someone using it. Right now most of that is AI: I try new models, build my own projects with them and see where they fall short.',{fontSize:'large'}),
    p('Outside work I go to the gym, read, and write down what I learn.',{fontSize:'large'})]],
])],{id:'about'});

const writing=sec([cols([
  ['35%',[img('art/notebook','',{width:'260px'})]],
  ['65%',[h('Notes and writing'),
    p('I write down what I learn, from Excel and ads to personal finance, fitness and life in general. Some of it is polished, a lot of it is rough notes.'),
    btns({t:'Read the blog',u:'/blog/'})]],
],{verticalAlignment:'center'})],{id:'writing',pt:'0'});

const contact=sec([cols([
  ['65%',[h('Let’s talk'),
    p('If you’re hiring, building something with AI, or curious about anything on this page, write to me. I’d like to hear what you’re working on.',{fontSize:'large'}),
    btns({t:'contact@lateshbayad.com',u:'mailto:contact@lateshbayad.com',a:{backgroundColor:'accent-1',textColor:'contrast',style:{border:{color:C('accent-1')}}}}),
    links(['LinkedIn','https://www.linkedin.com/in/lateshbayad'],['GitHub','https://github.com/lateshb'],['X','https://x.com/LateshBayad'],['YouTube','https://www.youtube.com/@lateshbayad7116'])],
    {style:{spacing:{padding:{bottom:SP('80')},blockGap:SP('40')}}}],
  ['35%',[row([img('art/chai-light','',{width:'100px'}),img('art/chai-light','',{width:'100px'})],
     {flex:{justifyContent:'right',verticalAlignment:'bottom'},className:'lb-hide-mobile'})],{verticalAlignment:'bottom'}],
],{style:{spacing:{blockGap:{left:SP('70')},margin:{bottom:'0'}}}})],{id:'contact',bg:'accent-3',fg:'accent-5',link:'accent-5',pb:'0'});

const home=[hero,table(),projects,store,web,journey,about,writing,contact,table()];
fs.writeFileSync(OUT+'home.html',serialize(home));

// ---------- parts ----------
const navLink=(label,url)=>B('core/navigation-link',{label,url,kind:'custom',isTopLevelLink:true});
const header=B('core/group',{align:'full',layout:{type:'constrained'},style:{spacing:{padding:{top:SP('30'),bottom:SP('30')}}}},[
  B('core/group',{align:'wide',layout:{type:'flex',justifyContent:'space-between',flexWrap:'nowrap'}},[
    B('core/site-title',{level:0,fontFamily:'platypi',style:{typography:{fontSize:'1.5rem',fontWeight:'500'},elements:{link:{typography:{textDecoration:'none'}}}}}),
    B('core/navigation',{overlayMenu:'mobile',hasIcon:false,ariaLabel:'Main',overlayBackgroundColor:'accent-5',overlayTextColor:'contrast',
      style:{typography:{fontWeight:'600',textDecoration:'none'},spacing:{blockGap:SP('50')}}},
      [navLink('Projects','/#projects'),navLink('Websites','/#websites'),navLink('My path','/#journey'),navLink('Blog','/blog/'),navLink('Contact','/#contact')]),
  ])]);
fs.writeFileSync(OUT+'header.html',serialize([header]));
const footer=B('core/group',{align:'full',layout:{type:'constrained'},style:{spacing:{padding:{top:SP('40'),bottom:SP('40')},margin:{top:'0'}}}},[
  B('core/group',{align:'wide',layout:{type:'flex',justifyContent:'space-between',flexWrap:'wrap'}},[
    p('© Latesh Bayad 2026'),
    B('core/navigation',{overlayMenu:'never',ariaLabel:'Footer',style:{spacing:{blockGap:SP('40')}}},
      [navLink('Blog','/blog/'),navLink('Privacy policy','/privacy-policy/'),navLink('Terms of use','/terms/')]),
  ])]);
fs.writeFileSync(OUT+'footer.html',serialize([footer]));

// ---------- templates ----------
const part=slug=>B('core/template-part',{slug,theme:'twentytwentyfive',tagName:slug==='lb-header'?'header':'footer'});
const main=(inner,a={})=>B('core/group',{tagName:'main',layout:{type:'constrained'},style:{spacing:{margin:{top:'0'}}},...a},inner);
const tpl=(name,inner)=>fs.writeFileSync(OUT+'tpl-'+name+'.html',serialize([part('lb-header'),...inner,part('lb-footer')]));

tpl('lb-landing',[main([B('core/post-content',{align:'full',layout:{type:'constrained'}})],{style:{spacing:{margin:{top:'0'},padding:{top:'0',bottom:'0'}}}})]);

const tools=()=>wide([B('core/categories',{displayAsDropdown:true,showPostCounts:true,label:'Topic',showLabel:true}),
  B('core/search',{label:'Search posts',buttonText:'Search',buttonPosition:'button-outside',buttonUseIcon:false,width:320,widthUnit:'px'})],
  {layout:{type:'flex',justifyContent:'space-between',flexWrap:'wrap',verticalAlignment:'bottom'},style:{spacing:{margin:{top:SP('60')}}}});
const list=()=>B('core/query',{queryId:1,query:{perPage:10,pages:0,offset:0,postType:'post',order:'desc',orderBy:'date',inherit:true},align:'wide',
  style:{spacing:{margin:{top:SP('40'),bottom:SP('80')}}}},[
  B('core/post-template',{style:{spacing:{blockGap:'0'}}},[
    B('core/group',{style:{border:{bottom:{color:C('contrast'),width:'1px',style:'solid'}},spacing:{padding:{top:SP('40'),bottom:SP('40')}}},layout:{type:'default'}},[
      B('core/columns',{style:{spacing:{blockGap:{left:SP('50'),top:SP('20')},margin:{bottom:'0'}}}},[
        B('core/column',{width:'40%'},[B('core/post-title',{level:2,isLink:true,fontSize:'x-large'})]),
        B('core/column',{width:'40%'},[B('core/post-excerpt',{showMoreOnNewLine:false,moreText:''})]),
        B('core/column',{width:'20%'},[B('core/post-terms',{term:'category',fontSize:'small',style:{typography:{fontWeight:'700'}}}),
          B('core/post-date',{format:'j F Y',fontSize:'small',style:{spacing:{margin:{top:SP('20')}}}})]),
      ])])]),
  B('core/query-pagination',{style:{spacing:{margin:{top:SP('50')}}}},[B('core/query-pagination-previous'),B('core/query-pagination-numbers'),B('core/query-pagination-next')]),
  B('core/query-no-results',{},[p('Nothing matches that. Try a shorter word, or go back to all posts.')]),
]);
tpl('home',[main([
  cols([['65%',[h('Notes and writing',1),p('Things I’ve learnt and wanted to remember. Some posts are finished, others are rough notes I keep adding to.',{fontSize:'large'})],{verticalAlignment:'bottom'}],
    ['35%',[row([img('art/notebook','',{width:'170px'}),img('art/chai','',{width:'70px'})],{className:'lb-hide-mobile',flex:{justifyContent:'right',verticalAlignment:'bottom',flexWrap:'nowrap'}})],{verticalAlignment:'bottom'}]],
    {style:{spacing:{blockGap:{left:SP('60')},margin:{bottom:'0'},padding:{top:SP('60')}}}}),
  table(), tools(), list()])]);
for (const [n,type] of [['archive','archive'],['search','search']])
  tpl(n,[main([wide([B('core/query-title',{type,showPrefix:false,level:1})],{style:{spacing:{padding:{top:SP('60')}}}}),tools(),list()])]);
tpl('single',[main([
  grp([B('core/post-title',{level:1}),row([B('core/post-terms',{term:'category',style:{typography:{fontWeight:'700'}}}),B('core/post-date',{format:'j F Y'})],{fontSize:'small',style:{spacing:{blockGap:SP('40')}}})],
    {style:{border:{bottom:{color:C('contrast'),width:'3px',style:'solid'}},spacing:{padding:{top:SP('60'),bottom:SP('40')},blockGap:SP('30')}}}),
  B('core/post-content',{layout:{type:'constrained'},style:{spacing:{margin:{top:SP('50')}}}}),
  grp([p('Spotted a mistake or have a question? Write to me at <a href="mailto:contact@lateshbayad.com">contact@lateshbayad.com</a>.')],
    {backgroundColor:'accent-1',style:{border:INK3,spacing:{padding:{top:SP('40'),bottom:SP('40'),left:SP('40'),right:SP('40')},margin:{top:SP('60')}}}}),
  row([B('core/post-navigation-link',{type:'previous',label:'Older',showTitle:true}),B('core/post-navigation-link',{label:'Newer',showTitle:true})],
    {flex:{justifyContent:'space-between'},style:{spacing:{margin:{top:SP('50'),bottom:SP('80')}}}}),
])]);
tpl('page',[main([
  grp([B('core/post-title',{level:1})],{style:{border:{bottom:{color:C('contrast'),width:'3px',style:'solid'}},spacing:{padding:{top:SP('60'),bottom:SP('40')}}}}),
  B('core/post-content',{layout:{type:'constrained'},style:{spacing:{margin:{top:SP('50'),bottom:SP('80')}}}}),
])]);
tpl('404',[main([
  wide([img('art/spill','',{width:'380px'})],{style:{spacing:{padding:{top:SP('70')}}}}),
  grp([],{align:'full',className:'lb-grain',backgroundColor:'wood',style:{dimensions:{minHeight:'52px'},spacing:{margin:{top:'0'}},border:{top:{color:C('contrast'),width:'3px',style:'solid'}}}}),
  wide([h('This page isn’t here.',1),p('The link may be old, or I may have moved things around. My projects and notes are still where they were.'),
    btns({t:'Go to the homepage',u:'/'},{t:'Read the blog',u:'/blog/',a:{className:'is-style-outline'}})],
    {style:{spacing:{padding:{top:SP('60'),bottom:SP('80')},blockGap:SP('40')}}}),
])]);
console.log(fs.readdirSync(OUT).map(f=>f+' '+fs.statSync(OUT+f).size).join('\n'));
