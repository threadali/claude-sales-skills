---
name: lead-qualification
description: Qualify and rank sales leads so time goes to the ones that can buy. Gives each lead a verdict in words with its reason, checks budget, authority, need and timing with BANT, uses MEDDIC for larger deals, applies hard disqualifiers and says what to send at each stage. Use when asked to qualify a lead, score or rank prospects, decide if a lead is worth chasing or who to contact first, set up lead scoring, run BANT or MEDDIC on a deal, or sort an inbound enquiry. Use it even for a short list, because it runs a sorting script on a CSV.
metadata:
  version: 1.0.0
---

# Lead qualification

Selling time is the scarce thing. This skill reads each lead on five checkable points, says which to write to first, removes the leads that should not be contacted and says what to do with the rest.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) for winning agency clients.

## Ground rules, never broken
- The verdict is in words with the fact that decided it. The script's score and tier are a hint. Mark guesses as guesses. Nothing is sent or moved without a yes.
- Leave a cell empty before you invent a value. Say what would fill it.
- Judge the company and the role, never personal traits.
- An opt out is final and applies on every channel.
- No verdict overrides a removal rule. A perfect lead who opted out is still out.
- No lead is deleted by this skill. It proposes, and the person confirms.
- Tell people the truth when they do not qualify. Never keep someone waiting to fill a pipeline.

## Before you start (restate in five lines)
1. The leads to qualify, as a list, a CSV or a pasted enquiry.
2. The customer profile and its must haves. With none, run `ideal-customer-profile` first.
3. What is known about each lead. Role, company, any signal, any reply.
4. The usual deal size, which decides between BANT and MEDDIC.
5. The opt out list and any red flags already found.

Ask only when the answer changes the order.

| Question | Why it matters | If nobody answers |
|---|---|---|
| What are the three to five must haves | Company fit is the first thing to settle | Take them from the best customers named in the chat, and mark the fit column as a guess |
| How many leads can you write to by hand this week | It decides where "write first" stops in practice | Suggest the top five and say why |
| Did any of them come to you first | They go ahead of the list | Look for forms and replies in what was supplied |

## Where the facts come from
1. **What the lead said or wrote**, with the date.
2. **Their company's own pages, job ads and the public register**, with a link.
3. **Your CRM and mailbox**, for past contact and opt outs.
4. **Data tools and enrichment**, marked inferred until a page backs them up.

When two disagree, such as a tool that says 200 staff and a team page with 30 faces, keep the page, note the other and lower the confidence. If it changes a must have, ask.

## Which job is this

| Case | Do this | Leave out |
|---|---|---|
| A cold list | Remove, read, sort. BANT is mostly unknown, and that is normal | MEDDIC |
| One inbound enquiry | Answer the same day. BANT from their words, then the two missing questions | The rank table |
| After a discovery call | BANT or MEDDIC from the notes, each line with a quote | Signal and reach. You are already talking |
| A large deal | MEDDIC, one line per letter, then the gaps in order | The five points, which were made for lists |
| Setting up scoring for a team | The five points, five leads judged together, then a trial month | Changing the points before there are results |
| Old leads | Check the person and the signal again before any verdict | Last year's verdict |

## The method
1. **Remove first.** Opt outs, exclusions, stop verdicts, customers and rivals. Do not judge what you will not contact.
2. **Merge doubles** by company domain.
3. **Fill the five points** for each lead. Note the source where a value decides the verdict, and mark the guesses.
4. **Run the script** on a long list for a first sort.
5. **Read the top and the edge.** Every lead you would write to first, and every one that a single fact would move up.
6. **Go through the checks** in [qualification-checks.md](references/qualification-checks.md). Sections A, B and G for a list, C to F for a deal.
7. **Find the cheapest fact.** For each lead at the edge, name the one look up that could move it, such as opening the careers page.
8. **Fill BANT or MEDDIC** for the leads to write to first and for anyone you are talking to.
9. **Set the order of contact** and what to send.
10. **Hand over the list** in the order you chose, with the guesses at the top. Ask for one yes to the list, not one for each row. Every message still gets its own approval before it is sent.

## The five points

| Point | Strong | Partly | Weak or none |
|---|---|---|---|
| Role | Decision maker | Senior leader in the buying area | Manager, user or anyone else |
| Company fit | Meets every must have | Misses one | Misses two, or outside the profile |
| Signal | Seen yourself in the last 90 days | Inferred or older | None |
| Engagement | Replied or asked a question | | Nothing yet |
| Reach | A verified work address or a direct line | | A guess or a form only |

Common judgement calls.

| You find | Read it as |
|---|---|
| The owner of a three person firm | Role strong. They decide |
| A consultant who chooses suppliers for the company | Role partly, with the person who signs in the notes |
| A must have you could not check | Count it as missed for now and list it as a question |
| A job ad that is closed but recent | Signal partly. The need may have been filled |
| A signal a data tool reports, with no page behind it | Signal partly |
| A reply with "send me a price" | Engagement strong, and move it to the discovery stage |
| A mobile number on a public company page | Reach strong. Check the calling rules first with `cold-outreach-compliance` |
| A LinkedIn profile and no address | Reach weak. You can still use `linkedin-outreach` |

| Verdict | When | What to do |
|---|---|---|
| Write first | They decide or lead the buying area, the company fits, and something seen gives a reason to write now | A personal message this week, written for them alone |
| Standard sequence | The company fits, and the role or the reason to write is thin | The standard sequence |
| Nurture | One or two things fit and nothing says now | A light touch, look again in a quarter |
| Not now | Neither the company nor the role fits | Do not contact now |

## Leads that are removed whatever the verdict
- They opted out on any channel.
- The company is outside the profile, such as the wrong country or a service you do not sell.
- No contact route after three honest tries.
- `red-flag-check` said stop.

## Run the script on a list
Put the leads in a CSV with these columns. A sample sits in `assets/sample-leads.csv`.

| Column | Allowed values |
|---|---|
| name, company | Text |
| role_level | decision, senior, manager, other |
| company_fit | 3 meets every must have, 2 misses one, 1 misses two, 0 outside |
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
| Sam | Solo Freelance Studio | Outside the customer profile |
| Dana | Kite Logistics | Opted out |
| Lena | Harbour Lane Vets | Red flag check said stop |

5 leads scored. A 2, B 1, C 1, D 1. Removed 3.
Scores are suggestions. A person confirms each row before anyone is contacted.
```

Tiers A to D stand for the four verdicts, as a first sort only. With no shell, give the verdicts straight from the tables above.

Read the result before you act on it. Marco is the case to look at. He decides, the company nearly fits and he sits in tier C only because nobody has found a signal or an address. Ten minutes on his site could move him to the top. Tom's place is sound, and no amount of research will turn a manager into the signer, so ask him who else is involved.

| Pattern in the table | Likely cause | First move |
|---|---|---|
| Most rows have signal 0 | Nobody looked | Run `buying-signals` on the best fits only |
| Most rows have fit 1 or 2 | The list was built on a loose profile | Back to `prospect-list-building` |
| Strong leads, no replies | The message, or a must have that does not matter | Read ten sent emails, then test the profile on won deals |
| Weak leads that keep buying | A point is wrong | Look at what those buyers share |
| Everyone is "write first" | The readings are generous | Judge five again with the links open |

## BANT for smaller deals
Check these four before you invest real time. Mark each as known, guessed or unknown. Known means they said it or you can point to it.

| Letter | Question | Good enough when |
|---|---|---|
| Budget | Can they pay for this | They spend on something similar, or named a range |
| Authority | Is this the person who decides | They sign, or they named who does and will bring them in |
| Need | Is there a real problem today | They described it in their own words, with a cost |
| Timing | Why now | There is a date, an event or a deadline |

Questions that get there without sounding like a form.

| Letter | Ask | Not |
|---|---|---|
| Budget | "Projects like this usually land between 6,000 and 12,000. How does that sit with you?" Use your own range | "What is your budget?" |
| Authority | "Who else will want to see this before it goes ahead?" | "Are you the decision maker?" |
| Need | "What made you write today and not last month?" | "What are your pain points?" |
| Timing | "What has to be true by then?" | "When do you want to buy?" |

| BANT picture | Do this |
|---|---|
| All four known | Move to a proposal with `sales-proposal` |
| Need known, budget unknown | Give a range now, before more work |
| Need and budget known, authority unknown | Next call includes the signer |
| Need known, no timing | Offer a small first step, or agree a date to look again |
| Budget and timing, weak need | Slow down. They may be collecting quotes |
| Need unknown | Not a deal yet. One more question or a kind close |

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

Write each line as a fact, a source and the next step.

```
Metrics            Known. 34 lost bookings a week, her count, call on 12 May
Economic buyer     Known, not met. Jon Reed. Sara to bring him on Thursday
Decision criteria  Guessed. Ease for the front desk. Ask Sara to rank three
Decision process   Unknown. Ask how the phone system was approved
Identified pain    Known. "Hardly anyone finishes it"
Champion           Likely. Sara sent the form data the same day, unasked
```

Work on the gap that could end the deal, not on the easiest one. That is usually the economic buyer first, then the process.

## What to send at each stage

| Where the lead is | Send |
|---|---|
| No reply yet | One observation and one question. No offer |
| Replied with interest | One sentence on what you do, and one question back |
| Asking how it works | One small step. A 15 minute call, a short audit or a sample |
| Asking about price or dates | A discovery call, then a proposal |

A lead who does not qualify still gets an answer. "Thank you for the detail. I do not think we are the right size for this, because our smallest project is larger than what you describe. If that changes, write to me." No list of their faults, and no invented reason.

## Tuning the points
Tune the points on your own closed deals once you have 20 or more, and write down what you changed.

1. Judge the closed deals as they looked on the first day, not with what you know now.
2. Put won and lost side by side, point by point.
3. A point that looks the same in both groups is not helping. Weigh it less or replace it.
4. Change one thing, run the old deals again and keep the change only if the won ones move up.
5. Save the old table with its date, so last quarter's verdicts can still be read.

## Worked example
An enquiry through the website, from a made up company. "Hi, I run operations at Bluepeak. We lose track of customer requests between email and chat. Our support lead leaves in June. What do you charge? Tom."

| Letter | State | From |
|---|---|---|
| Budget | Unknown | He asks the price, which shows interest and not money |
| Authority | Guessed | "I run operations". He may decide, or may recommend |
| Need | Known | "We lose track of customer requests between email and chat". No cost yet |
| Timing | Known | The support lead leaves in June |

The reply answers his question first. "Most teams your size pay between X and Y a month, depending on the number of people. Before I narrow that, how many requests go missing in a normal week, and who else will want a say before June?" The seller fills in X and Y. They are never made up.

## Illustration
Imagine qualifying Brightreel, a made up streaming company with thousands of staff that makes its own series, as a lead for a small video studio.

- The name is exciting, and a famous name counts for nothing. If the must haves are "under 200 staff" and "no team of its own", company fit is weak at best.
- A press article about a new series is not a signal for this studio. Nothing in it says they need a supplier.
- The person found is a manager in another department, so role is weak.
- The verdict is not now. The honest advice is to spend the week on ten local companies that meet the profile.

## Pass criteria
- [ ] Removals were made first and each has a reason.
- [ ] Every value that decides a verdict has a source, and guesses are marked.
- [ ] Every lead marked write first and every one at the edge was read, not only sorted.
- [ ] No verdict uses a personal trait, an open or a famous name.
- [ ] BANT or MEDDIC lines say known, guessed or unknown, and each known has a quote or a link.
- [ ] Each lead marked write first has a next step and an owner.
- [ ] The number marked write first can be written to by hand this week.
- [ ] Inbound enquiries are at the top and get an answer today.

Then pick two rows at random and check them against their links. If one is wrong, check the whole column.

## Output format
1. **The short version.** How many leads, how many worth writing to and the first three names with the reason for each.
2. The table in the order you would contact them, with the five points in words, the verdict and its reason.
3. The removed leads with the reason.
4. For the leads to write to first, the BANT or MEDDIC lines with known, guessed or unknown.
5. The suggested order of contact and what to send to each.
6. **Still open.** The questions that would settle the guesses, and the sources that were skipped.

The verdicts stay a table. For one enquiry, give the four BANT lines, the verdict and the reply, and skip the rest.

## Related skills
`ideal-customer-profile` (the must haves), `buying-signals` (the signal point), `red-flag-check` (the stop verdict), `account-mapping` (reaching the decision maker), `discovery-call` (filling BANT and MEDDIC), `pipeline-review` (what happens after).

## Limits
Say that a verdict is a judgement and not a prediction. Say which values were guessed. The script only adds up what is in the file, so a wrong input gives a wrong tier.
