---
name: prospect-list-building
description: Build a clean B2B prospect list from public sources so every row is a company worth contacting. Turns an ideal customer profile into search recipes, one row per account with the right contact, a source for every value and a dedupe and exclusion pass. Use when asked to find leads or prospects, build a lead list or prospect list, do lead generation for outbound, find companies to sell to, find the decision maker and a contact route, or clean and dedupe a list before outreach.
metadata:
  version: 1.0.0
---

# Prospect list building

A small list of the right companies beats a large list of everyone. This skill turns a customer profile into a list you can trust, with a source next to every value and the rows that should not be contacted already removed.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) for winning agency clients.

## Before you start (restate in five lines)
1. The customer profile. Must haves, exclusions and triggers. With none, run `ideal-customer-profile` first.
2. The segment and the place for this batch.
3. How many accounts are wanted. Default to 50.
4. What already exists. Current customers, open deals, past leads and the list of people who opted out.
5. The tools on hand. Web search only, or a paid data source the person already has.

## The method
1. **Pick sources for the segment** from the table below. Two or three sources are enough for one batch.
2. **Write the search recipes** so the search can be repeated later. Examples sit under the table.
3. **Collect one row per company.** Check each must have as you go and drop the company the moment one fails.
4. **Find the right person.** Use the entry rule in `account-mapping`. The owner for small deals, the head of the area for mid sized ones, several people for large ones.
5. **Find a contact route** in this order. A published work address, the pattern used by other addresses at the same domain (marked as a guess), a contact form, a LinkedIn profile, the main phone line.
6. **Clean the list.** Remove duplicates by website domain. Remove current customers, open deals, competitors, exclusions and everyone on the opt out list. Drop any row with no contact route after three honest tries.
7. **Hand over** to `buying-signals` for the hook and to `lead-qualification` for the score.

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

## The list format

| Column | What goes in |
|---|---|
| company | Trading name |
| website | Domain only, used to remove duplicates |
| segment | Which profile segment it belongs to |
| location | City and country |
| size | The band you can check, such as staff or locations |
| must_haves | Pass or fail for each, in order |
| signal | One trigger or gap, with the date seen |
| contact_name | The person to write to |
| role | Their job title as published |
| route | email, form, linkedin or phone |
| route_status | published, pattern guess or unknown |
| source | The link where the company and the contact were found |
| added | The date the row was added |
| status | new, do not contact, or the reason it was dropped |

Keep the column names as written so a CRM import works without renaming.

## Rules that matter
- Public sources only. No logins to closed groups, no private data and no personal social accounts.
- Record the source and the date for every row. A row with no source is dropped.
- Keep the opt out list for good and check every new list against it.
- Keep personal data to the minimum. Name, role and a work contact route. Nothing about private life.
- Build in batches. Send to 50, learn from the replies, then build the next 50.
- Bought lists, scraping tools and probing mail servers to verify addresses are risky. They can hurt deliverability, break a site's terms and break privacy rules in some countries. Say this once, plainly, and then the person decides. See `cold-outreach-compliance`.
- A guessed address is labelled as a guess. Never present it as verified.

## Output format
1. A summary line. How many found, how many passed, how many dropped and the top reasons.
2. The list as a table or CSV with the columns above.
3. The search recipes used, so the batch can be repeated.
4. What was not checked.

With no web access, give the recipes, the empty template and one filled example row, and say that nothing was looked up.

## Worked example
Two rows from a batch for a web studio that sells to dental groups in Texas. The studio and both companies are made up.

| company | website | must_haves | signal | contact_name | role | route | route_status | source | status |
|---|---|---|---|---|---|---|---|---|---|
| Maple Street Dental | maplestreetdental.example | pass, pass, pass | Marketing coordinator role posted, seen 12 Jan | Sara | Owner dentist | email | published | Team page and careers page | new |
| Harbour Lane Dental | harbourlanedental.example | pass, fail | None | | | | | Map listing | dropped, single location |

The summary line for the batch. Found 64, passed 50, dropped 14. Top reasons were a single location (9), part of a corporate chain (3) and no contact route (2).

## Related skills
`ideal-customer-profile` (who belongs on the list), `account-mapping` (which person in each company), `buying-signals` (why now), `lead-qualification` (the score), `cold-outreach-compliance` (what you may send where).

## Limits
Say that public listings go out of date, that a role or an address seen today may have changed, and which rows rest on a guess.
