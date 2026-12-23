---
name: lead-qualification
description: Qualify and score sales leads so time goes to the ones that can buy. Gives each lead a fit score out of 10 with a tier, checks budget, authority, need and timing with BANT, uses MEDDIC for larger deals, applies hard disqualifiers and says what to send at each stage. Use when asked to qualify a lead, score or rank prospects, decide if a lead is worth chasing or who to contact first, set up lead scoring, run BANT or MEDDIC on a deal, or sort an inbound enquiry. Use it even for a short list, because it runs the scoring script on a CSV.
metadata:
  version: 1.0.0
---

# Lead qualification

Selling time is the scarce thing. This skill scores each lead on five checkable points, sorts the list into tiers, removes the leads that should not be contacted and says what to do with the rest.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) for winning agency clients.

## Before you start (restate in five lines)
1. The leads to score, as a list, a CSV or a pasted enquiry.
2. The customer profile and its must haves. With none, run `ideal-customer-profile` first.
3. What is known about each lead. Role, company, any signal, any reply.
4. The usual deal size, which decides between BANT and MEDDIC.
5. The opt out list and any red flags already found.

## The fit score

| Point | How to score it | Max |
|---|---|---|
| Role | Decision maker 3, senior leader in the buying area 2, manager or user 1, anyone else 0 | 3 |
| Company fit | Meets every must have 3, misses one 2, misses two 1, outside the profile 0 | 3 |
| Signal | A signal you saw yourself in the last 90 days 2, an inferred or older one 1, none 0 | 2 |
| Engagement | Replied or asked a question 1, nothing yet 0 | 1 |
| Reach | A verified work address or a direct line 1, a guess or a form only 0 | 1 |

| Score | Tier | What to do |
|---|---|---|
| 8 to 10 | A | A personal message this week, written for them alone |
| 6 to 7 | B | The standard sequence |
| 4 to 5 | C | Nurture with a light touch, look again in a quarter |
| 0 to 3 | D | Do not contact now |

## Leads that are removed whatever the score
- They opted out on any channel.
- The company is outside the profile, such as the wrong country or a service you do not sell.
- No contact route after three honest tries.
- `red-flag-check` said stop.

## Run the score on a list
Put the leads in a CSV with these columns. A sample sits in `assets/sample-leads.csv`.

| Column | Allowed values |
|---|---|
| name, company | Text |
| role_level | decision, senior, manager, other |
| company_fit | 3, 2, 1 or 0 |
| signal | verified, inferred, none |
| engaged, reachable, opted_out | yes or no |
| red_flag | Optional. The word stop removes the lead |

Run the script from this skill's folder. Use `python3` where `python` is not found.

```
python scripts/score_leads.py assets/sample-leads.csv
```

The output for the sample list, as printed.

```
| Rank | Lead | Company | Role | Fit | Signal | Engaged | Reach | Score | Tier | Suggested next step |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Sara | Maple Street Dental | 3 | 3 | 2 | 1 | 1 | 10 | A | Personal message this week |
| 2 | Priya | Fernhill Accounting | 2 | 3 | 2 | 0 | 1 | 8 | A | Personal message this week |
| 3 | Tom | Bluepeak Software | 1 | 3 | 1 | 0 | 1 | 6 | B | Standard sequence |
| 4 | Marco | Oakline Roofing | 3 | 2 | 0 | 0 | 0 | 5 | C | Nurture with a light touch |
| 5 | Jon | Tidewater Physio | 0 | 1 | 1 | 0 | 0 | 2 | D | Do not contact now |

| Removed | Company | Reason |
|---|---|---|
| Ali | Solo Freelance Studio | Outside the customer profile |
| Dana | Kite Logistics | Opted out |
| Lena | Harbour Lane Vets | Red flag check said stop |

5 leads scored. A 2, B 1, C 1, D 1. Removed 3.
Scores are suggestions. A person confirms each row before anyone is contacted.
```

With no shell, score by hand from the two tables and show the sum for each lead.

## BANT for smaller deals
Check these four before you invest real time. Mark each as known, guessed or unknown.

| Letter | Question | Good enough when |
|---|---|---|
| Budget | Can they pay for this | They spend on something similar, or named a range |
| Authority | Is this the person who decides | They sign, or they named who does and will bring them in |
| Need | Is there a real problem today | They described it in their own words, with a cost |
| Timing | Why now | There is a date, an event or a deadline |

## MEDDIC for larger deals
Use it when several people decide or the deal is worth more than about 50,000 a year. Fill every line or write unknown.

| Letter | What to find out |
|---|---|
| Metrics | The number that will prove it worked |
| Economic buyer | The one person who can say yes to the spend |
| Decision criteria | What they will compare options on |
| Decision process | The steps, the people and the dates between now and a signature |
| Identified pain | The problem, in their words, and what it costs |
| Champion | The insider who wants this and will argue for it |

A deal with no known economic buyer or no champion is not ready to forecast.

## What to send at each stage

| Where the lead is | Send |
|---|---|
| No reply yet | One observation and one question. No offer |
| Replied with interest | One sentence on what you do, and one question back |
| Asking how it works | One small step. A 15 minute call, a short audit or a sample |
| Asking about price or dates | A discovery call, then a proposal |

## Rules that matter
- A score is a suggestion. Show the rows, mark guesses as guesses and wait for the person to confirm before anything is sent or moved.
- Leave a cell empty before you invent a value. Say what would fill it.
- Score the company and the role, never personal traits.
- An opt out is final and applies on every channel.
- Tune the points on your own closed deals once you have 20 or more, and write down what you changed.

## Output format
1. The scored table, best first, with the source of each value.
2. The removed leads with the reason.
3. For the top tier, the BANT or MEDDIC lines with known, guessed or unknown.
4. The suggested order of contact and what to send to each.
5. The questions that would settle the guesses.

## Related skills
`ideal-customer-profile` (the must haves), `buying-signals` (the signal point), `red-flag-check` (the stop verdict), `account-mapping` (reaching the decision maker), `discovery-call` (filling BANT and MEDDIC), `pipeline-review` (what happens after).

## Limits
Say that the points are starting values and not a prediction. Say which values were guessed. The script only adds up what is in the file, so a wrong input gives a wrong tier.
