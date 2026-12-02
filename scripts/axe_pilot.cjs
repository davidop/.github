// Isolated, read-only browser scan of two pinned public dashboard revisions.
const fs = require('node:fs');
const http = require('node:http');
const path = require('node:path');
const { chromium } = require('playwright');
const { AxeBuilder } = require('@axe-core/playwright');
const tags = ['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa'];
const before = '83aac8783ab3733d422b097dc908f2d731f9ae8f';
const after = '0838d25c559691943e8a0da7583976432d1fe994';
async function scan(browser, root, commit) {
  const served = {
    '/dashboard/index.html': [fs.readFileSync(path.join(root,'dashboard/index.html')), 'text/html; charset=utf-8'],
    '/docs/assets/architecture.svg': [fs.readFileSync(path.join(root,'docs/assets/architecture.svg')), 'image/svg+xml']
  };
  const server = http.createServer((req,res)=>{
    const value = served[req.url];
    if (req.method !== 'GET' || !Object.hasOwn(served,req.url)) { res.writeHead(404); res.end(); return; }
    res.writeHead(200,{'Content-Type':value[1],'Cache-Control':'no-store'}); res.end(value[0]);
  });
  await new Promise((resolve,reject)=>{server.once('error',reject);server.listen(0,'127.0.0.1',resolve);});
  let context;
  try {
    const origin = 'http://127.0.0.1:'+server.address().port;
    context = await browser.newContext({reducedMotion:'reduce',serviceWorkers:'block',viewport:{width:1280,height:800}});
    let blocked=0;
    await context.route('**/*', route=>{
      const url = new URL(route.request().url());
      if (url.origin === origin && ['/dashboard/index.html','/docs/assets/architecture.svg','/dashboard/evidence/summary.json'].includes(url.pathname)) return route.continue();
      blocked++; return route.abort();
    });
    const page=await context.newPage();
    let errors=0;
    page.on('pageerror',()=>errors++);
    const response=await page.goto(origin+'/dashboard/index.html',{waitUntil:'domcontentloaded',timeout:30000});
    if(!response?.ok()) throw Error('dashboard unavailable');
    await page.waitForFunction(()=>document.getElementById('status')?.textContent==='Published evidence unavailable', {timeout:10000});
    const result=await new AxeBuilder({page}).withTags(tags).analyze();
    if(errors) throw Error('page script errors');
    const summarize=rules=>rules.map(rule=>({id:rule.id,impact:rule.impact,nodes:rule.nodes.map(node=>({target:node.target,impact:node.impact}))}));
    return {commit,scope:'public MCP vs UTCP dashboard initial state; 1280x800; reduced motion; evidence deliberately unavailable; network blocked; Chromium '+browser.version()+'; '+tags.join(','),
      completed:true,blockedExternalRequests:blocked,testEngine:result.testEngine,violations:summarize(result.violations),incomplete:summarize(result.incomplete)};
  } finally { if(context) await context.close(); await new Promise(resolve=>server.close(resolve)); }
}
(async()=>{
  const [oldRoot,newRoot,output]=process.argv.slice(2);
  if(!oldRoot||!newRoot||!output) throw Error('expected roots and output');
  const browser=await chromium.launch();
  try {
    const old=await scan(browser,oldRoot,before);
    const current=await scan(browser,newRoot,after);
    fs.writeFileSync(output,JSON.stringify({old,current},null,2));
  } finally { await browser.close(); }
})().catch(error=>{console.error(error.message);process.exitCode=1;});
