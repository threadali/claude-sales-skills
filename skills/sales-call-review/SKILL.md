---
name: sales-call-review
description: Review a sales call from a transcript or notes and get a scorecard with what to do next. Measures talk share, questions asked and the longest stretch of talking, checks whether the problem, its cost, the decision process and a dated next step were covered, pulls out what the buyer said that matters and drafts the recap and the CRM note. Use when asked to review, score or analyse a sales call, a discovery call recording or a demo transcript, to coach a rep on a call, to find why calls do not convert, or to pull next steps from a call. Use it whenever a transcript is supplied, because it runs the talk ratio script.
metadata:
  version: 1.0.0
---

# Sales call review

The call is where deals are won and lost, and most people never look back at one. This skill reads a call, counts who talked, checks what was covered and turns it into three things to keep and three to change.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) for winning agency clients.

## Before you start (restate in five lines)
1. The transcript or the notes, and which speaker is the seller.
2. The kind of call. Discovery, demo, proposal walk through or negotiation.
3. The goal the seller had for the call.
4. What was known before the call.
5. Who the review is for. The seller, or a manager who is coaching.

## The method
1. **Count the talking** with the script when the transcript has speaker labels.
2. **Check what was covered** against the coverage table. Quote the line that proves each one.
3. **Pull the buyer's own words.** Problems, numbers, worries and promises.
4. **Find the moments.** The best question, the answer that was not followed up, the point where the pitch started, any talking over.
5. **Score the call** on the scorecard.
6. **Write three to keep and three to change**, each with the line from the call.
7. **Draft the recap email and the CRM note.**

## Count the talking
Save the transcript as a text file where every turn starts with the speaker's name and a colon. Run the script from this skill's folder. Use `python3` where `python` is not found.

```
python scripts/talk_ratio.py assets/sample-call.txt --seller Maya
```

The output for the sample call, as printed.

```
| Speaker | Side | Words | Talk share | Turns | Questions | Longest turn |
|---|---|---|---|---|---|---|
| Maya | Seller | 293 | 61 percent | 13 | 12 | 60 words |
| Sara | Buyer | 184 | 39 percent | 13 | 0 | 31 words |

477 words in 26 turns.

| Check | Result | Detail |
|---|---|---|
| Seller talk share | WORK ON | 61 percent, aim for 50 or less on a discovery call |
| Seller questions | OK | 12 asked, aim for 6 or more |
| Longest seller turn | OK | 60 words, aim for 150 or fewer |
| Next step near the end | LIKELY | friday, invite, next step, thursday |

The targets are starting points for a discovery call. A demo or a walk through has more seller talk.
Counts come from the text as written. A poor transcript gives poor counts.
```

Change the targets with `--max-share`, `--min-questions` and `--max-stretch`. A demo has more seller talk than a discovery call, so raise the share for one. With notes and no transcript, skip the count and say it was not measured.

## What a discovery call should cover

| Item | Covered when |
|---|---|
| The problem | The buyer described it in their own words |
| A recent example | They walked through a real case |
| The cost | There is a number, in money or time |
| What they tried | Past fixes and why they fell short |
| The people | The signer and anyone else with a say are named |
| The process | You know the steps between now and a decision |
| Money | A range, or what they spend on it now |
| Timing | A date and the reason for it |
| The say back | The seller summarised and the buyer agreed |
| The next step | A date and an owner on both sides |

Mark each as covered, partly or missing.

## Scorecard

| Area | 0 | 1 | 2 |
|---|---|---|---|
| Preparation | No sign of research | General knowledge of the company | A specific fact about them used early |
| Questions and listening | Mostly telling | Questions asked, answers not followed | Open questions, follow ups, buyer talks more |
| Problem and cost | Not found | Problem named, no cost | Problem in their words, with a number |
| Decision | Not asked | People or process, not both | Signer, process and timing known |
| Next step | None | Vague | Dated, with an owner on each side |

Eight or more is a strong call. Five to seven is workable with a good recap. Under five, plan a second call to cover what was missed.

## Worked example
The review of the sample call. Score 8 of 10.

| Area | Score | Evidence from the call |
|---|---|---|
| Preparation | 1 | Opened with a general aim. The booking form was not mentioned until the buyer raised it |
| Questions and listening | 2 | 12 questions, each built on the last answer. "When they do not call at all, how do you find out?" |
| Problem and cost | 2 | 40 start the form, 6 finish, a patient is worth about 900 dollars, ads cost 2,500 a month |
| Decision | 1 | Jon named as the second decision maker. Budget and the date were not asked |
| Next step | 2 | Thursday at one with Jon, invite and recap promised the same day |

Keep. The cost questions, the say back and the small next step. Change. Open with the booking form you already saw. Ask for a budget range before the fit section. The seller spoke 61 percent of the words, mostly in the say back and the close, so shorten both.

## Rules that matter
- Quote the call. A review without quotes is an opinion.
- Review the call, not the person. Say what to do next time.
- Never invent a quote or a number that is not in the transcript.
- A transcript holds personal data. Keep it where the buyer was told it would be kept, and do not paste it into tools they did not agree to.
- The counts depend on the transcript. Say so when it is partial or machine made.
- The scores are a suggestion for a person to confirm.

## Output format
1. The talk table and the four checks from the script.
2. The coverage table with covered, partly or missing and a quote for each.
3. The scorecard with a total.
4. Three to keep and three to change.
5. The buyer's key lines, word for word.
6. The recap email and a five line CRM note with the next step and its date.

## Related skills
`discovery-call` (the plan this call is judged against), `lead-qualification` (fill BANT or MEDDIC from the call), `objection-handling` (push back heard on the call), `follow-up-sequence` (what goes out next), `pipeline-review` (update the deal).

## Limits
Say that word counts are a rough stand in for time. Say that the targets are starting points and differ by call type. The script cannot hear tone, pace or interruptions.
