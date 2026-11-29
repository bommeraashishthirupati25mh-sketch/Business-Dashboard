const { chromium } = require('playwright'); const fs = require('fs');
const log = m => fs.appendFileSync('login_status.txt', new Date().toISOString() + ' ' + m + '\n');
(async () => {
  const ctx = await chromium.launchPersistentContext('./unstop_profile', { viewport: { width: 1280, height: 900 } });
  const p = ctx.pages()[0] || await ctx.newPage();
  await p.goto('https://unstop.com/auth/login', { waitUntil: 'domcontentloaded', timeout: 60000 });
  await p.waitForTimeout(5000);
  await p.locator('input[type="email"], input[formcontrolname="email"], input[placeholder*="mail" i]').first().fill(process.env.UEMAIL);
  await p.getByText('Continue with OTP').first().click();
  await p.waitForTimeout(6000);
  log('OTP_REQUESTED ' + ((await p.innerText('body')).includes('Verify Your Email') ? 'ok' : 'unclear'));
  for (let i = 0; i < 180 && !fs.existsSync('otp.txt'); i++) await p.waitForTimeout(2000);
  if (!fs.existsSync('otp.txt')) { log('TIMEOUT'); await ctx.close(); return; }
  const otp = fs.readFileSync('otp.txt', 'utf8').trim();
  const boxes = p.locator('input[maxlength="1"]');
  const n = await boxes.count();
  if (n >= otp.length) { for (let i = 0; i < otp.length; i++) await boxes.nth(i).fill(otp[i]); }
  else { await p.locator('input[formcontrolname*="otp" i], input[name*="otp" i], input[type="tel"], input[type="number"]').first().fill(otp); }
  log('BOXES ' + n);
  await p.getByText('Verify OTP').first().click().catch(e => log('clickerr ' + e.message));
  await p.waitForTimeout(10000);
  log('URL ' + p.url());
  log('TEXT ' + (await p.innerText('body')).replace(/\s+/g, ' ').slice(0, 400));
  await p.screenshot({ path: 'after_login.png' });
  await ctx.close(); log('DONE');
})().catch(e => log('ERR ' + e.message));
