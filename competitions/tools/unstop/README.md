# Unstop automation helpers

Run from a working directory of your choice. The browser profile (`./unstop_profile`) holds the login
cookies. It is deliberately **not** committed.

1. Sign in with an emailed OTP:
   `UEMAIL=<account email> NODE_PATH=$(npm root -g) node login_bg.js &`
   - Read the newest "Unstop Verification Code" email.
   - Write the code to `otp.txt`.
   - Check `login_status.txt` for `DONE`.
2. Start the driver: `NODE_PATH=$(npm root -g) node driver.js &`. It listens on 127.0.0.1:8765.
3. Send commands: `./d.sh '{"cmd":"goto","url":"..."}'`.
   Available commands: goto, click (sel|text), fill, type, press, upload, text, shot, eval, count, wait.

Network: the environment must allow unstop.com, cdn.unstop.com, d8it4huxumps7.cloudfront.net,
www.google.com, www.gstatic.com and www.recaptcha.net.
