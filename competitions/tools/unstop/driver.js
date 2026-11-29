// Tiny local HTTP driver around one persistent Playwright page. POST JSON {cmd,...}
const { chromium } = require('playwright'); const http = require('http');
(async () => {
  const ctx = await chromium.launchPersistentContext('./unstop_profile', { viewport: { width: 1280, height: 1000 }, acceptDownloads: true });
  let p = ctx.pages()[0] || await ctx.newPage();
  const text = async (sel) => (await p.locator(sel || 'body').first().innerText()).replace(/\s+/g, ' ');
  const act = {
    goto: async a => { await p.goto(a.url, { waitUntil: 'domcontentloaded', timeout: 60000 }); await p.waitForTimeout(a.wait || 6000); return p.url(); },
    click: async a => { const l = a.sel ? p.locator(a.sel) : p.getByText(a.text, { exact: !!a.exact }); await l.nth(a.nth || 0).click({ timeout: 15000, force: !!a.force }); await p.waitForTimeout(a.wait || 3000); return 'ok ' + p.url(); },
    fill: async a => { await p.locator(a.sel).nth(a.nth || 0).fill(a.value); return 'ok'; },
    type: async a => { await p.locator(a.sel).nth(a.nth || 0).pressSequentially(a.value, { delay: 30 }); return 'ok'; },
    press: async a => { await p.keyboard.press(a.key); return 'ok'; },
    upload: async a => { await p.locator(a.sel || 'input[type=file]').nth(a.nth || 0).setInputFiles(a.files); await p.waitForTimeout(a.wait || 5000); return 'ok'; },
    text: async a => (await text(a.sel)).slice(a.from || 0, (a.from || 0) + (a.len || 3000)),
    shot: async a => { await p.screenshot({ path: a.path, fullPage: !!a.full }); return a.path; },
    eval: async a => JSON.stringify(await p.evaluate(a.js)).slice(0, a.len || 4000),
    count: async a => String(await p.locator(a.sel).count()),
    wait: async a => { await p.waitForTimeout(a.ms); return 'ok'; },
  };
  http.createServer((req, res) => { let b = ''; req.on('data', d => b += d); req.on('end', async () => {
    try { const a = JSON.parse(b); res.end(String(await act[a.cmd](a))); } catch (e) { res.end('ERR ' + e.message.split('\n').slice(0, 3).join(' | ')); } }); })
    .listen(8765, '127.0.0.1', () => console.log('driver ready'));
})();
