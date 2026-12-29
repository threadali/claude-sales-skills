---
name: ideal-customer-profile
description: Define the ideal customer profile for B2B sales so outreach goes only to companies that can buy. Builds the ICP from your best and worst customers with must haves, hard exclusions, buying triggers, the buyer roles and a one line targeting statement. Use when asked to define an ICP or an ideal customer profile, decide who to target or which niche to sell to, write a buyer persona for outbound, narrow targeting because replies are poor, or before building a prospect list.
metadata:
  version: 1.0.0
---

# Ideal customer profile

Good outreach to the wrong list still fails. An ideal customer profile is a short, checkable description of the companies that buy, stay and are worth the most to you. This skill builds it from evidence and says who to leave out.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) for winning agency clients.

## Ground rules, never broken
- The profile rests on customers and deals that existed. Never invent one to fill a gap.
- Target by company and role. Never define a profile by age, gender, ethnicity, religion, health or any other personal trait.
- Must haves are facts about the company, not opinions. "Has more than one location" works. "Values quality" does not.
- A profile that fits everyone is not a profile. If nobody is excluded, start again.
- Customer names and figures stay in your own files. The card itself holds none of them.
- The card is a suggestion until the person confirms it. Nobody is contacted or dropped because of it before that.
- Ask first before a current customer is told they no longer fit.

## Before you start (restate in five lines)
1. What you sell, the usual deal size and how long a sale takes.
2. Your customers so far. The best five and the worst five, or the conversations that went furthest when there are no customers yet.
3. Where you can deliver. Countries, languages, time zones and any sector you cannot serve.
4. How many new customers a month you can take on.
5. What data is on hand. A CRM export, invoices, a spreadsheet or memory.

Ask only when the answer changes the profile, in one message, after a first card is drafted with the answers in the last column. The other skills read the card and do not ask again.

| Question | Why it matters | If nobody answers |
|---|---|---|
| Which customers would you take again tomorrow | It finds the best third faster than any export | Rank by value and length of stay, and say so |
| Which one would you refuse if they came back | It gives the exclusions | Use late payment and early exit |
| Is this for the offer you sell now or a new one | Old customers may say little about a new offer | Assume the present one |

## Where the facts come from
1. **Invoices and payments**, for value, length and lateness.
2. **The CRM**, for lost deals and reasons.
3. **The people who did the work**, for effort and trouble.
4. **The customers themselves**, for what happened before they bought.
5. **Memory**, marked "from memory".

When the invoices and the memory disagree about who was good, show both. The favourite customer is often not the profitable one, and that talk belongs to the owner. Write "skipped, no export" for a source you did not have.

## What do you have to go on

| Case | Do this | Call the result |
|---|---|---|
| Ten or more customers | The whole method, with the script | A profile |
| Two to nine customers | The whole method. Add lost deals and long talks | A hypothesis |
| No customers yet | Ten short talks with people who have the problem, and who your nearest rivals serve | A guess to test on 50 companies |
| Customers in two clear groups | One card for each group, then choose one to start with | Two hypotheses, or two profiles |
| Replies are poor today | Compare who answered with who did not, before you touch the wording | A corrected profile |
| You want to go up in size | Look at your largest good customer and what was different | A second card. Keep the first one alive |

## The method
1. **List the evidence.** Every closed customer with deal value, how long they stayed, how hard they were to serve and whether they referred anyone. With fewer than five customers, use the deals that got furthest and label the result a hypothesis.
2. **Mark the best third and the worst third.** Best means good margin, low effort and a long stay. Worst means discounts, scope fights, slow payment or an early exit.
3. **Find what the best share and the worst lack.** Look at three kinds of trait.
   - Company traits. Sector, size, location, business model and tools in use.
   - Situation traits. What had just happened when they bought.
   - People traits. Who signed, who pushed for it and who slowed it down.
4. **Sort the traits** into must haves, nice to haves and hard exclusions. Keep as many must haves as the evidence supports, usually three to five, and make sure each one can be checked from public information in under five minutes.
5. **Name the buying group.** The person who signs, the person who feels the problem, the people who use the result and the person who can block it.
6. **Name the triggers.** The events that make this kind of company buy now. Hand them to `buying-signals`.
7. **Check the size.** Estimate how many companies fit. The table below says what the count means.
8. **Write the targeting line.** "We help (company type) who (situation) to (result). We do not take (exclusion)."
9. **Test it backwards.** Score the last ten won and ten lost deals against the must haves. A useful profile gives the wins clearly higher scores. If it does not, change the must haves.
10. **Test it forwards.** Take twenty companies nobody chose, check each must have and time yourself. This shows whether the profile can be used.
11. **Go through the checks** in [profile-checks.md](references/profile-checks.md), forty six lines, and mark the guesses.

## Turning a feeling into a must have

| What people say | What you can check |
|---|---|
| "They get it" | Someone there already does this job, by title on the team page |
| "They have money" | They pay for something similar now. Adverts, a tool, a supplier |
| "They are growing" | Two or more open roles, or a new place this year |
| "They are well organised" | One named person for the area you serve |
| "They are a good size" | A band. 10 to 80 staff, 2 to 10 locations |
| "They are nice to work with" | You cannot check it from outside. Keep it for `red-flag-check` |

Where does a trait belong?

| It is true of | Put it in |
|---|---|
| Nearly all of the best and few of the worst | Must have |
| Many of the best and some of the worst | Nice to have |
| Nearly all of both | Leave it out. It describes your market |
| Few of the best and many of the worst | Hard exclusion |
| One customer only | A note, until you see it again |

## Test it with the script
Put past customers in a CSV. The columns are customer, group and one for each trait. Group is best or worst, or won or lost. A trait is yes, no or empty. Run it from this skill's folder. Use `python3` where `python` is not found.

```
python scripts/test_profile.py assets/sample-customers.csv
```

The output for the sample, as printed.

```
| Trait | Good customers | Bad customers | Gap | Reading |
|---|---|---|---|---|
| more than one location | 4 of 4 | 0 of 3 | +100 points | Separates them |
| booking missing or broken | 4 of 4 | 2 of 3 | +33 points | Leans the right way |
| runs ads or has marketing | 4 of 4 | 0 of 3 | +100 points | Separates them |
| over 5 years old | 3 of 4 | 2 of 3 | +8 points | Tells you little |

| Customer | Group | Traits met | Not known |
|---|---|---|---|
| Maple Street Dental | best | 4 of 4 |  |
| Harbour Lane Vets | best | 3 of 4 |  |
| Tidewater Physio | best | 4 of 4 |  |
| Fernhill Clinic | best | 4 of 4 |  |
| Oakline Practice | worst | 2 of 4 |  |
| Quarry Road Dental | worst | 1 of 4 |  |
| Birch Lane Clinic | worst | 1 of 4 |  |

4 good, 3 bad, 0 left out.
That is a small sample, so one customer can change a reading. Treat it as a hint.
```

The lines between the readings are starting values. A gap of 50 points or more reads as separates, 20 or more as leans, and minus 20 or less as the wrong way. With enough customers of your own, set them where they fit.

What to do with each reading.

| Reading | Ask yourself |
|---|---|
| Separates them | Why would this make them a better customer? With no answer, distrust it |
| Leans the right way | Keep it if you need it to do the work, as with the broken booking page here |
| Tells you little | Drop it from the card |
| Points the wrong way | Look closer. It may be an exclusion in disguise |
| Not enough known | Look it up for the old customers, an hour at most |

The age of the company falls out. Before the test it may have looked like a sensible thing to ask for. With no shell, count the same table by hand.

## What the size of the market tells you

| Companies that fit | What it means | What to do |
|---|---|---|
| Under 200 | Too narrow for outbound alone | Loosen one must have, or sell account by account with deep research |
| 200 to 20,000 | Workable | Build lists in batches of 50 and learn between batches |
| Over 20,000 | Too broad for a specific message | Add a must have, or split into segments with one message each |

These numbers are starting points. Replace them with your own once you have sent to a few hundred accounts.

A quick way to count. Take one place you know, such as one city. Count the companies of that type in a directory or on a map. Check twenty of them at random against the must haves. If seven of twenty pass and the city has 120, about 42 fit. Multiply by the number of similar places, and write the sum beside the result so that others can argue with it.

## The profile card

| Field | What goes in |
|---|---|
| Company type | Sector and business model in plain words |
| Size | Staff, locations or revenue band, whichever you can check |
| Place | Countries, regions or cities you serve |
| Must haves | The traits that decide, each with where to check it |
| Nice to haves | Traits that raise priority but are not required |
| Hard exclusions | Who you do not take, and why |
| Buying group | Signer, champion, users, likely blocker |
| Triggers | Events that mean now |
| Proof you can show | The result, case or sample that fits this group |
| Targeting line | The one sentence from step 8 |

## Five questions for a good customer
Ten minutes on the phone with three of them is worth more than a workshop.

1. "What was going on in the month before you called us?"
2. "What had you tried, and why was it not enough?"
3. "Who had to agree, and who was against it?"
4. "What nearly stopped you?"
5. "Who else do you know with the same problem?"

Write down their words. The first answer is your trigger, the third your buying group and the fourth goes to `objection-handling`.

## How to repair a profile, smallest first
**Minutes**
1. Cut each word nobody can check.
2. Add the two exclusions that everyone in the team knows and nobody wrote down.
3. Rewrite the line so that a friend could name a company that fits.

**An hour**
4. Run the backward test and drop what tells you little.
5. Check twenty companies at random and see how many pass.

**A week**
6. Talk to three good customers and two who left.
7. Send to 50 companies that meet every must have and read the answers, before you widen it.

**Needs approval**
8. Dropping a segment that brings money today. Show the owner what it earns and costs first.

## Output format
1. **The targeting line**, and one sentence on how sure it is.
2. The profile card, filled in, with a source or "from memory" next to each trait.
3. The top three triggers, ranked.
4. The exclusions, with the customer or deal that taught each one.
5. The backward test as a small table of won and lost deals with their scores.
6. The size of the market, with the sum.
7. **Still open.** What is a guess, and how to check it.

## Worked example
A two person studio that builds websites for clinics gave this evidence. Eleven customers. The best four were dental groups with two or more locations. The worst three were solo practitioners who paid late. The studio and its customers are made up for this example.

| Field | Result |
|---|---|
| Company type | Private dental groups |
| Size | 2 to 10 locations, 10 to 80 staff |
| Place | Texas, English speaking |
| Must haves | More than one location (clinic site). Online booking missing or broken (test it). Runs ads or has a marketing person (ad library, team page) |
| Hard exclusions | Solo practitioners. Clinics inside a corporate chain that buys centrally |
| Buying group | Owner dentist signs, practice manager champions, front desk uses it |
| Triggers | A new location opening, a marketing coordinator role posted, a run of reviews about booking |
| Targeting line | We help dental groups with two or more clinics who lose bookings online to fill the diary. We do not take solo practices. |

Backward test. All four best customers met three of three must haves. The three worst met one or none.

What a quick pass would have missed. The worst three were not bad because they were small. They paid late because the dentist did the accounts at night. "Someone other than the dentist runs the office" may be the real must have, and the practice manager on the team page shows it. With seven customers in the test, that goes under "still open" and gets checked on the next ten calls.

## Illustration
Picture a toy maker that prints an age on the front of every box. The number does two jobs. It tells the right buyer "this is for you" and the wrong one "not yet", before anyone opens the box.

A profile should do the same. "For dental groups with two to ten clinics" lets a solo dentist see that it is not for them, and saves both of you a call. If your line has no number and no "not for", nobody can tell.

## Pass criteria
- [ ] The evidence lists all customers for this offer, with the best and the worst third marked.
- [ ] Each must have is a fact with a place to check it in under five minutes.
- [ ] Somebody is excluded, and each exclusion names the case that taught it.
- [ ] Every trait has a source or "from memory".
- [ ] The backward test was run, and the wins score clearly higher.
- [ ] Twenty companies nobody chose were tried, and the time was noted.
- [ ] The market was counted, with the sum shown.
- [ ] No trait is about a person's private life or origin.
- [ ] There is a date to look at it again.

## Related skills
`prospect-list-building` (find the companies that fit), `buying-signals` (spot the triggers), `lead-qualification` (score each lead against the card), `account-mapping` (the buying group inside one account).

## Limits
Say how many customers the profile rests on. Under ten is a hypothesis, not a finding. Say which traits came from data and which from memory, and that the market size is an estimate.
