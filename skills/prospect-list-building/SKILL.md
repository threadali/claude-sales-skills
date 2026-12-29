---
name: prospect-list-building
description: Build a clean B2B prospect list from public sources so every row is a company worth contacting. Turns an ideal customer profile into search recipes, one row per account with the right contact, a source for every value and a dedupe and exclusion pass. Use when asked to find leads or prospects, build a lead list or prospect list, do lead generation for outbound, find companies to sell to, find the decision maker and a contact route, or clean and dedupe a list before outreach.
metadata:
  version: 1.0.0
---

# Prospect list building

A small list of the right companies beats a large list of everyone. This skill turns a customer profile into a list you can trust, with a source next to every value and the rows that should not be contacted already removed.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) for winning agency clients.

## Ground rules, never broken
- Never make up a company, a person, an address or a source. An empty cell is fine.
- Public sources only. No logins to closed groups, no private data and no personal social accounts.
- Record the source and the date for every row. A row with no source is dropped.
- Keep the opt out list for good and check every new list against it.
- Keep personal data to the minimum. Name, role and a work contact route. Nothing about private life.
- A guessed address is labelled as a guess. Never present it as verified.
- Bought lists, scraping tools and probing mail servers to verify addresses are risky. They can hurt deliverability, break a site's terms and break privacy rules in some countries. Say this once, plainly, and then the person decides. See `cold-outreach-compliance`.
- Nobody on the list is contacted by this skill, and nothing is imported without a yes.

## Before you start (restate in five lines)
1. The customer profile. Must haves, exclusions and triggers. With none, run `ideal-customer-profile` first.
2. The segment and the place for this batch.
3. How many accounts are wanted. Default to 50, and stop short when fewer fit. Never loosen a must have to reach the number.
4. What already exists. Current customers, open deals, past leads and the list of people who opted out.
5. The tools on hand. Web search only, or a paid data source the person already has.

Ask only when the answer changes the search.

| Question | Why it matters | If nobody answers |
|---|---|---|
| Which must have removes the most companies | It is tested first | Try three companies and see |
| Who must not be on it | A customer in a cold list costs more than a missed lead | Ask for the file, and mark the list "not checked against customers" |
| Will you write, call or both | It decides which route is worth finding | Find a work email first, then the main line |

## Where the facts come from
1. **The company's own site**, opened today.
2. **Public registers and licence lists**, for the legal name, the place and whether it is active.
3. **Maps, directories and member lists**, to find names. Check each on its own site.
4. **Data tools the person already pays for**, as tips. Mark what they say as a guess until a page shows it.

When a directory and the site differ, the site wins, unless it is older. When a tool and a page differ on the size, write the band that covers both and note it.

## Which list is this

| Case | What changes |
|---|---|
| Local firms in one city | Maps and registers. Expect owners, phones and few published emails |
| Firms that use a certain tool | The tool's customer page, partner directory and job ads that name it |
| Firms with a fresh trigger | Start from the trigger, such as job ads, then test the must haves. Small batches, sent within days |
| A short list of large accounts | Ten rows, several people in each, and a brief from `prospect-research` |
| An old list to clean | No new search. Check domain, person and date, and drop what fails |
| A list someone offers to sell | Ask for five rows with proof of source first. See the compliance skill |
| No web access | Recipes, the empty template and one example row. Say that nothing was looked up |

## The method
1. **Pick sources for the segment** from the table below. Two or three sources are enough for one batch.
2. **Write the search recipes** so the search can be repeated later. Examples sit under the table.
3. **Collect one row per company.** Check each must have as you go and drop the company the moment one fails.
4. **Find the right person.** Use the entry rule in `account-mapping`. The owner for small deals, the head of the area for mid sized ones, several people for large ones.
5. **Find a contact route** in this order. A published work address, the pattern used by other addresses at the same domain (marked as a guess), a contact form, a LinkedIn profile, the main phone line.
6. **Clean the list.** Remove duplicates by website domain. Remove current customers, open deals, competitors, exclusions and everyone on the opt out list. Drop any row with no contact route after three honest tries.
7. **Stop after ten rows and look.** Would you be glad to have all ten? If not, change the recipe before you go on.
8. **Run the check script** with the do not contact file, and fix or drop each row it names.
9. **Open five rows at random** and test every value against its source.
10. **Go through the checks** in [list-checks.md](references/list-checks.md), forty six lines.
11. **Hand over** to `buying-signals` for the hook and to `lead-qualification` for the verdict.

Build in batches. Send to 50, learn from the replies, then build the next 50.

## Three honest tries for a route
A try is a place you opened and read, not a guess.

| Try | Look at | Watch for |
|---|---|---|
| 1. Their own site | Contact, team, legal and privacy pages, the footer, a press page | An address inside a picture, or a form that only takes support questions |
| 2. Places they write in themselves | Map listing, member directory, talk or event page, job ad | An address for applications. It is for applicants, so do not use it |
| 3. The main line | Call and ask who looks after the area and how that person likes to be written to | Say who you are. The answer may be "please do not", and that counts |

## Signs you can see for common must haves

| You need to know | A sign | Weak, so do not use it alone |
|---|---|---|
| More than one location | A locations page, several map listings with one name | A map drawn on the home page |
| They sell online | A basket that works | "Shop" in the menu |
| They spend on adverts | Entries in a public ad library, seen today | A tracking tag on the site |
| They have someone for the area | A name and title on the team page | A job ad, which means the seat may be empty |
| They use a certain tool | The tool is named in a job ad or a help page | A lookup tool on its own |
| Staff band | People on the team page plus open roles | One number in a directory |

## When to drop a company
Test the quickest must have that fails most often first, and stop at the first fail.

| You find | Do this |
|---|---|
| One must have fails | Drop it, status "dropped" and the reason |
| One cannot be checked in five minutes | Keep it as "unknown" for the first ten rows. If it happens often, the must have is wrong |
| It fits, and there is no person | Keep it. The main line can tell you who |
| It fits, and there is no route after three honest tries | Drop it |
| It belongs to a chain | Add the parent if the parent fits. Drop the branch |
| It is a customer, an open deal or a rival | Drop it, and add it to the do not contact file |
| The site is new and says little | Keep it, and look again in three months |

## Where to look

| Segment | Public sources that work |
|---|---|
| Local businesses | Map listings, local directories, chamber of commerce lists, review sites, licence registers |
| Software and tech | Product directories, job boards, funding news, integration marketplaces, conference sponsor lists |
| Online shops | Store directories, marketplace seller pages, technology lookups |
| Professional services | Association member lists, award shortlists, conference speaker lists, company registers |
| Any | The company website (team, about, contact, careers), press releases, your own CRM of lost and old leads, referrals from customers |

Search recipes to adapt.

```
"dental clinic" "our locations" Austin
site:linkedin.com/company "managed IT services" Leeds
intitle:"meet the team" "physiotherapy" Manchester
"we're hiring" "marketing coordinator" dental Texas
```

How to build a recipe. Start with the words a firm of this kind uses about itself, add the sign of a must have, add the place, then take out what disturbs.

| Step | Example |
|---|---|
| Their own word | "dental clinic" |
| The sign of a must have | "our locations" |
| The place | Austin |
| What to take out | -jobs -directory -"near me" |
| The same in other words | "dentist" "our clinics" Texas |

If a recipe gives fewer than five fits on the first two pages, change the sign, not the place. Search tools read quotation marks and minus signs in their own way and change it over time, so look at the results and not at the rule.

## The list format

| Column | What goes in |
|---|---|
| company | Trading name |
| website | Domain only, used to remove duplicates |
| segment | Which profile segment it belongs to |
| location | City and country |
| size | The band you can check, such as staff or locations |
| must_haves | Pass or fail for each, in order |
| email | Optional. The address itself, when there is one |
| signal | One trigger or gap, with the date seen |
| contact_name | The person to write to |
| role | Their job title as published |
| route | email, form, linkedin or phone |
| route_status | published, pattern guess or unknown |
| source | The link where the company and the contact were found |
| added | The date the row was added |
| status | new, do not contact, or the reason it was dropped |

Keep the column names as written so a CRM import works without renaming.

Status decides who is contacted. Only "new" goes on.

## Check the list
Run it from this skill's folder. Use `python3` where `python` is not found. The do not contact file needs a website column, an email column or both.

```
python scripts/check_list.py assets/sample-list.csv --remove assets/sample-do-not-contact.csv --today 2026-01-20
```

The output for the sample, as printed.

```
| Row | Company | Fix or drop | Look at |
|---|---|---|---|
| 3 | Maple Street Dental Ltd | same website as row 2 | guessed route; no signal |
| 4 | Harbour Lane Dental | a must have failed | no signal |
| 5 | Quarry Road Dental | no source |  |
| 6 | Birch Dental Group |  | no person named; no signal; added 171 days ago |
| 7 | Oakline Dental | on a do not contact file | no signal |

6 rows with status new. 2 with nothing to fix, 4 to fix or drop.
The check reads the file only. Open the source of a few rows yourself.
```

Row 3 is worth a look before it goes. Jon is a second person at the same firm, so he belongs in the plan from `account-mapping` and not in a row of his own. Row 6 needs a new look at its page after half a year. The script asks for one after 90 days, which is a starting value you change with `--max-age`. With no shell, sort by website, by status and by date, and check the same things by eye.

## How to repair an old or a weak list, smallest first
**Minutes**
1. Run the script and drop the doubles, the fails and everyone on the do not contact file.
2. Cut websites down to the domain and write dates with the year first.

**An hour**
3. Open the top twenty and check that the person is still there.
4. Fill the missing sources. A row that nobody can trace goes.

**A day**
5. Add a signal to the rows that fit best, and leave the others for later.
6. Write a new recipe from the three best rows. What do they share that you could search for?

**Needs approval**
7. Buying data, a new tool, an import into the CRM or deleting rows for good.

## Output format
1. A summary line. How many found, how many passed, how many dropped and the top reasons.
2. The list as a table or CSV with the columns above.
3. The first ten to write to, with one reason each.
4. The search recipes used, so the batch can be repeated.
5. The result of the check script and of the five rows you opened.
6. **Still open.** What was not checked, which rows rest on a guess and which file is missing.

With no web access, give the recipes, the empty template and one filled example row, and say that nothing was looked up.

## Worked example
Two rows from a batch for a web studio that sells to dental groups in Texas. The studio and both companies are made up.

| company | website | must_haves | signal | contact_name | role | route | route_status | source | status |
|---|---|---|---|---|---|---|---|---|---|
| Maple Street Dental | maplestreetdental.example | pass, pass, pass | Marketing coordinator role posted, seen 12 Jan | Sara | Owner dentist | email | published | Team page and careers page | new |
| Harbour Lane Dental | harbourlanedental.example | pass, fail | None | | | | | Map listing | dropped, single location |

The summary line for the batch. Found 64, passed 50, dropped 14. Top reasons were a single location (9), part of a corporate chain (3) and no contact route (2).

What the numbers say. Nine of 14 were dropped for a single location, so the next recipe starts with "our locations". Three belonged to a chain, which costs ten minutes each to find out, so look at the footer first.

## Illustration
Take a partner directory such as the one [Shopify keeps](https://www.shopify.com/partners/directory) for its partners, checked 2026-12-26. If you sell to agencies that build online shops, it gives names sorted by the service they offer.

It is a place to find names and not a list to load. Copying it with a tool may break the terms, so read them. Each name still has to pass your must haves on its own site, and the "contact" button there is for their customers. Open the firm, find the person and note both links.

## Pass criteria
- [ ] Every row has a website, a source that opens and a date.
- [ ] Every must have was tested one by one, and fails are dropped with the reason.
- [ ] The list was checked today against opt outs, customers, open deals and rivals, or says that it was not.
- [ ] There is one row for each company, and guessed routes are marked.
- [ ] Five rows picked at random were opened and were right.
- [ ] No row holds private data.
- [ ] The recipes are written so that someone else would find the same firms.
- [ ] The batch is no larger than what can be written to while it is fresh.

## Related skills
`ideal-customer-profile` (who belongs on the list), `account-mapping` (which person in each company), `buying-signals` (why now), `lead-qualification` (the verdict), `cold-outreach-compliance` (what you may send where).

## Limits
Say that public listings go out of date, that a role or an address seen today may have changed, and which rows rest on a guess. Say that anything here about privacy rules is general information and that a qualified lawyer in the recipient's country decides.
