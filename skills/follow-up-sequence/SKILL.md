---
name: follow-up-sequence
description: Follow up after a sales call, a proposal or a silence without nagging. Sets when each touch goes out, gives every message something new, writes the drafts, ends with a polite close the loop email and lists which leads are overdue. Use when asked to write a follow up email, what to send after a proposal or a meeting, how to reply when a prospect went quiet or ghosted, to write a breakup email, to set a follow up schedule, or to find who is overdue for a follow up. Use it for any list of open leads, because it runs the overdue script on a CSV.
metadata:
  version: 1.0.0
---

# Follow up sequence

Most deals are lost to silence, not to a no. This skill sets a short schedule for following up, makes each message worth opening and tells you who is waiting on you today.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) for winning agency clients.

## Before you start (restate in five lines)
1. The lead, and what happened last. A call, a proposal, a first email or nothing.
2. The date of that event and what has been sent since.
3. What they said they cared about, in their words.
4. What you can add. A fact, an answer, an example or a smaller option.
5. The list of open leads, if the job is to find who is overdue.

## The schedules

| After | When | Touch | What goes in |
|---|---|---|---|
| A call | Within a day | Recap | What you heard, what was agreed, the next step and its date |
| A call | Day 5 | Value | One useful fact tied to something they said |
| A call | Day 12 | Check | Whether the next step still stands, with a smaller one offered |
| A proposal | Day 2 | Confirm | That it arrived, with one easy question |
| A proposal | Day 5 | Value | One new fact or a finding from their own data |
| A proposal | Day 10 | Options | A 15 minute walk through, or a smaller scope |
| A proposal | Day 17 | Close the loop | You will assume the timing is wrong. The door stays open. A review date |
| A first cold email | Working day 5 and 10 | Second and third email | See `cold-email` |
| A "not now" | Every 90 days | Nurture | One useful note with no ask |

Days are counted from the call or from the day the proposal was sent.

## What counts as something new

| Works | Does not |
|---|---|
| A fact from their own site, data or market | "Just checking in" |
| An answer to a question they asked on the call | "Any update" |
| A short example from a similar customer, if true | A copy of the last email |
| A smaller or phased option | A discount nobody asked for |
| A date that is real, such as your next free start | A deadline you made up |

## Drafts
After a proposal, day 2.

```
Hi Sara,

The proposal went over on Tuesday. Did it reach you and Jon in one piece?

One question while you read it. Is option two the right size, or would you
start smaller?

Maya
```

After a proposal, day 5.

```
Hi Sara,

One thing I checked after we spoke. Three of your reviews from the last
month mention calling on a Saturday and getting no answer. That is when the
form matters most.

It may change which option makes sense. Glad to walk through it for 15
minutes if useful.

Maya
```

Close the loop, day 17.

```
Hi Sara,

I have not heard back, so I will assume the timing is wrong and stop
writing.

The proposal stays valid until the end of March. If booking comes back up
the list, a one line reply is enough and I will pick it up from there.

Maya
```

## Who is overdue
Keep the open leads in a CSV with these columns. A sample sits in `assets/sample-open-leads.csv`.

| Column | What goes in |
|---|---|
| name, company | Text |
| stage | outreach, call, proposal or nurture |
| stage_date | The day the stage began, as YYYY-MM-DD |
| touches | How many follow ups have gone out since that day |

Run the script from this skill's folder. Use `python3` where `python` is not found. Leave out `--today` to use the current date.

```
python scripts/overdue.py assets/sample-open-leads.csv --today 2026-01-20
```

The output for the sample list, as printed.

```
Follow ups as of 2026-01-20

Overdue (3)

| Lead | Company | Stage | Sent | Next touch | Due | Days late | Note |
|---|---|---|---|---|---|---|---|
| Sara | Maple Street Dental | proposal | 1 | One new useful fact, no pressure | 2026-01-07 | 13 | Open 18 days |
| Marco | Oakline Roofing | outreach | 1 | Third email that closes the loop | 2026-01-19 | 1 |  |
| Priya | Fernhill Accounting | call | 0 | Recap with the agreed next step | 2026-01-19 | 1 |  |

Due today (2)

| Lead | Company | Stage | Sent | Next touch | Due | Days late | Note |
|---|---|---|---|---|---|---|---|
| Ben | Quarry Road Motors | call | 0 | Recap with the agreed next step | 2026-01-20 |  |  |
| Lena | Harbour Lane Vets | nurture | 0 | One useful note with no ask | 2026-01-20 |  |  |

Coming up in the next 7 days (2)

| Lead | Company | Stage | Sent | Next touch | Due | Days late | Note |
|---|---|---|---|---|---|---|---|
| Nadia | Tidewater Physio | proposal | 1 | One new useful fact, no pressure | 2026-01-21 |  |  |
| Tom | Bluepeak Software | outreach | 0 | Second email with a new angle | 2026-01-21 |  |  |

Later than 7 days (0)

Sequence finished (1)

| Lead | Company | Stage | Sent | What to do |
|---|---|---|---|---|
| Omar | Kite Logistics | proposal | 4 | Loop closed. Move to nurture |

Every touch is a draft for a person to approve. An opt out or a clear no ends the sequence at once.
```

With no shell, work out each due date by hand from the schedule table.

## Rules that matter
- Every touch adds something. A message with nothing new is not sent.
- Stay in the same thread so the history travels with it.
- One sender per account.
- Answer a reply the same day, within hours when you can.
- Stop at once on an opt out or a clear no. Record the reason as price, timing, competitor, no need or no decision.
- The close the loop email is honest. Send it only when you really will stop.
- Every message is a draft for a person to approve and send.

## Output format
1. The schedule for this lead with dates.
2. The next draft, in a code block, with what is new in it.
3. The remaining drafts in outline.
4. For a list, the script output and the three leads to deal with first.

## Related skills
`discovery-call` (the recap), `sales-proposal` (what you are following up on), `objection-handling` (when the reply is push back), `cold-email` (follow ups to a first cold email), `pipeline-review` (stale deals).

## Limits
Say that the day counts are starting points. A buyer who gave you a date gets followed up on that date, not on the schedule. The script works from the dates in the file and does not know what was said.
