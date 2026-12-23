---
name: outbound-cadence
description: Plan a multichannel outbound sequence across email, LinkedIn and phone for one segment. Sets the touches, the channel and angle of each, the gaps in working days, the stop rules, the daily volume and the numbers to watch, and prints the send dates. Use when asked to build an outbound sequence or a sales cadence, plan a prospecting or outreach campaign, decide how many touches to send or how long to wait between them, combine email with LinkedIn and calls, or work out why a campaign gets few replies. Use it even for a simple plan, because it runs the date script.
metadata:
  version: 1.0.0
---

# Outbound cadence

One email is not a campaign and twelve is harassment. This skill plans a short sequence across three channels, where every touch has a job, and it sets the rules for when to stop.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) for winning agency clients.

## Before you start (restate in five lines)
1. The segment and how many accounts are in this batch.
2. The channels you can use. Email, LinkedIn by hand, phone.
3. The countries, because the rules differ. See `cold-outreach-compliance`.
4. How many new people one sender can handle a day. Default to 15.
5. The start date and any days off.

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

For your own plan pass `--plan "1=Email,4=Phone,8=Email"`. With no shell, count working days by hand from the table.

## The method
1. **Fix the segment.** One cadence serves one segment with one problem.
2. **Choose the channels** the segment answers on. Owners of local businesses pick up the phone. Software buyers read email and LinkedIn.
3. **Give every touch a new angle.** Observation, why it matters, proof, close. No touch repeats the last one.
4. **Set the volume.** New people per day times touches gives the daily workload. Keep it to what one person can send and answer properly.
5. **Write the stop rules** into the plan.
6. **Print the dates** and put them in the calendar or CRM.
7. **Decide the numbers to watch** and the day you will read them.

## Stop rules
- A reply from the person pauses every later touch to them and to their colleagues.
- An opt out ends contact on every channel for good and goes on the opt out list.
- A bounce stops the emails to that address until the data is fixed.
- An out of office reply moves the next touch to two working days after their return.
- A clear no ends the sequence. Record the reason.
- After the last touch, the lead goes to nurture with a review date about 90 days later.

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

## Rules that matter
- Every touch is drafted, then approved and sent by a person. Nothing goes out on its own.
- No new sequence to someone who finished one in the last 90 days.
- Volume goes up only while replies stay healthy and complaints stay near zero.
- Never run a second sender at the same company without a plan from `account-mapping`.
- LinkedIn steps are done by hand. See the warning in `linkedin-outreach`.

## Output format
1. The cadence table for this segment, with the angle of each touch.
2. The dated plan from the script.
3. Daily volume and the workload it creates.
4. The stop rules.
5. The numbers to watch and the review date.

## Related skills
`cold-email`, `linkedin-outreach` and `cold-call-script` (the messages for each touch), `account-mapping` (several people in one company), `follow-up-sequence` (once they have replied), `pipeline-review` (what the campaign produced), `cold-outreach-compliance`.

## Limits
Say that the cadence is a starting plan and that the right number of touches depends on the segment. Say that the thresholds are rough guides. The script counts weekends and the days you pass in. It does not know public holidays by country.
