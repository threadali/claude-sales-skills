# List checks

Forty six checks. A before you search, B on each company, C on the person and the route, D on cleaning, E on the batch before it is handed over. Lines marked **script** are found by `check_list.py`, which reads the file and opens no page. Each line names what to look for, the fault and the fix.

## A. Before you search

- [ ] **A1. Must haves you can see.** Fault, "needs a better website" as a filter. Fix, turn each into a sign with a place to look. See `ideal-customer-profile`.
- [ ] **A2. One segment, one place.** Fault, clinics and garages in one batch. Fix, two batches, or you will never know which one answered.
- [ ] **A3. The do not contact file exists.** Opt outs, customers, open deals and rivals, by website. Fault, "I know them by heart". Fix, export it now.
- [ ] **A4. Two or three sources.** Fault, only one directory, so you get those who pay to be in it. Fix, add one of another kind, such as a map and a job board.
- [ ] **A5. The terms of the source.** Fault, a tool copies a site that forbids it. Fix, read the terms and collect by hand or choose another source.
- [ ] **A6. A number to stop at.** Fault, 400 names and nobody written to. Fix, 50, then send.
- [ ] **A7. The recipe is written down.** Fault, nobody can repeat the search. Fix, the exact words, the place and the day.

## B. Each company

- [ ] **B1. It opens.** Fault, a parked domain or a site that sells something else. Fix, open the page before you add the row.
- [ ] **B2. The name customers use.** Fault, "MSD Holdings 2 LLC" in an email greeting. Fix, the trading name in the list, the legal one in a note.
- [ ] **B3. Domain only.** **Script** reads both, and the list should hold one. Fault, full links with tracking parts. Fix, cut after the first slash.
- [ ] **B4. Own site, not a profile.** Fault, a page on a directory or a social network as website. The script will treat all of these as one company. Fix, find the real domain, or write the profile link in the source column and leave the website for later.
- [ ] **B5. Each must have on its own.** **Script** for fails and blanks. Fault, "pass" for all because the first one was fine. Fix, test the one that fails most often first. It saves time.
- [ ] **B6. The proof is a page.** Fault, "looks big". Fix, the locations page with four addresses.
- [ ] **B7. Part of a chain.** Look for "a member of" or the same footer on many sites. Fault, you write to a branch that buys nothing. Fix, find who buys, or drop it.
- [ ] **B8. Alive this year.** Fault, the last sign of life is from years ago. Fix, call the number or drop the row.
- [ ] **B9. The place is where they work.** Fault, the address of the web designer or the accountant. Fix, the contact page.
- [ ] **B10. A band, not a number.** Fault, "37 staff" from a tool. Fix, "20 to 50", with where it came from.
- [ ] **B11. A signal has a day.** Fault, "hiring". Fix, "coordinator role, seen 12 Jan".

## C. The person and the route

- [ ] **C1. The right role for the deal size.** Fault, the owner of a firm of 300 for a small purchase. Fix, the entry rule in `account-mapping`.
- [ ] **C2. Two signs that they are there.** Fault, one old article. Fix, the team page and something from this year.
- [ ] **C3. The name as they write it.** Fault, an accent lost or a first name guessed from an initial. Fix, copy it.
- [ ] **C4. A work route.** Fault, a private address or mobile. Fix, take it out.
- [ ] **C5. Published or guessed.** **Script.** Fault, a pattern you worked out is marked published. Fix, "pattern guess", and send those last, in small numbers.
- [ ] **C6. A pattern needs two examples.** Fault, one address seen, five built. Fix, find a second published address at the same domain, or use the form.
- [ ] **C7. No probing.** Fault, a tool that knocks at the mail server for each spelling. Fix, one published route, a form or a call.
- [ ] **C8. A shared inbox is marked.** Fault, "info at" under a person's name. Fix, write the role into the message, and the route as shared.
- [ ] **C9. No person found.** Fault, a name invented from the domain. Fix, leave it empty. The phone line can tell you.
- [ ] **C10. "No sales mail" is respected.** Some contact pages say it. Fault, ignored. Fix, drop the row or choose another way in.

## D. Cleaning

- [ ] **D1. Doubles by domain.** **Script.** Fix, keep the row with the better person, and move what is useful from the other.
- [ ] **D2. Doubles under two domains.** The same firm with a .com and a local ending. The script cannot see it. Fix, sort by phone number and by street.
- [ ] **D3. The do not contact file was used.** **Script** with `--remove`. Fault, it ran on last month's file. Fix, export it on the same day.
- [ ] **D4. Opt outs by person too.** Someone changed company. Fault, you match only by website. Fix, match by name as well.
- [ ] **D5. Sources filled.** **Script.** Fault, "Google". Fix, the page.
- [ ] **D6. Dates are dates.** **Script.** Fault, 03/04/26, which means two days. Fix, year first, such as 2026-04-03.
- [ ] **D7. Columns kept.** Fault, a spreadsheet took the zero off phone numbers or turned a name into a date. Fix, set those columns to text before you paste.
- [ ] **D8. Dropped rows stay.** Fault, deleted, and found again next month. Fix, keep them with the reason in the status.
- [ ] **D9. Nothing private.** Fault, notes about a person's family or health. Fix, delete them.

## E. The batch

- [ ] **E1. Open five at random.** Follow the source link and test each value. Fault, one is wrong. Fix, open ten more. Two wrong, and you go through all.
- [ ] **E2. Count the reasons for dropping.** Fault, nobody looks. Fix, if one reason takes a third of the rows, change the recipe.
- [ ] **E3. The best ten by hand.** Fault, the list goes out in the order it was found. Fix, `lead-qualification`, then read the top.
- [ ] **E4. The countries are in it.** Fault, "Europe". Fix, one country in each row, for `cold-outreach-compliance`.
- [ ] **E5. The size fits the week.** Fault, 500 rows for a person who can start with 4 new people a day. Fix, the next 50 when these are done. Old rows lose their worth.
- [ ] **E6. The import was tried with three rows.** Fault, 50 broken records in the CRM. Fix, three, look, then the rest.
- [ ] **E7. What came back is used.** Bounces, "wrong person" and "we closed". Fault, only in the mailbox. Fix, back into the list, with the day.
- [ ] **E8. Someone owns it.** Fault, three copies. Fix, one file, one name.
- [ ] **E9. An end.** Fault, unused rows for years. Fix, a day on which rows with no contact are deleted, except the opt outs.

## Places a careless pass misses

- **Page two and three of the results.** The firms that are bad at being found may be the ones who need you.
- **The map, moved by hand.** Results change when you zoom into another part of the city.
- **The supplier's customers.** A tool that your buyers use often shows its customers on its site.
- **Exhibitor and sponsor lists.** They name firms that spend money, with the year.
- **Your own lost deals.** Check the reason and the date. Some have passed.
- **Who left a review.** For firms that sell to firms, reviewers are often companies of the same kind.
- **"As seen in" and partner pages.** One fit leads to ten.

## Working notes

- **Fail fast.** Order the must haves so that the quickest one to check that fails most often comes first.
- **Ten rows, then look.** After ten, ask if you would be glad to have all ten as customers. If not, change the recipe now.
- **A count is a result.** "Only 31 firms in this city fit" is worth knowing before you plan a year.
- **Do not trade depth for length.** Fifty rows with a reason to write beat five hundred names, since each row without a reason costs someone an evening.
- **Note what you typed.** The words that found the best three belong at the top of the next recipe.
