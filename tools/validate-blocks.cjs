require('global-jsdom/register');
globalThis.matchMedia ||= ()=>({matches:false,addListener(){},removeListener(){},addEventListener(){},removeEventListener(){}});
globalThis.ResizeObserver ||= class{observe(){}unobserve(){}disconnect(){}};
const fs=require('fs');
const {registerCoreBlocks}=require('@wordpress/block-library');
const {parse}=require('@wordpress/blocks');
registerCoreBlocks();
let bad=0,n=0;
function walk(bs,f){for(const b of bs){n++; if(b.name&&b.isValid===false){bad++;console.log('INVALID',f,b.name,JSON.stringify(b.attributes).slice(0,160));for(const i of b.validationIssues||[])console.log('   ',String(i.args?.slice?.(1).join(' | ')).slice(0,300))} if(!b.name&&b.originalContent?.trim())console.log('FREEFORM',f,b.originalContent.slice(0,80)); walk(b.innerBlocks,f)}}
for(const f of process.argv.slice(2)) walk(parse(fs.readFileSync(f,'utf8')),f);
console.log('blocks',n,'invalid',bad);
