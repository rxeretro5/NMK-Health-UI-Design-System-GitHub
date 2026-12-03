const {chromium}=require('playwright');
const {pathToFileURL}=require('node:url');
const path=require('node:path');
const fs=require('node:fs/promises');
const assert=require('node:assert/strict');
const root=path.resolve(__dirname,'..');
const out=path.resolve(process.argv[2] || 'qa-output');
const uri=relative=>pathToFileURL(path.join(root,relative)).href;
(async()=>{
 const browser=await chromium.launch({channel:process.env.NMK_BROWSER || 'chrome',headless:true,args:['--no-sandbox','--disable-gpu','--disable-background-networking']});
 await fs.mkdir(out,{recursive:true});
 try {
  const page=await browser.newPage({acceptDownloads:true});
  const errors=[],outside=[],failed=[];
  const icons=JSON.parse(await fs.readFile(path.join(root,'assets/icons/manifest.json'),'utf8'));
  const tokens=JSON.parse(await fs.readFile(path.join(root,'design_tokens/design_tokens.json'),'utf8'));
  page.on('pageerror',e=>errors.push(e.message));
  page.on('request',r=>{if(/^https?:/.test(r.url()))outside.push(r.url());});
  page.on('requestfailed',r=>{if(!r.failure()?.errorText.includes('ABORTED'))failed.push(r.url()+' '+r.failure()?.errorText);});
  page.on('dialog',dialog=>dialog.accept());
  const go=async relative=>{await page.goto(uri(relative),{waitUntil:'load'});await page.evaluate(()=>document.fonts.ready);};
  for(const [width,height] of [[1280,720],[1920,1080],[390,844]]){
    await page.setViewportSize({width,height});
    await go('index.html');
    assert.equal(await page.locator('.icon-card').count(),icons.length);
    assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'horizontal overflow '+width);
    await page.screenshot({path:path.join(out,'showcase-'+width+'-light.png')});
    await page.locator('[data-theme-toggle]').click();
    assert.equal(await page.locator('html').getAttribute('data-theme'),'dark');
    assert.equal(await page.evaluate(()=>getComputedStyle(document.body).backgroundColor),'rgb(10, 29, 36)');
    await page.screenshot({path:path.join(out,'showcase-'+width+'-dark.png')});
    await page.locator('[data-theme-toggle]').click();
  }
  await page.setViewportSize({width:1280,height:720});
  await go('index.html');
  await page.locator('#icon-search').fill('database');
  assert((await page.locator('.icon-card').count())>=7);
  await page.locator('#icon-category').selectOption('files');
  assert.equal(await page.locator('.icon-card').count(),0);
  await page.locator('#icon-search').fill('csv');
  assert.equal(await page.locator('.icon-card').count(),1);
  await page.getByRole('button',{name:'คัดลอก SVG csv'}).click();
  await page.waitForFunction(()=>!document.querySelector('#toast').hidden||!!document.querySelector('dialog[open]'));
  if(await page.locator('dialog[open]').count()) await page.locator('dialog[open] button').click();
  await page.locator('#next').click();
  assert.equal(await page.locator('#page-number').textContent(),'2 / 3');
  await page.locator('#confirm-demo').click();
  assert(await page.locator('#confirm').evaluate(e=>e.open));
  await page.locator('#confirm button[value=confirm]').click();
  await page.locator('#tab-general').focus();
  await page.keyboard.press('ArrowRight');
  assert.equal(await page.locator('#tab-alert').getAttribute('aria-selected'),'true');
  await page.locator('#run-demo').click();
  await page.waitForFunction(()=>document.querySelector('#demo-progress').value===100);
  await page.locator('#icon-grid').scrollIntoViewIfNeeded();
  await page.screenshot({path:path.join(out,'icons.png')});
  const urls=await page.locator('#template-grid a.btn').evaluateAll(links=>links.map(link=>link.getAttribute('href')));
  assert.equal(urls.length,10);
  for(const relative of urls){
    await go(relative);
    const id=await page.locator('body').getAttribute('data-template');
    assert.equal(await page.locator('.stat').count(),3,id);
    assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),id);
    assert.equal((await page.locator('tbody tr').count())>0,id!=='data_import',id);
    if(id==='data_import'){
      await page.locator('input[type=file]').setInputFiles([{name:'test.csv',mimeType:'text/csv',buffer:Buffer.from('file,row')},{name:'test.txt',mimeType:'text/plain',buffer:Buffer.from('skip')}]);
      await page.locator('#app-controls .primary').click();
      assert.equal(await page.locator('tbody tr').count(),1);
      assert.match(await page.locator('tbody').textContent(),/สำเร็จ/);
      await page.screenshot({path:path.join(out,'template-import.png')});
    }
    if(id==='data_export'){
      await page.locator('#app-controls select').selectOption('JSON');
      const [download]=await Promise.all([page.waitForEvent('download'),page.locator('#app-controls .primary').click()]);
      assert.equal(download.suggestedFilename(),'nmk-sample.json');
      const data=JSON.parse(await fs.readFile(await download.path(),'utf8'));
      assert.equal(data.rows.length,3);
    }
    if(id==='search'){
      await page.locator('input[type=search]').fill('DEMO-02');
      assert.equal(await page.locator('tbody tr').count(),1);
    }
    if(id==='database_manager'){
      await page.locator('#app-controls input').fill('QA demo');
      await page.locator('#app-controls .primary').click();
      assert.equal(await page.locator('tbody tr').count(),4);
      await page.locator('#app-controls select').selectOption('QA demo');
      await page.locator('#app-controls .danger').click();
      assert.equal(await page.locator('tbody tr').count(),3);
    }
    if(id==='reports'){await page.locator('#app-controls .primary').click();assert.match(await page.locator('#app-log').textContent(),/สรุปการนำเข้า/);}
    if(id==='maps'){await page.locator('.map button').first().click();assert.match(await page.locator('#app-log').textContent(),/โซนเหนือ/);}
    if(id==='settings'){await page.locator('#app-controls .primary').click();assert.match(await page.locator('tbody').textContent(),/บันทึกในตัวอย่าง/);}
  }
  await go('design_tokens/color_palette.html');
  assert.equal(await page.locator('#semantic button').count(),Object.keys(tokens.modes.light).length);
  await go('documentation/guide-th.html');
  assert.equal(await page.locator('article').count(),20);
  await page.pdf({path:path.join(out,'guide-th.pdf'),preferCSSPageSize:true,printBackground:true,tagged:true});
  assert.deepEqual(errors,[]);
  assert.deepEqual(outside,[]);
  assert.deepEqual(failed,[]);
  console.log('Playwright Chrome '+browser.version()+' passed file:// checks: Showcase at 1280×720, 1920×1080, and 390×844; light/dark; gallery filter/copy; dialog/tab/progress/page; all 10 templates; import, JSON download, search, database add/delete, reports, map/settings. A4 PDF rendered.');
 } finally {await browser.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});

