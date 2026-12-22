# Learnings: what works, what to avoid

Rules from practice, written so that they fit any family. The short version is in `template/AGENTS.md`, here are the reasons.

## 1. Avoid waste

Reading old handwriting from images uses by far the most compute. Searching an index or writing an email uses almost none.

- **Helpers can get stuck in a loop.** If several reading helpers get many images at once, the service answers "request limit" and they
  retry endlessly. Limit: at most 25 images per helper, at most 2 retries, stop at once on "request limit". `scripts/read_images.py` has
  this built in. A rule written only into the task text is not enough.
- **One image per fresh call.** In a long chat every image already read is processed again on every later step. Downsize to 1200 px, write the
  result as one line into a file, and read only the hits with the strong model on the full image.
- **Do not read books that cannot answer the question.** Answer the five questions in `template/vault/Research/Coverage.md` first, then read a sample
  of 20 images. If the place or name never appears, stop.
- **Do not search twice.** Write everything read into `Coverage.md`, also when nothing was found, and run `scripts/already_read.py` before every search.
- **Keep `PROCESS.md` below about 150 lines.** Every session reads it. Finished entries move to `journal/` at every "sync".
- **Update the online tree in one batch per round,** only the direct line, only what can be proven. Read pages as text, not as screenshots.
- **Archive websites block fast loading.** One session per portal (lock file), pauses, save image paths once and load without a browser afterwards.
- **Patches need fixed ID ranges.** A script that looks for "the next free ID" creates duplicates as soon as the order changes. That is why
  patches are called `NNNN_topic.py` and only use IDs from their own range. When the chain gets long: `rebuild.py --new-base`.
- **Blind readings only where a reading carries a status.** If the open question is which of several people with the same name is meant, another
  reading does not help.

## 2. What should be the default

1. **Emails to archives and offices** in the first week. A reply often names exactly the source you need.
2. **Index first,** then images.
3. **A second record type** for every parent-child link: land register, farm handover, civil registry or military next to the parish register.
4. **Back-calculate the age at death.** Years, months and days give the exact baptism day.
5. **curl instead of a browser** where the image server is open.
6. **A DNA test** of the oldest living generation. It can confirm a line that is only probable on paper.
7. **One folder with git as the truth.** The online tree is only a tool.

## 3. Method

Status levels (Proven, Probable, Possible, Unresolved, Disproven), a citation with a verbatim excerpt on every fact, "an index is not an image",
"not found" only with coverage, and a second review with the task "destroy this proof".

- **Calibrate before large screenings:** `scripts/calibrate.py` with 20 known pages. Below 90 % recall a "nothing found" does not count.
- **Two readings by the same model family are not a second witness.** They share the same reading mistakes.
- **A proof file only for indirect evidence or a conflict.** One for every proven person cannot be kept up.
- **DNA match names** only as pseudonyms, real names only in `sources/private/`.

## 4. Evidence and reading

1. **An imported online tree is a starting point.** Most of it usually rests on other people's trees, and they copy each other's mistakes. Check for
   impossible ages first.
2. **Regional specialist sources beat the big portals:** village books, local historians, regional forums, authors of transcriptions.
3. **Read the neighbours too.** The entry you need may be two numbers further on in an image you already have.
4. **Handwriting read without enlargement is often wrong.**
5. **Corrections have to go everywhere** (person, media, notes, letters): `sources/superseded-readings.tsv` plus the check script.
6. **Two transcripts of the same record are one witness.** A photo of a page you already have as a copy is not a second one either.
7. **Do not set a status too early.** Disproven only with an original or a hard impossibility.
8. **Search for the rare associated name,** for example the bride's, when the family name is common.
9. **Printed editions normalise place names.** Check the place of origin on the original.
10. **Read your own folder again:** source notes, stamps and margin notes on certificates you already have.
11. **Farm and court files name relationships that parish registers leave out.** Sales contracts and inheritance files list children, heirs and death dates.
12. **Look for the scribe's corrections.** A name corrected above the line is easily missed. If one fact is wrong and everything else fits,
    look at the image again.
13. **A cross next to a baptism is not a death date.**
14. **The marriage record is the way past a dead end.** Civil marriage records often give birth dates, birth places and both pairs of parents.
15. **Same surname, same village, different family.** Compare the parents in every record before you call somebody a sibling.
16. **Image number and folio number are two different things.** Write both, e.g. "image 120 (fol. 58v)".
17. **A name register gives no parents and no age.** A match stays Possible until a second record joins in.
18. **Reports can contradict each other.** The session that enters the finding decides on the image.
19. **Never write the date of a statement next to "died".** "Died, according to uncle, 1 January" reads like the death date. Write "Died, date unknown
    (told by uncle, chat of 1 January)".
20. **Invented times are invented facts.** Only the date or the real time.

## 5. DNA

1. **Check the line for sex first.** Y-DNA only tests the pure paternal line.
2. **Test both parents if you can.** Then every match of the child can be sorted to one side.
3. **Regions are no evidence for a place.** Use the matches and their trees, then read the parish register.
4. **A match's tree is a signpost.** It can give you a village name. The link stays Possible until a record confirms it.

## 6. When nothing works: "around the corner"

Through other people:
1. Siblings and their descendants (estates, letters, search requests).
2. In-laws, godparents, witnesses: they often lead to the place of origin.
3. The second marriage: whoever remarried had to state what happened to the first spouse.
4. Living relatives in side lines as DNA testers and witnesses (never without consent).

Through records that are not called "genealogy" (Germany):
5. German Red Cross tracing service, church tracing service and home-town card indexes (today the Federal Archives), Arolsen Archives.
6. Equalisation of burdens files (Federal Archives, Bayreuth): expellees described farm and family in detail.
7. Wehrmacht and prisoner-of-war records (former WASt, today the Federal Archives), WWI casualty lists (CompGen).
8. Admission and naturalisation files (late repatriates: Federal Office of Administration, access request under GDPR art. 15).
9. Residents' registers, address books, land registers, cadastre, tax lists.
10. Margin notes on certificates (name changes, corrections, allowances).

Through places:
11. Village chronicle, local family book (Ortsfamilienbuch), home-town association.
12. The mother parish: chapel villages often have no books of their own.
13. Marriage place on the way: emigrants, soldiers and refugees married where they happened to be.
14. Check place names on the original: duplicate names, renamings, translations.

Through people who searched before:
15. Regional forums, old threads about the place.
16. Write to authors of books and transcriptions. Keep it short: thanks, the request, the necessary details.
17. Search other people's trees for attached images, not for personal data. Ask the owner for the source.

Through technology:
18. Name index across all collections with rare associated names (FamilySearch, Geneteka).
19. Web archive (web.archive.org) for pages that have disappeared.
20. Read your own folder again with what you know today.

And then wait. Many routes take weeks. Put follow-ups with a date into PROCESS.md.

## 7. Working with several sessions

1. **A round has five fixed steps** (read, check and enter, online tree, read the tree's messages, counter-check and close). The main chat runs all of them
   without asking. The counter-check is a script with an exit code (`online_tree_gap.py`), so "done" is a number.
2. **Readers write reports, one writer changes the file.**
3. **Second reading before Proven.** The writer re-reads every passage that lifts a status or sets a new parent link on the enlarged image.
4. **`curl` first, browser last.** Sites with a login work with a cookie saved once (`Storage.getCookies`, only the site's domain, stored in
   `sources/private/`). On a 401: log in again, save the cookies again.
5. **One browser connection per website, reused.** Every new connection means a new permission prompt. Check with `ps`, close only your own tab.
6. **Locks must be atomic.** "Does the file exist?" followed by "create it" lets two sessions take the lock at once. Use `scripts/browser_lock.sh`.
7. **Verify the tab and the recipient by script right before every click or send.** Another session may have moved a shared tab.
8. **Read the online tree's messages, accept nothing.** Check each hint against the original record first.
9. **The main chat answers the side sessions.** It asks the user only for spending money, sending something, or things only the user can do.
10. **Every finished session reports at once** in 1-3 lines, also when nothing was found.
11. **Check success reports yourself.** An old file can be passed off as a new export.
12. **Before "this is still open", look at the newest journal entry.** Overviews go stale.
13. **Fetch the live version of a published page before you build it again.** Somebody may have changed it online.

## 8. Tree and online tree

1. **Do not add people without a connection to you.** People with the same surname from the same village float around in the tree as loose groups and end up
   online. Keep them as a table in `vault/Research/`. `online_tree_gap.py` lists them separately.
2. **"Proven" needs a word on what it rests on.** If it rests on family papers, the note says that the certificate is missing.
3. **Test the tree page on a real phone and inside the app you share it with.** Some apps put their own bar over the page. Fixed elements need
   `env(safe-area-inset-top)`. Load small portraits first and the big images on tap.
