import { createRequire } from 'node:module';
import { resolve } from 'node:path';
import fs from 'node:fs';
import { createServer } from 'node:http';
const require = createRequire(resolve(process.argv[2], 'package.json'));
const { chromium, firefox, webkit } = require('@playwright/test');
const { AxeBuilder } = require('@axe-core/playwright');
const out = process.argv[3];
fs.mkdirSync(out, { recursive: true });
const results = {};
const installed = new Set(fs.readFileSync(process.argv[4], 'utf8').split('\n').filter(line=>/^(chromium|firefox|webkit)\tPASS$/.test(line)).map(line=>line.split('\t')[0]));
let serverFailure = null;
const classifyLaunch = error => {
  const message = String(error?.message ?? '');
  if (/apparmor/i.test(message)) return 'chromium_apparmor';
  if (/no usable sandbox|sandbox.*(?:failed|denied)|namespace.*(?:failed|denied|not permitted)/i.test(message)) return 'chromium_sandbox_restriction';
  if (/permission denied|operation not permitted/i.test(message)) return 'chromium_permission_denied';
  if (/executable.*(?:missing|exist)|ENOENT/i.test(message)) return 'chromium_executable_missing';
  if (/shared librar|error while loading/i.test(message)) return 'chromium_library_missing';
  if (/timeout|timed\s*out/i.test(message)) return 'chromium_launch_timeout';
  return 'chromium_launch_unknown';
};
const runnerRestrictions = () => {
  const readFlag = path => {
    try { const v=fs.readFileSync(path,'utf8').trim(); return v==='0'?'disabled':v==='1'?'enabled':'unknown'; }
    catch { return 'unknown'; }
  };
  return {
    userns:readFlag('/proc/sys/kernel/unprivileged_userns_clone'),
    apparmorUserns:readFlag('/proc/sys/kernel/apparmor_restrict_unprivileged_userns')
  };
};
const html = '<!doctype html><html lang="en"><head><title>Synthetic</title></head><body><main><h1>Test</h1><button type="button" style="width:80px;height:32px"></button></main></body></html>';
const server = createServer((req,res)=>{
  res.writeHead(req.url==='/'?200:404,{'Content-Type':'text/html; charset=utf-8','Cache-Control':'no-store'});
  res.end(req.url==='/'?html:'Not found');
});
try {
await new Promise((ok,fail)=>{server.once('error',fail);server.listen(4322,'127.0.0.1',ok);});
for (const [name, engine] of Object.entries({ chromium, firefox, webkit })) {
  const result = results[name] = { launch:'BLOCKED', sandbox:name==='chromium'?'BLOCKED':'NOT_APPLICABLE', dom:'BLOCKED', capture:'BLOCKED', axe:'BLOCKED', close:'BLOCKED', version:null, reason:null, stageReasons:{} };
  if(!installed.has(name)) { result.reason='installation_unconfirmed'; result.stageReasons.launch=result.reason; continue; }
  if(name==='chromium' && process.env.TGCV_APPARMOR_PREPARE!=='success') { result.reason='chromium_apparmor'; result.stageReasons.launch=result.reason; continue; }
  let browser;
  try {
    browser = await engine.launch({ headless:true, ...(name==='chromium'?{chromiumSandbox:true,channel:'chromium'}:{}) });
    result.launch = 'PASS';
    result.version = browser.version();
    if (name==='chromium') {
      try {
        const session = await browser.newBrowserCDPSession();
        const {arguments:args} = await session.send('Browser.getBrowserCommandLine');
        if (args.some(a=>/^--(?:no-sandbox|disable-setuid-sandbox|disable-seccomp-filter-sandbox|disable-namespace-sandbox)(?:=|$)/.test(a))) {
          result.sandbox='FAIL';
        } else {
          const diagnostic = await browser.newPage();
          try {
            await diagnostic.goto('chrome://sandbox', {waitUntil:'domcontentloaded'});
            const status = await diagnostic.locator('body').innerText();
            const positive = label => new RegExp(label+'\\s+Yes','i').test(status);
            result.sandbox = positive('Seccomp-BPF sandbox') &&
              (positive('PID namespaces') || positive('SUID sandbox')) &&
              /adequately sandboxed/i.test(status) &&
              !/not adequately sandboxed/i.test(status) ? 'PASS' : 'BLOCKED';
          } finally { await diagnostic.close(); }
        }
        await session.detach();
      } catch { result.sandbox='BLOCKED'; }
      if(result.sandbox!=='PASS') { result.stageReasons.sandbox=result.sandbox==='FAIL'?'sandbox_disabled':'sandbox_unconfirmed'; continue; }
    }
    const page = await browser.newPage({viewport:{width:1440,height:900}});
    try {
      const response=await page.goto('http://127.0.0.1:4322/',{waitUntil:'domcontentloaded'});
      if(response?.status()!==200 || page.url()!=='http://127.0.0.1:4322/') throw Error('HTTP navigation');
      if(await page.locator('h1').textContent()!=='Test' || await page.evaluate(()=>2+2)!==4) throw Error('DOM/JS');
      result.dom='PASS';
    } catch { result.dom='FAIL'; result.stageReasons.dom='dom_failed'; }
    if(result.dom==='PASS') {
      try {
        await page.screenshot({path:resolve(out,name+'.png')});
        result.capture='PASS';
      } catch { result.capture='FAIL'; result.stageReasons.capture='capture_failed'; }
      try {
        const button=page.locator('button');
        if(await button.count()!==1 || !await button.isVisible() ||
          !await button.evaluate(el=>el.tagName==='BUTTON' && !el.textContent.trim() && !el.hasAttribute('aria-label') && !el.hasAttribute('aria-labelledby') && !el.hasAttribute('title'))) {
          result.axe='FAIL'; result.reason='axe_fixture_invalid';
        } else {
          const audit=await new AxeBuilder({page}).analyze();
          const targets=audit.violations.filter(v=>v.id==='button-name').flatMap(v=>v.nodes.map(n=>n.target));
          const matched=await button.evaluate((element, groups)=>groups.some(group=>{
            // A plain, single CSS selector is the only supported target form for this fixture.
            // Multi-segment paths may refer to other frames/shadow roots and are not equivalent.
            if(!Array.isArray(group)||group.length!==1||typeof group[0]!=='string') return false;
            const selector=group[0].trim();
            if(!selector) return false;
            try {
              const matches=element.ownerDocument.querySelectorAll(selector);
              return matches.length===1 && matches[0]===element;
            } catch { return false; }
          }),targets);
          if (!matched) {
            result.axe='FAIL'; result.reason='axe_violation_missing';
          } else {
            // Positive control: repair only the deliberate missing accessible name.
            await button.evaluate(el=>el.setAttribute('aria-label','Synthetic control'));
            if (await button.getAttribute('aria-label')!=='Synthetic control' || !await button.isVisible()) {
              result.axe='FAIL'; result.reason='axe_fixture_invalid';
            } else {
              const control=await new AxeBuilder({page}).analyze();
              result.axe=control.violations.some(v=>v.id==='button-name')?'FAIL':'PASS';
              if(result.axe==='FAIL') result.reason='axe_control_false_positive';
            }
          }
        }
      } catch { result.axe='FAIL'; result.reason='axe_execution_failed'; }
    }
  } catch (error) { if(result.launch==='BLOCKED') {result.launch='FAIL';result.reason=name==='chromium'?classifyLaunch(error):'launch_failed'; result.stageReasons.launch=result.reason; if(name==='chromium') results._runnerRestrictions=runnerRestrictions();} else {result.reason='session_failed';if(result.dom==='BLOCKED'){result.dom='FAIL';result.stageReasons.dom='session_failed';}} }
  finally {
    if(browser) {
      try { await browser.close(); result.close='PASS'; }
      catch { result.close='FAIL'; result.stageReasons.close='close_failed'; }
    }
    if(result.axe==='FAIL') result.stageReasons.axe=result.reason;
    fs.writeFileSync(resolve(out,'browser.json'),JSON.stringify(results,null,2));
  }
}
 } catch { serverFailure='server_start_or_runtime_failed'; process.exitCode=1; }
finally {
  if(server.listening) {
    try { server.closeAllConnections(); await new Promise((ok,fail)=>server.close(err=>err?fail(err):ok())); }
    catch { serverFailure='server_cleanup_failed'; process.exitCode=1; }
  }
  results._server=serverFailure?{status:'FAIL',reason:serverFailure}:{status:'PASS',reason:null};
  fs.writeFileSync(resolve(out,'browser.json'),JSON.stringify(results,null,2));
}
if(serverFailure || Object.entries(results).filter(([name])=>!name.startsWith('_')).length!==3 || Object.entries(results).filter(([name])=>!name.startsWith('_')).some(([,r])=>Object.entries(r).some(([k,v])=>!['version','reason','stageReasons'].includes(k) && !['PASS','NOT_APPLICABLE'].includes(v)))) process.exitCode=1;
