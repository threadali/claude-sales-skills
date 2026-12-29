---
name: pipeline-review
description: Review a sales pipeline and say what to do this week. Reads a deal list, totals the pipeline by stage, weights the forecast, works out coverage against target, flags stale deals, close dates that have passed and deals with no next step, counts why deals were lost and ends with an action for each deal. Use when asked to review the pipeline or a deal list, run a weekly pipeline or forecast meeting, forecast sales for the month or quarter, find stuck or stale deals, work out pipeline coverage, define deal stages, or clean up a CRM export. Use it for any deal list, because it runs the report script on a CSV.
metadata:
  version: 1.0.0
---

# Pipeline review

A pipeline is only useful if it is honest. This skill turns a deal list into the few numbers that matter, tests whether each deal belongs where it sits, compares the list with last week's and ends with one action per deal.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) for winning agency clients.

## Ground rules, never broken
- Never change a number to reach the target. The point is to see the gap early.
- Never invent an amount, a date, a contact or a reason. A blank stays blank and becomes a question.
- A deal with no next step is not a deal. A close date moves only when the buyer gives a reason.
- Closing a dead deal is a good result. It makes the forecast true.
- The scripts point at rows. Read the notes and ask the owner before you call something a fault.
- Work on a copy of the export. The CRM is changed by a person, and no message goes to a buyer from here.
- Ask first before closing a deal as lost, moving a stage, merging duplicates or sharing one seller's numbers with others.
- The forecast is an estimate for a person to judge, not a promise.

## Before you start (restate in five lines)
1. The deal list. A CSV, a CRM export or a pasted table.
2. The period and the target for it.
3. The stages in use and what each one means.
4. How long a sale usually takes.
5. The date of the last review and what was agreed then.

Ask only when the answer changes the work.

| Question | Why it matters | If nobody answers |
|---|---|---|
| What is the target and when does the period end | Coverage means nothing without both | Report the totals and flags, and write "coverage skipped, no target" |
| Do you have last week's list | It shows slipped dates and deals that vanished | Write "movement skipped, no earlier list" and save this one |
| What counts as last contact in your CRM | Automatic updates make dead deals look fresh | Take the field as it is and say so |

## Where the facts come from
1. **The buyer's own emails and calls**, for stage, timing and reasons.
2. **The deal notes.**
3. **The CRM fields.**
4. **What the seller remembers.**

When two disagree, such as a close date of Friday and an email that says "after the board meets", show both with their dates and ask. Do not pick one. Label anything from memory as the seller's view.

## Which review is this

| Case | What changes |
|---|---|
| One seller, fewer than ten open deals | Skip the weighted forecast as a headline. Go through every deal and say which will close |
| Ten or more open deals | Totals first, then flagged deals, then the five largest |
| A team | One table per seller, the same questions for each, no ranking |
| Forecast meeting | Sort into the three groups below, and spend the time on what separates them |
| Clean up of an old list | Sections A and D of the checks first. Expect to close many deals, and get a yes to the list before any change |
| No history yet | Use the default chances and three times coverage as a starting point, and label both |
| Long sales, six months or more | Set stale to 21 or 30 days. Judge by the buyer's acts, not by the days |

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

The chances are defaults. Replace them with your own once you have 20 closed deals. Until then the weighted number is a hint, and the forecast rests on the three groups further down.

## The method
1. **Clean the list.** Every open deal needs an amount, a stage, the date of last contact, a close date and a next step. Go through section A of [deal-checks.md](references/deal-checks.md).
2. **Run the report**, then the honesty checks.
3. **Read the coverage** for all open deals and for the deals that can close in the period.
4. **Look at what moved** since the last list. Slipped dates, steps back and deals that vanished come first.
5. **Test the stages.** Ask what the buyer did to earn each one, with section C.
6. **Go through the deals** in this order. Flagged and large, large and healthy, flagged and small. Use sections D and E.
7. **Give each deal one of three outcomes** from the decision table.
8. **Sort the forecast** into three groups and state it with and without the largest deal.
9. **Read the losses.** Look for a pattern and send it back to `ideal-customer-profile` or `lead-qualification`.
10. **Write the actions for the week.** One per deal, with an owner and a date. Then run the pass criteria.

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

## Check that it is honest
The second script looks for what a clean report hides, and compares two exports.

```
python scripts/pipeline_checks.py assets/sample-deals.csv --today 2026-01-20 --period-end 2026-03-31 --previous assets/sample-deals-last-week.csv
```

The last two tables for the sample list, as printed.

```
| Close date | Deals | Amount |
|---|---|---|
| Inside the period | 5 | 37,000 |
| After the period | 0 | 0 |
| Already passed | 1 | 18,000 |
| No date | 1 | 12,000 |

What moved since the last review

| Deal | Change |
|---|---|
| Maple Street Dental booking rebuild | Forward from proposal to negotiation |
| Fernhill Accounting site and SEO | Close date slipped by 10 days |
| Bluepeak Software content retainer | No change, and no new contact |
| Oakline Roofing local SEO | No change, and no new contact |
| Tidewater Physio new site | No change, and no new contact |
| Kite Logistics lead tracking | New, in qualified, 12,000 |
| Quarry Road Motors ads and pages | Back from discovery to qualified. Amount 5,000 to 0. Close date slipped by 28 days |
| Castle Mews Law SEO | Moved from negotiation to lost |
| Lindholm Interiors shop rebuild | Gone from the list. It was in discovery, 10,000 |
```

It also lists next steps with no date, month end close dates, likely duplicates, early deals that claim to close soon and any deal that holds 30 percent or more of the total. For your own stages pass the names in order, such as `--stages "new,demo,quote"`.

## Read the coverage
Coverage is the open pipeline divided by what is still to win. The coverage you need is one divided by your win rate. Do the sum twice, because the second answer is the honest one.

| Step | All open deals | Deals that can close in the period |
|---|---|---|
| Still to win | 41,500 | 41,500 |
| Open pipeline | 67,000 | 37,000 |
| Coverage | 1.6 times | 0.9 times |
| Needed at a 40 percent win rate | 2.5 times | 2.5 times |
| Pipeline still to find | 36,750 | 66,750 |

The last row is what is still to win divided by the win rate, less the pipeline you have. Below one, the target cannot be met even if every dated deal is won.

| What you see | What to say and do |
|---|---|
| Coverage enough on both sums | Work the deals. Keep prospecting time as it is |
| Enough on all deals, short in the period | A timing gap. Ask which later deals have a real reason to move, and do not pull dates forward to fill it |
| Short on both, and a sale is shorter than the time left | Work out the new deals needed. The gap divided by the usual deal size and by the win rate |
| Short on both, and a sale takes longer than the time left | Say now that the target will be missed, and by about how much. Build for the next period |
| Coverage very high and the win rate falling | The list is full of dead deals. Clean up before you add more |

## One outcome per deal

| Outcome | When | What you write |
|---|---|---|
| Advance | The stage is earned, the signer is known and the buyer agreed to a step | The step, the day and the owner |
| Check | One thing is missing, such as the signer, the cost, a date or a reason to act | The question, who will be asked and by when |
| Move back | The buyer never did what the stage requires | The stage it earned, and what would move it forward |
| Close for now | They gave a real date outside the period | The wake up date. It leaves the open total |
| Close as lost | No reply after the last follow up, a clear no, or two slipped dates and no reason | The reason, and whether the buyer said it or you guess it |

A deal that has had "check" twice with no answer is closed the third time.

## Sort the forecast

| Group | A deal belongs here when | Count it as |
|---|---|---|
| Will close | Signer spoken to, plan agreed, their own steps listed with days, date inside the period | The full amount |
| Could close | One of those is missing and there is time to settle it | Named one by one, never as a total alone |
| Will not close in this period | Two or more are missing, or the date is outside | Zero for now |

State the forecast as a range. The low end is won plus "will close". The high end adds "could close". If the weighted number falls outside that range, find the deal that explains it. Then say what the range becomes without the largest deal.

## What the flags mean

| Flag | What it usually means | What to do |
|---|---|---|
| Stale | Nobody has spoken to the buyer in two weeks | Send the next follow up today, or close it |
| Close date passed | The date was a hope, not a plan | Ask the buyer for their date, or move the deal back a stage |
| No next step | The deal is waiting on nothing | Agree a step with a date, or close it |
| No amount | The scope is not known yet | It belongs in qualified until discovery is done |
| Next step has no date | A reminder, not an agreement | Offer the buyer two times |
| Slipped date | Something on their side is unknown to you | Ask what changed. A second slip takes it out of the period |
| Gone from the list | Deleted without an outcome | Restore it as lost, with the reason |

## Why deals are lost

| Reason | What it points to |
|---|---|
| No decision | The problem or its cost was never made clear, or the signer was never involved |
| Price | Value or risk was not settled before the number came up |
| Timing | A real constraint. Set a review date |
| Competitor | Find out what they offered and note it |
| No need | A targeting problem. Fix the profile |
| Lost contact | Single threaded. Map the buying group earlier |

One loss is an event. A reason that keeps coming back, in the buyers' own words, is worth a change.

## How to fix, smallest first
**In the meeting**
1. Turn every undated next step into a day and a name.
2. Fill the amount from the last call, or move the deal back.
3. Clear any close date nobody can explain. An empty date is more honest than a wrong one.

**This week**
4. Send the question that settles a "check" deal. Ask one thing, with an easy way to say no.
5. Ask for the signer on every proposal that has none.
6. Send a last note to each silent deal, then close it on the date you gave yourself. `follow-up-sequence` drafts it.

```
Hi Priya,

The retainer proposal has been with you since December and I do not want to
keep asking. Is it still something you want to do this quarter, or shall I
close it on my side? Either answer is fine.

Maya
```

**This month**
7. Replace the default chances with your own history.
8. Write what each stage requires on one page, and use it in the next review.
9. Save every export with its date so movement can be measured.

**Needs approval**
10. Closing a batch of deals, merging rows, changing the stages themselves or lowering the target.

## A 30 minute weekly review

| Minutes | What happens |
|---|---|
| 0 to 5 | The numbers. Open pipeline, weighted forecast, coverage, won and lost since last week |
| 5 to 20 | The flagged deals, largest first. One outcome each |
| 20 to 25 | New deals, and whether each belongs in its stage |
| 25 to 30 | The actions, with owners and dates |

Send the report the day before, so the meeting is about decisions. Three minutes a deal is plenty. Park anything longer.

## Worked example
Two deals from the sample list, taken through the checks.

- **Bluepeak Software, 18,000, proposal.** Row 4. No contact for 33 days, close date passed on 2026-01-10, no next step, no change since the last list. The stage is not earned (C3), because nobody can say who read the proposal. Outcome, check. Send the note above, and close it as no decision if there is no answer by the date set. It leaves the forecast today.
- **Maple Street Dental, 9,000, negotiation.** Row 2. It moved forward after a decision call, has a contract review on 22 January and closes on 30 January. Outcome, advance. It still gets two questions. Who signs, and what has to happen on their side after the review.

The forecast. Won is 18,500. Only Maple Street is in "will close", so the low end is 27,500. Fernhill, 14,000, and Oakline, 6,000, could close, so the high end is 47,500. The target is 60,000. Say so in January, while there is time to find new deals.

## Illustration
Imagine a five person firm whose list holds one deal with a very large car maker at 200,000 and nine local deals at 8,000 each. The firm, the deals and the figures are made up.

- The open total is 272,000, and the large deal is 74 percent of it. At a 40 percent chance it adds 80,000 to the weighted forecast, more than all the others together.
- It will bring 200,000 or nothing, so 80,000 is the one result that cannot happen.
- Report the nine deals as the forecast. Report the large one on its own line, with its next step and the people met so far. Large buyers have more people and more steps, so test E1, E2 and E6 first.

## Pass criteria
- [ ] The report total matches the total in the CRM, or the difference is explained.
- [ ] Coverage is given for all open deals and for the period, or marked as skipped with the reason.
- [ ] Every flagged deal and the five largest have one outcome, an owner and a date.
- [ ] No deal is in proposal or beyond without a named signer, or it is listed as moved back.
- [ ] The forecast is a range, and it is also shown without the largest deal.
- [ ] Every loss has a reason, marked as said by the buyer or guessed.
- [ ] Deals that vanished since the last list are accounted for.
- [ ] Every proposed change to the CRM is on a list waiting for a yes.

Once the changes are approved and made, export again, rerun both scripts and check that only deals with a dated question are still flagged.

## Output format
The totals, the deal list and the actions are tables. The rest is short bullets.

1. **Summary.** Three lines. The forecast range against the target, whether coverage is enough and the biggest risk.
2. The stage table and the totals.
3. Coverage, both ways, in two sentences.
4. What moved since the last review.
5. The flagged deals with one outcome each and the fact behind it.
6. The loss pattern, if there is one.
7. The actions for the week as a table. Deal, action, owner, date, amount at stake.
8. Proposed CRM changes, waiting for approval.
9. **Still open.** Questions for the sellers and any source that was skipped.

For an owner or a board, send only the summary, the range and the three largest risks.

## Related skills
`lead-qualification` (what enters the pipeline), `follow-up-sequence` (stale deals, from the actions table), `sales-call-review` (why deals stall after a call), `price-negotiation` (deals in the last stage), `account-mapping` (deals with one contact), `ideal-customer-profile` (when losses point at targeting).

## Limits
Say that the weighted forecast is rough with few deals, because one large deal moves it a long way. Say that the win rate comes from the closed deals in the file and counts deals, not money. The scripts read the file as given and cannot tell whether a stage is honest.
