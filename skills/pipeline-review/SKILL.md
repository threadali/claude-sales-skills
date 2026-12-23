---
name: pipeline-review
description: Review a sales pipeline and say what to do this week. Reads a deal list, totals the pipeline by stage, weights the forecast, works out coverage against target, flags stale deals, close dates that have passed and deals with no next step, counts why deals were lost and ends with an action for each deal. Use when asked to review the pipeline or a deal list, run a weekly pipeline or forecast meeting, forecast sales for the month or quarter, find stuck or stale deals, work out pipeline coverage, define deal stages, or clean up a CRM export. Use it for any deal list, because it runs the report script on a CSV.
metadata:
  version: 1.0.0
---

# Pipeline review

A pipeline is only useful if it is honest. This skill turns a deal list into the few numbers that matter, points at the deals that are not moving and ends with what to do about each one this week.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) for winning agency clients.

## Before you start (restate in five lines)
1. The deal list. A CSV, a CRM export or a pasted table.
2. The period and the target for it.
3. The stages in use and what each one means.
4. How long a sale usually takes.
5. The date of the last review and what was agreed then.

## Stages that mean something
A stage is set by what the buyer has done, not by how the last call felt.

| Stage | A deal is here when | Default chance |
|---|---|---|
| Qualified | The company fits the profile, a real problem is named and a person is engaged | 20 percent |
| Discovery | A discovery call has happened and the problem, its cost and the people who decide are known | 40 percent |
| Proposal | A proposal is with the person who signs | 60 percent |
| Negotiation | They said yes in principle and the price or terms are being settled | 80 percent |
| Won | Signed | |
| Lost | A clear no, or no reply for 60 days after the last follow up | |

The chances are defaults. Replace them with your own once you have 20 closed deals.

## The method
1. **Clean the list.** Every open deal needs an amount, a stage, the date of last contact, a close date and a next step.
2. **Run the report.**
3. **Read the coverage.** The open pipeline divided by what is still to win. The coverage you need is one divided by your win rate.
4. **Go through the flagged deals** and give each one of three outcomes. Advance it with a next step and a date, check it again by asking the missing question, or close it as lost.
5. **Check the stages are honest.** A deal in proposal with no known signer goes back to discovery.
6. **Read the losses.** Look for a pattern and send it back to `ideal-customer-profile` or `lead-qualification`.
7. **Write the actions for the week.** One per deal, with an owner and a date.

## Run the report
Export the deals to a CSV with these columns. A sample sits in `assets/sample-deals.csv`.

| Column | What goes in |
|---|---|
| deal | Name of the deal |
| stage | An open stage, or won, or lost |
| amount | A number |
| last_activity | The last real contact with the buyer, as YYYY-MM-DD |
| close_date | Expected or actual close, as YYYY-MM-DD |
| next_step | What happens next. Empty when nothing is agreed |
| reason | Optional. Why a lost deal was lost |

Run the script from this skill's folder. Use `python3` where `python` is not found.

```
python scripts/pipeline_report.py assets/sample-deals.csv --today 2026-01-20 --target 60000
```

The output for the sample list, as printed.

```
Pipeline as of 2026-01-20

| Stage | Deals | Amount | Chance | Weighted |
|---|---|---|---|---|
| Qualified | 2 | 12,000 | 20 percent | 2,400 |
| Discovery | 2 | 14,000 | 40 percent | 5,600 |
| Proposal | 2 | 32,000 | 60 percent | 19,200 |
| Negotiation | 1 | 9,000 | 80 percent | 7,200 |
| Open total | 7 | 67,000 |  | 34,400 |

Won 2 deals worth 18,500. Lost 3.
Win rate 40 percent of closed deals (2 of 5).
That is a small sample, so treat the win rate as a rough guide.

Target 60,000. Still to win 41,500. Open pipeline covers that 1.6 times.
At your win rate you need about 2.5 times, so coverage is not enough.
The weighted forecast adds 34,400, which would bring the period to 52,900.

Deals that need attention (4 of 7 open)

| Deal | Stage | Amount | What is wrong |
|---|---|---|---|
| Bluepeak Software content retainer | Proposal | 18,000 | Stale, 33 days since contact. Close date passed on 2026-01-10. No next step |
| Tidewater Physio new site | Discovery | 8,000 | Stale, 42 days since contact. No next step |
| Kite Logistics lead tracking | Qualified | 12,000 | No close date |
| Quarry Road Motors ads and pages | Qualified | 0 | No amount |

38,000 of the open pipeline (57 percent) sits in flagged deals.

| Why deals were lost | Count |
|---|---|
| No decision | 2 |
| Chose a cheaper agency | 1 |

The chances per stage are defaults. Replace them with your own history when you have it.
```

Use `--stages "new=0.1,demo=0.4,quote=0.7"` for your own stage names and `--stale-days 21` for a longer sales cycle. With no shell, add up the stage totals by hand and apply the same flags.

## What the flags mean

| Flag | What it usually means | What to do |
|---|---|---|
| Stale | Nobody has spoken to the buyer in two weeks | Send the next follow up today, or close it |
| Close date passed | The date was a hope, not a plan | Ask the buyer for their date, or move the deal back a stage |
| No next step | The deal is waiting on nothing | Agree a step with a date, or close it |
| No amount | The scope is not known yet | It belongs in qualified until discovery is done |

## Why deals are lost

| Reason | What it points to |
|---|---|
| No decision | The problem or its cost was never made clear, or the signer was never involved |
| Price | Value or risk was not settled before the number came up |
| Timing | A real constraint. Set a review date |
| Competitor | Find out what they offered and note it |
| No need | A targeting problem. Fix the profile |
| Lost contact | Single threaded. Map the buying group earlier |

## A 30 minute weekly review

| Minutes | What happens |
|---|---|
| 0 to 5 | The numbers. Open pipeline, weighted forecast, coverage, won and lost since last week |
| 5 to 20 | The flagged deals, largest first. One outcome each |
| 20 to 25 | New deals, and whether each belongs in its stage |
| 25 to 30 | The actions, with owners and dates |

## Rules that matter
- A deal with no next step is not a deal.
- A close date moves only when the buyer gives a reason.
- Never change a number to reach the target. The point is to see the gap early.
- Closing a dead deal is a good result. It makes the forecast true.
- The forecast is an estimate for a person to judge, not a promise.

## Output format
1. The stage table and the totals.
2. Coverage in one sentence, and whether it is enough.
3. The flagged deals with one outcome each.
4. The loss pattern, if there is one.
5. The actions for the week as a table. Deal, action, owner, date.

## Related skills
`lead-qualification` (what enters the pipeline), `follow-up-sequence` (stale deals), `sales-call-review` (why deals stall after a call), `price-negotiation` (deals in the last stage), `ideal-customer-profile` (when losses point at targeting).

## Limits
Say that the weighted forecast is rough with few deals, because one large deal moves it a long way. Say that the win rate comes from the closed deals in the file and counts deals, not money. The script reads the file as given and cannot tell whether a stage is honest.
