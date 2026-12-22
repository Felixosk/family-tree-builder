---
name: family-tree-builder
description: "Workflow for a family history project built from this kit (family.ged + patch scripts + vault): work in new findings, certificates, photos or family stories, read parish registers and records cheaply, build the tree page and Obsidian notes, keep the Ancestry tree in sync, prepare an archive trip and work in its photos. Triggers: 'genealogy', 'family tree', 'family history', 'ancestors', 'new certificate', 'read this parish register', 'DNA match', 'archive trip', 'photos from the archive', 'sync'. For archive knowledge and old scripts also use genealogy-research, for archive websites in the browser archive-portals and browser-harness."
---

# Family tree builder: family history research with Claude

**This is a roadmap, not a cage.** The steps here are tested. If you (Claude) see a better, cheaper
or faster way, propose it with a short reason. Fixed are only the rules on evidence, privacy and asking before
expensive runs in AGENTS.md.

**New project or beginner?** Start with `GUIDE.md` in the kit: Ancestry account, collect family papers,
DNA tests (oldest generation first), write to archives, then research. Propose the next step from there.
For Poland and Czechia: `regions/poland-czechia.md` in the kit.

Works in a project folder created from the kit's `template/`. The rules are in the project's `AGENTS.md`,
this skill is the workflow. If they disagree, AGENTS.md wins.

## At the start of every session
1. Read `PROCESS.md` (current state only), `git status`, `git log --oneline -20`.
2. `python3 scripts/build_all.py`: GEDCOM 0 errors? Otherwise fix that first.
3. Does the user have an inbox note (e.g. Obsidian "Family Tree Inbox", section "Open")? Work it in too.

## A research round runs to the end (no "should I enter it online now?")
A round is only DONE when all five steps are ticked. Do them yourself, in order, without asking in between:
1. **Read.** Several parallel Claude sessions (not sub-agents), one book or image range each, `curl` only, no browser.
   They write REPORTS only, each with a section "For family.ged". They never touch `family.ged`.
2. **Check and enter.** Exactly ONE writer session changes `family.ged`. Before it lifts a status to Proven or sets a
   new parent link it re-reads that passage itself on the enlarged image (second reading). Then patch script,
   `rebuild.py` 0 differences, `build_all.py`, tree page.
3. **Online tree.** Right after that, one session enters everything that is now Proven (person AND parent link).
   Do not wait for the user.
4. **Read the online tree's messages, never accept them.** In the same session read notifications, record and photo
   hints, the tree's own error check and new DNA matches as text. Check each against `family.ged` and the original
   record: right / wrong / open (and which book). Never click "accept". New leads become reading tasks for the next
   round; contacting people (photo owners, DNA matches) is a drafted text for the user.
5. **Counter-check and close.** Fetch the online person list fresh, then `python3 scripts/online_tree_gap.py`
   (target: 0 missing; exit code 1 while a Proven person with a Proven parent link has no online ID). Count, do not
   estimate. Then archive finished sessions, send ONE closing message:
   new in the tree · new online / deliberately not entered (count + reason) · open / next round.
Rules for the sessions: the main chat answers side-session questions itself and only asks the user when money outside
the subscription is spent, something is sent, or the user must act (login, phone call). Every finished session reports
its result at once in 1-3 lines (also a null result). Only one session at a time may use a shared browser connection:
`scripts/browser_lock.sh acquire|release <name> <session>` (atomic lock, see `archive-portals`).

## Before searching or reading
1. `python3 scripts/already_read.py "<name>"` and `"<book/call no.>"`. Read the hits first.
2. Answer the five questions from `vault/Research/Coverage.md` and write them into the research note.
3. Cheapest step first: web search and indexes (FamilySearch, Geneteka, Matricula index volumes, Ancestry search),
   then an email to the responsible archive, only then reading images.
4. Estimate the cost and ask if more than 30 images or more than 3 helpers.

## Reading images (the expensive part)
Reading old handwriting uses most of the compute. So:
1. **Sample:** 20 images. If the place or name never appears: stop and ask.
2. **Screen with `scripts/read_images.py`** (one image per fresh call, 1200 px, sonnet or haiku, emergency brake built in).
   Result TSV into `vault/Research/`. No long helper chats with 50 images.
3. If you do use helpers (sub-agents): set `model` explicitly, at most 3-4 at a time, at most 25 images each,
   each on its own book with its own result file. Write into the task: "On 'request limit' or 'media removed'
   stop at once and report, at most 2 retries."
4. Read **hits** on the full image with the strongest model and save a crop enlarged at least 3x
   (`sources/scans/<date>_<topic>/crops/`).
5. **Blind second reading** only when the reading carries a status of the direct line: the second helper gets only the image.
6. Before a big "nothing found" counts: calibration (`scripts/calibrate.py`), recall at least 90 %.
7. Update `vault/Research/Coverage.md`: book, years, images, read yes/no, result. Also when nothing was found.

## New documents, photos, voice messages from the user
1. Everything into `sources/scans/<date>_<topic>/` (photos of people into `sources/photos/`), back it up, link in `evidence_links.tsv`.
2. Many images: contact sheets or `scripts/read_images.py`, transcription by a cheap model in blocks, check the important places
   (names and dates of the direct line, conflicts) yourself on the enlarged image.
3. Read backs, stamps and margin notes too. Transcribe voice messages, record statements as family knowledge (QUAY 1).
4. Give open questions for relatives as a ready, simple message the user can forward.
5. Then continue with "Working in a finding" below.

## Archive trip
Guide: `ARCHIVE_TRIP.md` in the kit. The short version:
- **Before:** ask each archive if the book is online, if it sends scans and if the original is handed out. Order by email with call numbers.
  Prepare per stop: order list by value, question per book, phrase sheet in the local language, printed confirmation, plan B.
- **Evening of the day:** copy by cable, compare count and pixel size, sort by book, write the handover file.
- **After:** table "image range = book, years", one reading session per book, list unread gaps, one writer session with a second reading.
  Upload only the images that `family.ged` cites.
- Photos of a register page you already had as a copy are the same witness.

## DNA
Raw data and match names only in `sources/private/`. Sort matches by parent side and shared matches (Leeds method).
Upload to GEDmatch and others only after the user says yes; for GEDmatch use a GEDCOM extract with direct ancestors only,
living people as "Private", without notes and images.
Regions are no evidence for a place of origin. With both parents tested, sort every match to a side first, then look at the trees
of the matches for villages and check those in the parish register.

## Working in a finding
1. Back up the image (e.g. a private cloud drive), link in `sources/evidence_links.tsv`. Save online finds as screenshot or PDF.
2. Transcript into `vault/Documents/`.
3. Patch script: copy `scripts/patches/0001_example_baptism.py`, next number NNNN, ID range NNNN.
   Every fact with `cite(...)` (where found, verbatim excerpt, link, QUAY) and `status(...)`.
4. Test on a copy: `GED=/tmp/t.ged python3 scripts/patches/NNNN_x.py`, then `python3 scripts/rebuild.py`,
   with 0 unexplained differences `python3 scripts/rebuild.py --apply`.
5. `python3 scripts/build_all.py`, look at `reports/tree.html`.
6. Status per AGENTS.md 2 and 11. A proof file only for indirect evidence or a conflict. If a Proven rests on family papers
   without a certificate, the status note says so.
7. New names into the watchlist. A changed reading into `sources/superseded-readings.tsv` and
   `python3 scripts/check_readings.py --only 1`.
8. Journal entry (`journal/YYYY-MM.md`), PROCESS.md only if the state changes. Commit.
9. Tell the user what was entered, with source and link.

## Who gets into family.ged
Direct ancestors, their siblings and spouses, and everyone with a documented connection to them. People who only share the surname
or the village go as a table into `vault/Research/`, with source and image. They become a person in `family.ged` when a record connects them.
Before calling two people siblings or the same person: compare the parents in both records, then age and house.

## Online tree (Ancestry, MyHeritage ...)
Enter in one batch per research round (see above), only the direct line and only what can be proven (batch list in PROCESS.md).
If you want to see unconfirmed people in the tree page, add a view "All" that shades them by status; the default
views show only what is proven.
Before entering: does every new person and link have a source? Guesses stay local.
Afterwards read everything back once (reload the page), not after every person.
How to click through Ancestry with browser-harness: skill `archive-portals`.

## Costs (optional)
Only if the user wants to track them: fees in `COSTS.md`, Claude compute with `python3 scripts/claude_costs.py`.
The rule to estimate and ask before big runs always applies.

## "sync" (end of a work round)
Check follow-ups, `build_all.py` 0 errors, `rebuild.py` 0 differences, keep PROCESS.md short
(done items out, into the journal; check with `wc -l PROCESS.md`, aim below 150), commit, tell the user in a few lines: found, open, next step.

## Sharing the tree page
`reports/tree.html` is a single file. Before sharing: living people only with the birth year, no documents of living people.
If you use Claude artifacts, you can publish the file as a private artifact; check it locally in a browser for errors first.
