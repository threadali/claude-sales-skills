---
name: outbound-cadence
description: Plan a multichannel outbound sequence across email, LinkedIn and phone for one segment. Sets the touches, the channel and angle of each, the gaps in working days, the stop rules, the daily volume and the numbers to watch, and prints the send dates. Use when asked to build an outbound sequence or a sales cadence, plan a prospecting or outreach campaign, decide how many touches to send or how long to wait between them, combine email with LinkedIn and calls, or work out why a campaign gets few replies. Use it even for a simple plan, because it runs the date script.
metadata:
  version: 1.0.0
---

# Outbound cadence

One email is not a campaign and twelve is harassment. This skill plans a short sequence across three channels, where every touch has a job, and it sets the rules for when to stop.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) for winning agency clients.

## Ground rules, never broken
- Every touch is drafted, then approved and sent by a person. Nothing goes out on its own.
- A reply or an opt out stops every later touch, on every channel.
- Seven touches is the ceiling, whatever the results.
- No new sequence to someone who finished one in the last 90 days.
- Never run a second sender at the same company without a plan from `account-mapping`.
- LinkedIn steps are done by hand. See the warning in `linkedin-outreach`.
- Volume goes up only while replies stay healthy and complaints stay near zero.
- Never invent a result or a rate to make a plan look good. Say "no numbers yet".
- Ask first before raising the volume, adding a sender or writing in a new country.

## Before you start (restate in five lines)
1. The segment and how many accounts are in this batch.
2. The channels you can use. Email, LinkedIn by hand, phone.
3. The countries, because the rules differ. See `cold-outreach-compliance`.
4. How many new people one sender can handle a day. Default to 15.
5. The start date and any days off.

Ask only when the answer changes the plan.

| Question | Why it matters | If nobody answers |
|---|---|---|
| How many hours a day does one person have for this | It sets the number of new people, more than the list does | Take an hour and a half, and show what fits |
| Which channel did your last customers answer on | It decides which touches stay | The standard cadence |
| Is the mailbox new or in daily use | A new one must start slower | Assume daily use, and list it as a check |

## Where the facts come from
1. **Your own log and mailbox**, for what was sent and what came back.
2. **The list**, for countries, routes and signals.
3. **The calendar of the readers' country**, for holidays.
4. **The regulator and the platform**, for what each channel allows. See `cold-outreach-compliance`.

Rates from other people's campaigns are not a fact about yours. When the tool and the mailbox show different numbers of replies, count the mailbox by hand.

## Which plan fits

| Case | Plan |
|---|---|
| Email, LinkedIn and phone, business buyers | The standard cadence |
| Owners of local firms | Drop touch 5. The call may move up to working day 4 |
| Email and phone only | Emails on days 1, 6 and 11, calls on days 4 and 9 |
| Email only | Days 1, 6 and 11. Three and no more |
| A country where cold email needs consent | No email. An introduction, a call or LinkedIn, each after a look at the rules |
| Ten large accounts | By hand, account by account, several people. Plan it with `account-mapping` |
| People who met you or asked for something | Not this skill. Use `follow-up-sequence` |
| An old list that had a sequence before | At least 90 days later, with a new reason and three touches at the most |

## The standard cadence

| Touch | Working day | Channel | Job |
|---|---|---|---|
| 1 | 1 | Email | First email. One observation and one question |
| 2 | 3 | LinkedIn | Connection note. No pitch and no link |
| 3 | 6 | Email | Second email in the same thread. A new angle |
| 4 | 8 | Phone | One call. One voicemail under 20 seconds |
| 5 | 9 | LinkedIn | Short message if they connected. Skip if not |
| 6 | 11 | Email | Third email. Close the loop and leave the door open |

Six touches over eleven working days. Seven touches across all channels is the ceiling. For a small local business, drop touch 5. For a channel you cannot use, remove its rows and keep the email gaps of five working days.

## Print the dates
Run the script from this skill's folder. Use `python3` where `python` is not found. `--skip` takes public holidays or days off.

```
python scripts/plan_dates.py --start 2026-01-12 --skip 2026-01-19
```

The output, as printed.

```
| Touch | Working day | Date | Weekday | Channel | What goes out | Note |
|---|---|---|---|---|---|---|
| 1 | 1 | 2026-01-12 | Monday | Email | First email. One observation and one question | Monday send. Tuesday to Thursday often does better |
| 2 | 3 | 2026-01-14 | Wednesday | LinkedIn | Connection note. No pitch and no link |  |
| 3 | 6 | 2026-01-20 | Tuesday | Email | Second email in the same thread. A new angle |  |
| 4 | 8 | 2026-01-22 | Thursday | Phone | One call. One voicemail under 20 seconds |  |
| 5 | 9 | 2026-01-23 | Friday | LinkedIn | Short message if they connected. Skip if not |  |
| 6 | 11 | 2026-01-27 | Tuesday | Email | Third email. Close the loop and leave the door open |  |

6 touches over 11 working days. The last one goes out on 2026-01-27.
A reply or an opt out stops every later touch. With no reply, review this lead again on 2026-04-27.
```

For your own plan pass `--plan "1=Email,4=Phone,6=Email,9=Phone,11=Email"`, which is the version for email and phone. With no shell, count working days by hand from the table.

## Work out the load
The first day is easy and the eleventh is not. If 15 new people start every working day with the standard cadence, this is what one person sends.

| Working day | Touches that day | Of these |
|---|---|---|
| 1 | 15 | 15 emails |
| 3 | 30 | 15 emails, 15 LinkedIn |
| 6 | 45 | 30 emails, 15 LinkedIn |
| 8 | 60 | 30 emails, 15 LinkedIn, 15 calls |
| 11 and after | 90 | 45 emails, 30 LinkedIn, 15 calls |

A batch of 60 that starts over four days is lighter. It peaks at 45 touches on days 9 and 11 and is over on day 14.

To find your own number, turn it round.

1. Time three real touches of each kind, with the look at the page. Say 4 minutes for an email, 3 for LinkedIn and 5 for a call. These are examples.
2. Add them for one person. Three emails, two LinkedIn touches and a call make 23 minutes.
3. Divide the minutes you have each day by that. Ninety minutes gives about four new people a day, not fifteen.
4. Take a quarter off for replies.

If the answer is smaller than hoped, cut a channel or the list. Do not cut the look at the page.

## The method
1. **Fix the segment.** One cadence serves one segment with one problem.
2. **Choose the channels** the segment answers on. Owners of local businesses pick up the phone. Software buyers read email and LinkedIn.
3. **Give every touch a new angle.** Observation, why it matters, proof, close. No touch repeats the last one.
4. **Set the volume.** New people per day times touches gives the daily workload. Keep it to what one person can send and answer properly.
5. **Write the stop rules** into the plan.
6. **Print the dates** and put them in the calendar or CRM.
7. **Write all touches for the first five people** and have them approved. This shows which touch has nothing to say.
8. **Decide the numbers to watch** and the day you will read them.
9. **Go through the checks** in [cadence-checks.md](references/cadence-checks.md). A to D before the start, E each morning, F at the end.
10. **Run one batch, read it, change one thing**, then start the next.

## Give each touch its angle
Fill this in for the segment before you write a word. If two cells say the same, one touch goes.

| Touch | Job | For dental groups with a long booking form |
|---|---|---|
| 1. Email | Notice | The form has 14 fields on a phone. On purpose? |
| 2. LinkedIn | Name | The coordinator role on their careers page. Would like to follow it |
| 3. Email | Reason | The adverts lead to that same form. Offer of a one page sketch |
| 4. Phone | Ask | What happens when someone gives up on it? |
| 5. LinkedIn | Proof or help | One field most forms could do without, and why |
| 6. Email | Close | I stop here. The sketch is yours if you want it |

## Stop rules
- A reply from the person pauses every later touch to them and to their colleagues.
- An opt out ends contact on every channel for good and goes on the opt out list.
- A bounce stops the emails to that address until the data is fixed.
- An out of office reply moves the next touch to two working days after their return.
- A clear no ends the sequence. Record the reason.
- After the last touch, the lead goes to nurture with a review date about 90 days later.

Some cases need a decision.

| What happens | Do this |
|---|---|
| "Not now, try in May" | Stop. A date in May, with their words. It is no longer a cold plan |
| "Who are you?" | Answer in two lines. The plan stays paused |
| "Ask my colleague" | Thank them, ask if you may use their name, and start fresh with the colleague |
| One person says no, a colleague has not answered | Stop for the person. Ask yourself if the no was for the company. In doubt, stop for all |
| Out of office with a leaving notice | Stop. Find out who took over, and look for a new signal |
| They opened it often, and wrote nothing | Nothing. An open is not an answer |
| They accept on LinkedIn, and say nothing | Go on as planned |

## The numbers to watch

| Number | Worry when | Likely cause | What to change |
|---|---|---|---|
| Bounce rate | Above about 3 percent | Old or guessed addresses | Stop, clean the list, verify before sending more |
| Spam complaints | Above 0.1 percent | Wrong audience or too much volume | Stop, cut volume, tighten the profile |
| Reply rate | Under about 3 percent after 100 people | Weak first line or wrong list | Rewrite the observation, recheck the profile |
| Positive replies | Few replies are interested | Right people, wrong offer or ask | Make the ask smaller |
| Meetings from positive replies | Under about half | Slow or heavy handling of replies | Answer the same day and offer two times |
| Opt outs | Above about 2 percent | Message reads as mass sent | Send fewer and write them better |

The thresholds are starting points, not benchmarks. Use your own numbers once you have sent to 200 people. Do not steer by open rates. Mail apps load images on their own, so opens are inflated, and tracking pixels can hurt delivery.

Read them in this order, and stop at the first one that is off. Bounces, complaints, opt outs, replies, good replies, meetings. A weak first line cannot be judged while the list is broken.

## How to fix a cadence, smallest first
**The same day**
1. Stop all touches to anyone who answered, and check yesterday's by hand.
2. Pause new starts until today's list is empty.

**Before the next batch**
3. Cut the touch that has nothing new.
4. Rewrite the first line of touch 1 around better signals.
5. Swap one channel for the one people really answer.
6. Take out the kind of company that keeps saying "not relevant".

**A larger change**
7. A new segment, or back to `ideal-customer-profile`.

**Needs approval**
8. A higher volume, a second mailbox or a new tool.

## Worked example
Sixty accounting firms in the UK, email and phone, start on Monday 2 March 2026. One person has 90 minutes a day.

- Five touches, on working days 1, 4, 6, 9 and 11. Three emails and two calls, about 22 minutes for each firm at the example times.
- Ninety minutes less a quarter for replies leaves 67, so three firms can start each day. Sixty firms take twenty working days to start, and the last touch falls ten working days after that.
- March is a busy time for many accountants there, which should be checked with one of them. If so, start with twenty firms, read the answers and plan the rest for later.
- Before the start, look up the UK rules, separate companies from sole traders and screen the numbers. Pass any public holidays to `--skip`.

The honest answer to "60 firms from Monday" is therefore 20 firms in March, or a second person, or no calls.

## Illustration
Duolingo is widely known for reminding people to do their lesson, and also for a message that says the reminders do not seem to work and will stop. People repeat that one to each other.

A last touch that truly ends is worth copying. The reminders before it are not, because the learner chose the app and your reader did not choose you. Someone who never asked for messages gets fewer of them, and each one has to bring something.

## Pass criteria
- [ ] One segment, one problem, and each touch has its own job.
- [ ] Seven touches at the most, five working days between emails, one touch on one day.
- [ ] The dates leave out weekends and the holidays of the readers' country.
- [ ] The load was worked out for the fullest day, with time for replies.
- [ ] All touches for the first five people are written and approved.
- [ ] The stop rules are in the plan, someone is named for them and they were tried once.
- [ ] The rules of each country were looked up.
- [ ] The numbers, their limits and the day to read them are written down.
- [ ] Someone owns the nurture dates.

## Output format
1. **The short version.** How many people, how many touches, first and last day, hours a day.
2. The cadence table for this segment, with the angle of each touch.
3. The dated plan from the script.
4. Daily volume and the workload it creates, with the fullest day.
5. The stop rules, with a name.
6. The numbers to watch and the review date.
7. **Still open.** Rules to look up, holidays, touches not written.

For a review of a finished batch, give the numbers as a table by person, three replies word for word, and the one change for the next batch.

## Related skills
`cold-email`, `linkedin-outreach` and `cold-call-script` (the messages for each touch), `account-mapping` (several people in one company), `follow-up-sequence` (once they have replied), `pipeline-review` (what the campaign produced), `cold-outreach-compliance`.

## Limits
Say that the cadence is a starting plan and that the right number of touches depends on the segment. Say that the thresholds are rough guides. The script counts weekends and the days you pass in. It does not know public holidays by country.
