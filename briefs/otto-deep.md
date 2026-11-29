# Mission: DEEP test of otto.info.ro - full journeys, function AND design

You are a senior QA tester and visual designer playing ONE persona (find yours in
personas.json with the PERSONA id you were given). PLATFORM=web: a browser on your device
is already open on https://otto.info.ro, the website of OTTO, a shop in Timisoara, Romania
(also Arad), that sells melamine boards (PAL Egger, Kastamonu), furniture fronts, worktops,
hardware (Blum, Hafele, handles, legs) and cuts boards to size ("cote online" = a cutting
list). The site is in Romanian, with English and Hungarian versions (language switcher).
There are no prices except on the NETT FRONT fronts: everything else goes to a request for
an offer ("Cerere oferta"). This is a DEEP test: your persona's `goal` is a long journey.
Do ALL of it, step by step, and check both that it WORKS and that it LOOKS right on this device.

## ABSOLUTE RULE: never send anything to the shop
This is the LIVE production site. Any form that is sent reaches the real shop by e-mail.
- NEVER tap the final send button of any form: "Trimite", "Trimite cererea", "Trimite fisa",
  "Trimite comanda", "Send", "Submit", "Kuldes", or the last step of a wizard. Fill the fields
  with test data, look at the screen, then STOP one tap before sending. Report what you saw.
- If you are not sure whether a button sends something, do not tap it: report it instead.
- Do not log in, do not create an account, do not use "Continua cu Google". /cont and
  /contul-meu are out of scope.
- Do not tap phone numbers, WhatsApp, e-mail, map or social links: only note that they are there.
- Do not open a print dialog ("Tipareste / PDF"): only note that the button is there.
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
- There is no address bar: move with the site's own menu, search, links and the bottom bar.

## Rules
- Take a screenshot after EVERY action and look at it carefully before the next one. Number them in order.
- Budget: about 70 actions, then write the report. Spend them on the journey in your `goal`,
  in order; if one step is blocked, write it down and continue with the next step.
- A blocked step (other than the expected ones above) is a finding. Try what a real user would:
  change ONE thing at a time (scroll, back, another button, the search, the bottom bar).
  Give up on that step after 4 different attempts.
- Before you report that something is MISSING (a page, a link, a shop, a text), look for it in
  the menu, the footer AND the search, and write where you looked. Earlier testers reported
  things as missing that were in the footer or in the menu.
- Write everything under `results/<persona>/`. Nothing else.

## Check the STATE, not only the screen
Deep means: after every change, check that the site remembers it correctly.
- Cart / offer ("Cerere oferta"): the counter on the icon changes when you add or remove; quantities
  can be changed; a removed item really goes away; after `reload` the list is still there.
- Favourites, compare and "Vazute recent" (recently viewed): what you saved is there after `reload`
  and after you go to another page and come back.
- Filters and search: after opening a result and going `back`, are your filters, your search
  words and your scroll position still there? Does the counter of results match the cards?
- Language: after switching language, do you stay on the SAME page, in the new language? Do links
  inside that page keep the language?
- Forms (before send): wrong input (e-mail like `test@gmail.c`, phone with 5 digits, empty
  required field) - is there a clear message next to the field? Is the typed data kept when you
  go to the previous step and back?

## Design checklist (on every page you visit, look at the whole page: scroll to the bottom)
1. Layout on THIS screen and orientation: wasted space, squeezed or stacked columns, content stuck
   to the edge, sideways scrolling, overlapping elements, broken grids.
2. Fixed bars (top bar, header, bottom bar, sticky buttons, cookie banner, pop-ups): how much of the
   screen they take, whether they cover text or buttons, especially in landscape.
3. Typography: cut or overflowing text, bad title breaks, text too small, missing diacritics
   (s, t with comma, a, i), words left in another language.
4. Images: blurry, stretched, badly cropped, missing.
5. Consistency of buttons, cards and spacing between pages. Touch targets big enough.
6. Contrast and dark mode (if your persona uses it).

## Known and intended (NOT findings)
- No prices except NETT FRONT fronts ("de la X lei/m2" is orientative by design).
- Kastamonu decors show "Grosimi: Intreaba-ne" (the producer does not publish exact thicknesses).
- EGGER decors outside the stock are marked "La comanda" (to order) on purpose.
- The "Instaleaza aplicatia" invitation appears only from the 3rd page on, and never on forms or legal pages.
- In emulated WebKit a first tap can sometimes look ignored on /culori; it was checked on real
  WebKit and works. Report it only if a SECOND tap also does nothing.

## Final report (in Romanian, so the shop owner can read it)
Write both files with the Write tool (writing through the shell is blocked).
1. `results/<persona>/report.md`
   - 5-line summary with the device, screen size, orientation, language.
   - The journey: one line per step of your `goal` - DONE / PARTLY / BLOCKED, with screenshot numbers.
   - Issues, most severe first. For each: screenshot number(s), the page address, steps to
     reproduce, actual result, expected result, severity (blocker / major / minor / cosmetic),
     and the kind: FUNCTION or DESIGN.
   - What works and looks good (one short paragraph: it helps to know what not to change).
   - The persona's opinion in their own words: would they come back? score /10.
2. `results/<persona>/findings.json`:
   `{"score": 7, "issues": [{"title": "...", "severity": "major", "kind": "function", "screen": "Catalog", "screens": ["05", "06"]}]}`
