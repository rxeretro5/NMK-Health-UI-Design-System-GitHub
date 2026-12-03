const { chromium } = require('playwright');
const assert = require('node:assert/strict');
const fs = require('node:fs/promises');
const path = require('node:path');
const {pathToFileURL} = require('node:url');
const root=path.resolve(__dirname,'..');
const out=path.resolve(process.argv[2]||'qa-output');
const fromRoot=rel=>pathToFileURL(path.join(root,rel)).href;
const sizes=[[1280,720],[1366,768],[1920,1080],[690,490]];
(async()=>{
  const browser=await chromium.launch({channel:process.env.NMK_BROWSER||'chrome',headless:true});
  await fs.mkdir(out,{recursive:true});
  try {
    const errors=[], requests=[];
    const context=await browser.newContext({acceptDownloads:true,deviceScaleFactor:1});
    const page=await context.newPage();
    page.on('pageerror',error=>errors.push(error.message));
    page.on('request',req=>{if(/^https?:/.test(req.url()))requests.push(req.url());});
    page.on('requestfailed',req=>{if(!req.failure()?.errorText.includes('ABORTED'))errors.push(req.url()+' '+req.failure().errorText);});
    async function open(file) {
      await page.goto(fromRoot(file));
      await page.evaluate(()=>document.fonts.ready);
    }
    for(const [width,height] of sizes) {
      await page.setViewportSize({width,height});
      await open('templates/premium_desktop/index.html');
      if(await page.locator('html').getAttribute('data-theme')==='dark')await page.locator('[data-theme-toggle]').click();
      assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'overflow '+width);
      const geometry=await page.locator('.studio-header').locator('h1').boundingBox();
      assert(geometry.width>0 && geometry.y+geometry.height<height);
      await page.screenshot({path:path.join(out,'premium-'+width+'-light.png')});
      await page.locator('[data-theme-toggle]').click();
      assert.equal(await page.locator('html').getAttribute('data-theme'),'dark');
      await page.screenshot({path:path.join(out,'premium-'+width+'-dark.png')});
    }
    await page.setViewportSize({width:1366,height:768});
    const presets=await page.locator('#preset option').evaluateAll(options=>options.map(o=>o.value));
    assert.equal(presets.length,6);
    for(const preset of presets){
      await page.locator('#preset').selectOption(preset);
      for(let i=0;i<2;i++){
        const color=await page.locator('html').evaluate(root=>getComputedStyle(root).getPropertyValue('--primary').trim());
        assert.match(color,/^#[\da-f]{6}$/i);
        await page.locator('[data-theme-toggle]').click();
      }
    }
    await page.locator('#db-clear').click();
    assert.equal(await page.locator('#db-path').inputValue(),'');
    await page.locator('#db-demo').click();
    assert.match(await page.locator('#db-path').inputValue(),/\.duckdb$/);
    const zip={name:'ข้อมูลทดสอบ.zip',mimeType:'application/zip',buffer:Buffer.from('sample')};
    await page.locator('#input-files').setInputFiles([zip,{name:'skip.txt',mimeType:'text/plain',buffer:Buffer.from('ignored')}]);
    await page.evaluate(() => {
      const input=document.querySelector('#input-files');
      const data=new DataTransfer();
      const file=new File(['fixture'],'fixed.csv',{lastModified:12345});
      data.items.add(file);data.items.add(file);
      input.files=data.files;input.dispatchEvent(new Event('change',{bubbles:true}));
    });
    assert.equal(await page.locator('tbody tr').count(),2);
    await page.locator('#run').click();
    await page.waitForFunction(()=>document.querySelector('#progress').value===100);
    assert.match(await page.locator('tbody').textContent(),/เสร็จ/);
    for(const box of await page.locator('tbody input').all())await box.check();
    await page.locator('#remove').click();
    assert.equal(await page.locator('tbody tr').count(),0);
    const high=await browser.newContext({viewport:{width:1366,height:768},deviceScaleFactor:2});
    const highPage=await high.newPage();
    await highPage.goto(fromRoot('templates/premium_desktop/index.html'));
    assert.equal(await highPage.evaluate(()=>devicePixelRatio),2);
    await highPage.screenshot({path:path.join(out,'premium-dpr2.png')});
    await high.close();
    await open('index.html');
    assert.equal(await page.locator('#premium-components article').count(),10);
    await page.locator('#component-search').fill('LogConsole');
    assert.equal(await page.locator('#premium-components article').count(),1);
    await page.locator('#premium-components article a').click();
    assert.match(await page.locator('#component-code').textContent(),/LogConsole/);
    await page.locator('#copy-python').click();
    await page.waitForFunction(()=>!document.querySelector('#toast').hidden||!!document.querySelector('dialog[open]'));
    await open('showcase/tools/token-editor.html');
    const tokens=JSON.parse(await fs.readFile(path.join(root,'design_tokens/design_tokens.json'),'utf8'));
    assert.equal(await page.locator('#dimensions input[type=text]').inputValue(),tokens.font.ui[0]);
    const [defaults]=await Promise.all([page.waitForEvent('download'),page.locator('#save-json').click()]);
    const defaultTokens=JSON.parse(await fs.readFile(await defaults.path(),'utf8'));
    assert.deepEqual(defaultTokens.font.ui,tokens.font.ui);
    assert.deepEqual(defaultTokens.radius,tokens.radius);
    await page.locator('#preset').selectOption('ocean-blue');
    await page.locator('#mode').selectOption('dark');
    await page.locator('#dimensions input[type=text]').fill('Tahoma');
    await page.locator('#dimensions input[type=number]').first().fill('19');
    await page.locator('#colors label').filter({hasText:/^primary$/}).locator('input').fill('#abcdef');
    assert.equal(await page.locator('#preview').evaluate(node=>getComputedStyle(node).fontSize),'19px');
    assert.equal(await page.locator('#preview').evaluate(node=>getComputedStyle(node).getPropertyValue('--primary').trim()),'#abcdef');
    for(const [id, filename, pattern] of [['save-json','nmk-design-tokens.json',/#abcdef/],['save-css','nmk-variables.css',/--primary: #abcdef/],['save-qss','nmk-dark.qss',/background: #abcdef/]]) {
      const [file]=await Promise.all([page.waitForEvent('download'),page.locator('#'+id).click()]);
      assert.equal(file.suggestedFilename(),filename);
      const content=await fs.readFile(await file.path(),'utf8');
      assert.match(content,pattern);
      if(id==='save-json')assert.equal(JSON.parse(content).font.roles.body[0],19);
    }
    await open('showcase/tools/asset-exporter.html');
    for(const [kind,term] of [['logo','symbol'],['icon','database-check'],['background','healthcare'],['theme','ocean'],['component','premium desktop demo']]){
      await page.locator('#kind').selectOption(kind);
      await page.locator('#filter').fill(term);
      assert((await page.locator('#asset-list input').count())>0);
      await page.locator('#select-visible').click();
    }
    const [file]=await Promise.all([page.waitForEvent('download'),page.locator('#export').click()]);
    assert.equal(file.suggestedFilename(),'NMK_Asset_Pack_V1.1.zip');
    await file.saveAs(path.join(out,'asset-pack.zip'));
    assert.deepEqual(errors,[]);
    assert.deepEqual(requests,[]);
    console.log('V1.1 Chromium smoke passed: 4 sizes × 2 themes, DPR 2, 6 presets, queue and progress, component search and copy, token preview and 3 downloads, selective ZIP with 5 categories, offline.');
  } finally {await browser.close();}
})().catch(error=>{console.error(error);process.exitCode=1;});

