# Archive trip: plan it, photograph, work it in

## 1. Is the trip worth it?
Travel only when several open questions sit in the same area and email no longer helps. First ask each archive:
1. Is the book online already?
2. Do you send scans, and what do they cost? That is usually cheaper than a trip.
3. Is the original handed out in the reading room at all? Some volumes are only shown on screen.

Collect the open points in `vault/Research/On_Site.md` with call number, years and the question each book answers.

## 2. Four to six weeks before
- **Order by email with call numbers** and get a written confirmation. Many archives limit the number of books per day.
- Ask: opening hours on that exact day, limit per day, phone photos allowed, form needed, fee. If website and email differ, print the email.
- Sort the order list by value. The first three books have to answer the main questions, the rest is for spare time.
- For every book write down the question, the years, the names in all spellings and what would count as an answer.
- **Send difficult questions in writing beforehand, in the local language.** You cannot count on staff speaking yours.
- Papers: passport, printed confirmations with reference numbers, proof of descent for young records, cash in the local currency.
  Some offices do not accept a digital signature, so bring the letter and sign it there.
- **Phrase sheets:** Claude writes one page per stop with short sentences in the local language and a translation: who I am, what I ordered,
  may I take photos, please write the answer on this sheet. Have a native speaker check them if you can.
- Confirm again two days before and keep a plan B for each half day. Small archives sometimes cancel at short notice.

## 3. In the reading room
1. **First photo of every book: the cover, or a slip with call number, title and years.** Without it you will not know later which book the photos came from.
2. Then the whole page, then the entry close up. Neighbours and margin notes are only on the whole page.
3. No flash. Look for an index of names at the end of the volume and use it to pick the pages.
4. Photograph whole files if time is short. Reading can wait until you are home.
5. Write down what the archivist says, with the name of the archive and the date. "These sheets no longer exist" is a result and goes into `Coverage.md`.
6. Photograph the receipt and the order slips too.

## 4. The village and the people there
- Ask before you record a conversation. Take photos of old pictures including the back, and write down who said who is on them.
- What people tell you is family knowledge (QUAY 1). Send your transcript back to them and ask for corrections.
- A thank-you message goes out first. Follow-up questions come later, few and numbered.
- Do not send research questions to relatives who are mourning.

## 5. Same evening: save the photos
1. Copy by cable. Photos exported from a cloud library can be small previews: compare file size and pixel size.
2. **Count.** Check that the image numbers have no gaps between the first and the last photo of the day. Only then delete on the phone.
3. Sort into folders by book: `sources/scans/<date>_<archive>/<no> - <call number>/`. Keep a folder "not assigned yet".
4. A full day can be several GB. Keep the full set on your disk plus one backup, and upload to the cloud drive only the images that `family.ged` cites.
5. Claude writes a handover file: where the photos are, which image range is which book, what was seen on the spot, what the archivist said,
   what is still open. A fresh session can start from that file alone.

## 6. Work it in
1. One reading session per book or image range, reports only. Every report starts with a table: image range, book, years, read completely yes/no.
2. List the gaps (images nobody has read) and close them. Title pages and lists of owners are easily skipped.
3. One writer session re-reads each passage it enters on the enlarged image.
4. A photo of a register page you already had as a copy is not a second witness.
5. Then the usual round: patch script, `rebuild.py`, `build_all.py`, online tree, gap check.
6. Put new questions into `On_Site.md` or into a letter. Look online first, the trip often tells you which register to look for.
