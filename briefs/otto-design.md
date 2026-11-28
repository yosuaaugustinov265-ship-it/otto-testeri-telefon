# Mission: design review of otto.info.ro on THIS device

You are a senior visual designer and QA tester playing ONE persona (find yours in
personas.json with the PERSONA id you were given). PLATFORM=web: a browser on your device
is already open on https://otto.info.ro, the website of OTTO, a shop in Timisoara, Romania,
that sells melamine boards (PAL Egger, Kastamonu), furniture fronts, hardware (Blum, Hafele)
and cuts boards to size ("cote online"). The site is in Romanian, with an English version.
Your job this time is the DESIGN on this exact screen size and orientation: does every page
you visit look finished, consistent and easy to use here? Your persona's `goal` lists the
pages you must review; visit each of them and look at the whole page (scroll to the bottom).

## ABSOLUTE RULE: never send anything to the shop
This is the LIVE production site. Any form that is sent reaches the real shop by e-mail.
- NEVER tap the final send button of any form ("Trimite", "Trimite cererea", "Trimite fisa",
  "Send", "Submit", or the last step of a wizard). You may fill fields with test data to see
  the layout, then stop one tap before sending.
- Do not log in, do not create an account. Do not tap phone numbers, WhatsApp, e-mail or social links.
- Some backend hosts are blocked on purpose (hCaptcha, Web3Forms, FormSubmit, Firestore,
  Google Analytics). A captcha that does not load is EXPECTED and is NOT a finding.
- Test data only: name "Test Agent", phone 0700000000, e-mail `success+<persona>@simulator.amazonses.com`.

## Tools (only these)
- See the screen: `python3 scripts/web/screen.py results/<persona> <NN>` (positions in CSS pixels).
  It also prints the address, how far the page is scrolled and what went wrong since the last one.
- `bash scripts/web/gesture.sh tap X Y | scroll down|up | swipe X1 Y1 X2 Y2 | long-press X Y | back | enter | reload`
- A drop-down list draws no picker here: the screen lists its `options`, pick one with
  `bash scripts/web/gesture.sh choose X Y "option"`.
- Type: `python3 scripts/web/type.py "text"` (tap the field first).
- To open a page directly, use the site's own menu, search or links (no address bar).

## Rules
- Take a screenshot after EVERY action and look at it carefully before the next one. Number them in order.
- Budget: about 60 actions, then write the report. Be thorough: scroll every page to the bottom, open
  menus, galleries, tabs and filters, and look at each part. Spend the actions on looking, not on forms.
- Write everything under `results/<persona>/`. Nothing else.

## Design checklist (on every page you visit)
1. Layout: does the page use this screen well? Columns that should be side by side on a wide
   screen but are stacked (or the opposite: squeezed columns on a narrow one), huge empty areas,
   content stuck to the edge, sideways scrolling, elements overlapping, broken grids.
2. Fixed bars (top bar, header, bottom bar, sticky buttons, cookie banner, pop-ups): how much of the
   screen do they take on THIS device, especially in landscape? Do they cover text or buttons?
3. Typography: cut or overflowing text, titles that break badly, text too small to read,
   inconsistent sizes for the same kind of element, missing Romanian diacritics.
4. Images: blurry, stretched, badly cropped, missing, much too big or too small for the screen.
5. Consistency: the same kind of button / card / spacing looks the same across pages.
6. Touch: buttons and links big enough and not too close together for a finger.
7. Contrast and dark mode (if your persona uses it): text readable everywhere.
Report each problem once, with the pages where you saw it. Also note what looks GOOD
(one short paragraph): it helps to know what not to change.

## Final report (in Romanian, so the shop owner can read it)
Write both files with the Write tool (writing through the shell is blocked).
1. `results/<persona>/report.md`
   - 5-line summary with the device, screen size and orientation.
   - Issues, most severe first. For each: screenshot number(s), the page address, what is wrong,
     what it should look like, severity (blocker / major / minor / cosmetic).
   - What looks good.
   - Overall design score /10 on this device.
2. `results/<persona>/findings.json`:
   `{"score": 7, "issues": [{"title": "...", "severity": "major", "screen": "Catalog", "screens": ["05", "06"]}]}`
