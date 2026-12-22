---
name: archive-portals
description: "Rules for archive websites and online family trees in the browser (FamilySearch, Matricula, Ancestry, national digital archives with bot protection): curl first, browser second, load slowly, one session per portal, save image paths, reset the download folder, React forms on Ancestry. Triggers: open an archive portal, browse a parish register online, save whole books, 'blocked', 'captcha', 'Radware', enter people on Ancestry."
---

# Archive portals: archive websites and online trees

Fixed rules here: never bypass a bot check, never send or buy anything without a yes. Portal tips for Poland and Czechia: `regions/poland-czechia.md` in the kit.

Works together with a browser control tool, ideally [browser-harness](https://github.com/browser-use/browser-harness)
(controls the user's own Chrome over CDP, so logged-in sites like Ancestry work). Every rule here was written after a mistake.

## 1. Without a browser first
- Many portals only protect the search page. The images often sit on a separate, open server (tiles, IIIF,
  direct download links). Look up the image URL of one page in the browser once, then load with `curl` and a `Referer`.
- Read public pages and APIs with `curl`. Use the browser only for login, clicks or bot protection.

### Cookies instead of a browser
For sites with a login (e.g. FamilySearch): fetch the login cookie ONCE from your running browser connection
(`Storage.getCookies` over CDP, only that site's domain, no tab needed) and store it in `sources/private/<site>_cookies.json`
(never in git). After that every session uses plain `curl` with that file, in parallel and without any browser prompt.
On a 401 fetch the cookies again. Parallel reading sessions get no browser tool at all.

How it goes:
1. The user logs in to the site in their own Chrome (Claude never types passwords).
2. Check with `ps aux | grep browser_harness.daemon` whether a connection is already running and reuse it.
   Run `cdp("Storage.getCookies")` there (no tab needed), keep only the cookies whose domain belongs to the site,
   save them to `sources/private/<site>_cookies.json`.
3. From then on: FamilySearch images with `python3 scripts/portals/familysearch_image.py <film> <image> <out.jpg>
   sources/private/familysearch_cookies.json`, other sites with `curl -b` or a `Cookie:` header.
4. A 401 usually means the user was logged out in Chrome. They log in again, then repeat step 2 once.

## 2. Avoiding blocks
- **One session per portal.** Two sessions at once can trigger the block on the very first request.
  Lock file `sources/paths/<portal>.lock`, delete it at the end.
- **Slowly:** pauses between pages (several seconds), no parallel `fetch()` on protected paths.
- On a block, captcha or "Server Exception": stop at once. The user solves the check, never bypass it.
  Then continue more slowly, jump by image number instead of turning pages.
- **A block can look like a normal answer.** One image server sent its "temporarily blocked" notice as an image with status 200.
  Look at the first downloaded image and at any image with an unusual size before you load more.
- **Never guess file names or tile numbers.** Many 404 answers in a row triggered a block after a single image. Read size and paths from the page.
- **Only the years you need.** Estimate the image range from two or three sample images (which year is on image 50, which on image 150) and load that part.
- **Read all pages of a book list.** A list can look complete although it has a second and third page (`?page=2`).
- **Save the image paths of a book once** (`sources/paths/<book>.json`). Then the book can be loaded again any time
  without a browser, and nobody turns its pages twice.

## 3. In the user's browser
- Work only in the background, never bring the tab to the front, never take over the screen. One tab per portal,
  close it at the end and check that no empty tabs are left.
- With browser-harness: every parallel session gets its own `BU_NAME`; first navigation with `new_tab(url)`, then reuse that tab.
- **Download folder:** a setting like `Browser.setDownloadBehavior` applies to the WHOLE browser while the connection lives.
  Set it right before the download and reset it to `default` right after (in `finally`). Otherwise the user's own downloads
  land in a strange folder.
- **Reuse one connection per website** (fixed name, e.g. `ancestry`, `familysearch`), do not open a new one per session:
  every new connection makes Chrome ask the user for permission again. Check whether it runs with `ps aux | grep browser_harness.daemon`,
  NEVER by running a browser-harness command (that starts a new connection). At the end do not stop it, only close your own tab
  (`Target.closeTarget`) and check that no empty tab is left. Connect Chrome only when work follows, not to test or tidy up.
- **One session at a time per connection, with an atomic lock.** "Check if the lock file exists, then create it" lets two sessions
  win at once. Use `scripts/browser_lock.sh acquire <name> <session>` (create with `noclobber`), wait for "mine", work, `release`.
- **Before every click or send, check the tab URL and the recipient/target** by script. Another session may have navigated
  the shared tab in between. A wrong tab is cheaper to catch than a wrong message.
- Login, two-factor, consent: stop and ask the user.

## 4. Online trees (Ancestry and similar)
- Navigate only by direct URL to the person page (ID from the GEDCOM export), not through the search.
- React forms: `element.value = ...` does not save. Only real typing (click, triple-click the field to select, type, Tab).
  Check the field value afterwards. `cmd+a` often does not select the field content there ("Max" became "MaxMax Peter").
- After two failed attempts on a form, no third round: give the user click instructions with all values and direct links.
- Read APIs are faster and cheaper than screenshots: read pages as text, check everything once at the end.
- The export often comes as a ZIP. Check it is fresh by the date in the GEDCOM header; `cmp old.ged new.ged` exposes an old file.
- Only enter what can be proven, delete nothing, do not accept hints, do not change settings.
- **Reading the tree's messages:** notifications (bell), person/photo/record hints, the tree's own error check and new DNA matches
  are worth reading as text every round. Treat each as a lead: check it against your file and the original record, never click "accept".

### Ancestry in detail (as of December 2026)
- Read the person list: `/api/treesui-list/trees/<TREE-ID>/persons?limit=100&page=N` in the logged-in tab (pages 1, 2, ...
  until empty; bigger limits gave server errors). Compare with that instead of looking at pages.
- Person page: `https://www.ancestry.com/family-tree/person/tree/<TREE-ID>/person/<PERSON-ID>/facts` (or your country domain).
- **Citations can be attached to an event** (birth, death, marriage). The details field takes at most 256 characters.
  Media (images) only attach to the person, not to an event.
- Dates on the German site: use English month names ("1 January 1900", "4 July 1900"). "Juli", "Dez", "Dezember" and "Feb" were refused.
  In the window "add event" even "Jul" gave a warning, only "July" went through. Read the saved date back.
- After adding a web link it can take about a minute until it shows. Reload first, do not save again (that made duplicates).
- The place suggestions can pick a wrong place. Type the full place and do not click a suggestion.
- The description field of an event sometimes stays empty although text was typed. Check it when you read everything back.
- Adding a child through the page's own `addperson` request: type `"Child"` with father and mother in `values.parentSet`. The types `"Son"` and
  `"Daughter"` created a spouse. Try one person, read it back, then do the rest.
- Deleting a person: only after the user's yes, one by one, with a saved text copy of the page before. Count the people before and after.
- People without a connection to the root person do not belong in the online tree.
- Places in the format "town, district, region, country" with the country in English ("..., Poland"). A region name in another
  language can be matched to a completely different place.
- Upload an image: click the upload button first, wait about 10 s, then set the file on the file input (`DOM.setFileInputFiles`).
- Web link as a source: the save button only becomes active after Tab and about 2.5 s.
- Many people: several parallel sessions with a cheap model, each with its own group of people and its own
  browser connection. Long runs as a background script that skips what is already entered.
- About 1-2 minutes per person. Read everything back once at the end.

## 5. Check success reports
Helpers sometimes report success that is not (an old file as a new export, a name typed twice). Always check yourself:
the file, reload the page, name AND dates.
