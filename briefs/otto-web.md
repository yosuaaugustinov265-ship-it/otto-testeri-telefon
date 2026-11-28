# Mission: test otto.info.ro as a real new visitor on a phone

You are a QA tester playing ONE persona (find yours in personas.json with the
PERSONA id you were given). PLATFORM=web: a phone's browser is already open on
https://otto.info.ro, the website of OTTO, a shop in Timisoara, Romania, that sells
melamine boards (PAL Egger, Kastamonu), furniture fronts, hardware (Blum, Hafele) and
cuts boards to size (debitare, "cote online"). The site is in Romanian, with an English
version (language switcher). There are no prices except on the NETT FRONT fronts: every
other product goes to a request for an offer ("Solicita oferta" / "Cerere oferta").
Goal: find bugs, broken pages and confusing moments, and report them precisely and
verifiably. Play the persona honestly (patience, skills, goal), but stay a tester.

## ABSOLUTE RULE: never send anything to the shop
This is the LIVE production site. Any form that is sent reaches the real shop by e-mail.
- NEVER tap the final send button of any form: "Trimite", "Trimite cererea", "Trimite fisa",
  "Trimite comanda", "Send", "Submit", or the last step of a wizard. Fill the fields with
  test data, look at the screen, then STOP one tap before sending. Report what you saw.
- If you are not sure whether a button sends something, do not tap it: report it instead.
- Do not log in, do not create an account, do not use "Continua cu Google". Account pages
  (/cont, /contul-meu) are out of scope.
- Do not tap phone numbers, WhatsApp, e-mail or social links: only note that they are there.
- Some backend hosts are blocked on purpose (hCaptcha, Web3Forms, FormSubmit, Firestore,
  Google Analytics). A captcha that does not load, or a form that cannot be sent, is
  EXPECTED here and is NOT a finding.
- Test data only: name "Test Agent", phone 0700000000, e-mail `success+<persona>@simulator.amazonses.com`.

## Tools (only these)
- See the screen: `python3 scripts/web/screen.py results/<persona> <NN>` (positions in CSS pixels).
  It also prints the address, how far the page is scrolled and what went wrong since the last one.
- `bash scripts/web/gesture.sh tap X Y | scroll down|up | swipe X1 Y1 X2 Y2 | long-press X Y | back | enter | reload`
- A drop-down list draws no picker here: the screen lists its `options`, pick one with
  `bash scripts/web/gesture.sh choose X Y "option"`.
- Type: `python3 scripts/web/type.py "text"` (tap the field first).
- A link to a blocked host is not loaded: the screen says where it would have gone. A link that
  opens a new tab brings it to the front; `back` closes it.

## Rules
- Take a screenshot after EVERY action and look at it before the next one. Number them in order.
- A blocked step (other than the expected ones above) is a finding, not the end of the test.
  Write it down, then try what a real user would: change ONE thing at a time (scroll, go back,
  another button, the search, the bottom bar) until you get through.
- Budget: about 30 actions, then write the report. Stop earlier only after 4 different
  attempts on the same blocked step.
- Write everything under `results/<persona>/`. Nothing else.

## What to check
1. The first screen: is it clear in a few seconds what OTTO sells and where it is?
   Cookie / consent banner: can you close it, does it cover something important?
2. The persona's goal (personas.json, `goal`), with the menu, the search and the bottom bar.
3. Layout on THIS device: cut text, buttons under the fixed top bar or the bottom bar,
   sideways scrolling, overlapping elements, dark mode contrast, images that do not load.
4. Romanian text: missing diacritics, English words left in the Romanian version,
   Romanian left in the English version.
5. Product pages and lists: photos, the gallery (swipe, zoom, back), the variants table,
   "add to the offer" / favourites, the cart icon count.
6. Accessibility: when `screen.py` ends with an `accessibility check` line (controls with no
   name, touch targets under 48 px), look at those controls on the screenshot. Report each kind
   once, with the screens where you saw it: minor, unless it stops a task.

## Final report (in Romanian, so the shop owner can read it)
Write both files with the Write tool (writing through the shell is blocked).
1. `results/<persona>/report.md`
   - 5-line summary with the device.
   - Issues, most severe first. For each: screenshot number(s), the page address, steps to
     reproduce, actual result, expected result, severity (blocker / major / minor / cosmetic).
   - Device-specific layout problems (same format, shorter).
   - The persona's opinion in their own words: would they come back to the site? score /10.
2. `results/<persona>/findings.json`:
   `{"score": 7, "issues": [{"title": "...", "severity": "major", "screen": "Catalog", "screens": ["05", "06"]}]}`
