---
name: sales-call-review
description: Review a sales call from a transcript or notes and get a verdict in words with what to do next. Measures talk share, questions asked and the longest stretch of talking, checks whether the problem, its cost, the decision process and a dated next step were covered, pulls out what the buyer said that matters and drafts the recap and the CRM note. Use when asked to review, score or analyse a sales call, a discovery call recording or a demo transcript, to coach a rep on a call, to find why calls do not convert, or to pull next steps from a call. Use it whenever a transcript is supplied, because it runs the talk ratio script.
metadata:
  version: 1.0.0
---

# Sales call review

The call is where deals are won and lost, and it is easy never to look back at one. This skill reads a call turn by turn, counts who talked, checks what was covered and turns it into what to keep, what to change and the messages that repair what was missed.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) for winning agency clients.

## Ground rules, never broken
- Quote the call. Every finding carries the turn number and the exact words. A review without quotes is an opinion.
- Never invent a quote, a number, a name or a feeling that is not in the transcript.
- Review the call, not the person. Say what to do next time.
- The scripts point and count. The judgement comes from reading the turns.
- A transcript holds personal data. Keep it where the buyer was told it would be kept, and do not paste it into tools they did not agree to.
- Nothing is sent and no CRM record is changed. The recap and the note are drafts, and the verdict is a suggestion for a person to confirm.
- Ask first before a review is shared beyond the seller, or before one call is used to judge someone's job. One call is not a pattern.

## Before you start (restate in five lines)
1. The transcript or the notes, and which speaker is the seller.
2. The kind of call. Discovery, demo, proposal walk through or negotiation.
3. The goal the seller had for the call.
4. What was known before the call.
5. Who the review is for. The seller, or a manager who is coaching.

Ask only when the answer changes the work. Two questions usually do.

| Question | Why it matters | If nobody answers |
|---|---|---|
| Which speaker is the seller | Every count depends on it | Take the one who opens the call and says "we offer", and say so |
| What kind of call was it | It decides the targets and which checks apply | Read the first six turns and the close, name the type and say it is your reading |

## Where the facts come from
Use these in order, and say which ones you had.

1. **The recording**, when a line in the transcript is unclear.
2. **The transcript**, for everything said.
3. **The seller's notes**, for what was seen on screen or in the chat.
4. **The CRM and the emails before the call**, for what was already known.

When two of them disagree, such as notes that say "budget confirmed" and a transcript with no figure, report both with their source and ask. Do not pick one. Write "skipped, not supplied" for any source you did not have.

## Which call is this

| Type | It went well when | Talk share to aim for | Weigh most | Leave out |
|---|---|---|---|---|
| Discovery | You know the problem, its cost and who decides | 50 percent or less | Questions, listening, cost | Demo and price checks |
| Demo | They saw their own problem solved and said how it would fit | Ideally under 65 percent | Demo order, check ins, buyer questions | Situation questions already answered |
| Proposal walk through | They repeated the plan back and chose, or said what blocks a choice | Ideally under 60 percent | Decision, steps on their side, next step | Recent case, what they tried |
| Negotiation | Each move was traded and the open points are listed | Ideally under 50 percent | Price, trades, silence | Problem finding |
| Notes only, no transcript | The gaps are clear | Not measured | Coverage and the next step | Every counted check |

The shares are starting points, not rules. A buyer who asks for an explanation will push yours up for a good reason.

## The method
1. **Prepare the text.** One turn per line, speaker name, colon, words. Fix merged speakers first. The list of transcript problems is at the end of [call-checks.md](references/call-checks.md).
2. **Count the talking** with the first script.
3. **Get the pointers** with the second script.
4. **Read the whole call once, start to end,** without judging. Write one sentence on what the buyer wanted. If you cannot, that is the main finding.
5. **Read it again with the checks.** Go through [call-checks.md](references/call-checks.md) from A to H, sixty lines, and leave out what the call type rules out.
6. **Fill the coverage table** with covered, partly or missing, and the line that proves each.
7. **Find the turning points.** The best question, the answer that was not followed up, the point where the pitch started, the turn where the buyer's answers got shorter.
8. **Judge the five areas,** evidence first and verdict second.
9. **Decide what happens to the deal** with the decision table.
10. **Write what to keep and what to change**, up to three of each, the ones that matter most. Then draft the recap and the CRM note, and run the pass criteria.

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

Change the targets with `--max-share`, `--min-questions` and `--max-stretch`. With notes and no transcript, skip the count and write "skipped, no transcript".

What to do with each result.

| Result | Read this before you call it a fault |
|---|---|
| Talk share over the target | Find the two longest seller turns. A say back is time well spent. A feature tour is not |
| Few questions | Check whether the buyer talked freely without them. That is a good call |
| Many questions | Look for a run of short answers. It may have felt like a form |
| Long turn | Read where it sits. After a buyer question it may be an answer. Before one it is a pitch |
| Next step likely | The script only saw a date word. Read the last turns for the day, the time and who agreed |

## Get the pointers

```
python scripts/call_points.py assets/sample-call.txt --seller Maya
```

It numbers the turns, sorts the seller's questions into open, closed, leading and stacked, says where pitch wording first appears and lists lines worth reading. The first two lines and part of one table from the sample call.

```
Seller questions. 8 open, 4 closed, 0 leading. 0 turns with more than one question.
First pitch wording at turn 23, 81 percent of the way through the words.

| Turn | Place | Why | Line |
|---|---|---|---|
| 10 | 33 percent | number | Around 900 dollars if they stay for the check ups and one treatment. |
| 12 | 39 percent | number | I would guess a quarter. Some are just looking. |
| 16 | 51 percent | person | Me and my practice manager, Jon. He handles the software side and he will ask about the patient system, because the form has to write into it. |
```

The pointers match words. They flag harmless lines and miss anything said without a trigger word. "Sure" after "is it fine if I take notes" is not a soft answer. Read the turn, the one before and the one after.

## What a discovery call should cover

| Item | Covered when | Partly when |
|---|---|---|
| The problem | The buyer described it in their own words | The seller named it and the buyer agreed |
| A recent example | They walked through a real case | They said it happens often |
| The cost | There is a number, in money or time | There is a number with no source or period |
| What they tried | Past fixes and why they fell short | A fix is named, not why it failed |
| The people | The signer and anyone else with a say are named | One person is named, or only a role |
| The process | You know the steps between now and a decision | They named one step |
| Money | A range, or what they spend on it now | They reacted to your range without a figure |
| Timing | A date and the reason for it | A date with no reason |
| The say back | The seller summarised and the buyer agreed | A summary with no pause for a correction |
| The next step | A date and an owner on both sides | A date, and only the seller has a job |

Mark each as covered, partly or missing.

## The five areas

| Area | Missing | Partly | Strong |
|---|---|---|---|
| Preparation | No sign of research | General knowledge of the company | A specific fact about them used early |
| Questions and listening | Mostly telling | Questions asked, answers not followed | Open questions, follow ups, buyer talks more |
| Problem and cost | Not found | Problem named, no cost | Problem in their words, with a number |
| Decision | Not asked | People or process, not both | Signer, process and timing known |
| Next step | None | Vague | Dated, with an owner on each side |

Say in words how strong the call was and which gap matters most. A strong call with no signer named can still need a second call, and a patchy one with a dated step may only need a good recap.

- Write the quote first and the verdict after it. No quote, not strong.
- Between two verdicts, give the lower one and say what would have earned the higher.
- Talk share on its own never decides the listening verdict. Followed answers do.
- For a demo, a walk through or a negotiation, judge the same five areas on what that call needed, and say so. "Problem and cost" then means the seller tied the talk back to them.
- An untrue claim or a promised outcome is reported first, however strong the rest is.

## What happens to the deal

| What the review shows | Do this |
|---|---|
| Strong call, dated next step | Send the recap today and keep the step |
| Strong call, no dated step | Send the recap with two times to choose from |
| Problem clear, no cost | Ask the one cost question in the recap. Hold the proposal |
| Cost clear, signer unknown | Ask who else should see the numbers, and offer a short call with them |
| Proposal asked for, cost and signer both missing | Offer a 20 minute call to shape it first. Do not write it yet |
| Something wrong or overpromised was said | Correct it in the recap, before anything else |
| No problem found, or they said no | Close the deal with the reason. Thank them |
| Warning signs about money, scope or method | Run `red-flag-check` before the next step |

## How to fix, smallest first
**Today, in minutes**
1. Send the recap, with any correction at the top and the missed question near the end. One question, not five.
2. Fix the CRM fields the call contradicts, once the seller agrees.
3. Put the agreed time in both calendars.

**Before the next call**
4. Rewrite the weakest question. Give the line from the call and the line to use instead.
5. Write the one question that must be asked and place it third.
6. Plan the last five minutes. The step, two possible times and the job for the buyer.

**Over the next few calls**
7. Pick one habit and count it on each call, such as worry words followed. One habit at a time.
8. Practise the say back aloud in under a minute.

**Needs approval**
9. Sharing the review, using clips in training or changing a deal's stage or value.

A useful correction names the turn, says what it cost and gives the replacement.

```
Turn 12. "I would guess a quarter. Some are just looking."
What happened. The next question was about past fixes. The guess was never tested.
Why it matters. The value of the whole project rests on this figure.
Next time. "What makes you say a quarter? Is there a week we could check?"
```

## Worked example
The review of the sample call. A strong call with one gap, the decision, because budget and date were never asked.

| Area | Verdict | Evidence from the call |
|---|---|---|
| Preparation | Partly | Opened with a general aim. The booking form was not mentioned until the buyer raised it in turn 6 |
| Questions and listening | Strong | 12 questions, most built on the last answer. Turn 7, "When they do not call at all, how do you find out?" |
| Problem and cost | Strong | 40 start the form, 6 finish, a patient is worth about 900 dollars, ads cost 2,500 a month |
| Decision | Partly | Jon named as the second decision maker in turn 16. Budget and the date were not asked |
| Next step | Strong | Thursday at one with Jon, invite and recap promised the same day |

**Keep.** The cost questions in turns 9 and 11, the say back in turn 21 and the small next step in turn 23.

**Change.** Open with the booking form you already saw. Test the guess in turn 12. Ask for a budget range before the fit section. The seller spoke 61 percent of the words, mostly in the say back and the close, so shorten both.

**Place a quick pass would miss.** Turn 22, "And I do not want a six month project", came after the say back. It is a condition for the proposal and it belongs in the recap.

## Illustration
Picture a scheduling tool sold to a large coffee chain whose branches share one way of working. The chain and the lines are made up to show the method and are not from a real call.

- The buyer says "every store does the rota a bit differently". The seller replies "our tool handles that".
- The checks that fail are C1, a worry not followed, and F1, a pitch before the problem.
- The better turn is "how differently, and who finds out when it goes wrong". It leads to the people who feel the problem, the store managers, and to who can decide for all branches at once.

## Pass criteria
The review is done when all of these are true.

- [ ] Every finding has a turn number and exact words, and each quote was checked against the text.
- [ ] Every line the script pointed at was read, and harmless ones were dropped.
- [ ] The coverage table has ten rows and no blanks. Missing is an answer.
- [ ] All five areas have a verdict, and each strong one has a quote.
- [ ] What to keep and what to change are named, and each change has a replacement line.
- [ ] Every figure in the recap was said on the call, and sums were redone.
- [ ] Promises made by either side are on the action list with an owner and a date.
- [ ] Nothing in the recap would embarrass the seller if the buyer's boss read it.

Then read the recap once as the buyer. If a line surprises you, fix it.

## Output format
The written review uses short bullets. The counts, the coverage and the five areas stay as tables.

1. **Verdict.** Two lines. What the buyer wanted, how strong the call was and the one thing that matters most.
2. **Must correct.** Anything untrue or promised, with the turn. Leave it out when there is none.
3. The talk table and the four checks from the script.
4. The coverage table with covered, partly or missing and a quote for each.
5. The five areas, each with its verdict and the quote behind it.
6. What to keep and what to change, each with its turn and the line to use.
7. The buyer's key lines, word for word, with turns.
8. The recap email and a five line CRM note with the next step and its date.
9. **Still open.** What the call did not settle, who can answer it, and which sources were skipped.

The CRM note fits five lines.

```
Problem and cost    40 a week start the form, 6 finish. Patient about 900 in year one
People              Sara owns it. Jon decides on the patient system
Process and money   Not asked. Ask on Thursday
Next step           Thursday 13.00, 20 minutes with Jon. Maya sends the invite
Risk                The form must write into the patient system. No six month project
```

For a manager who coaches, add one line with the habit to work on and the next call to check it on. Leave out comparisons with other reps.

## Related skills
`discovery-call` (the plan this call is judged against), `lead-qualification` (fill BANT or MEDDIC from the coverage table), `objection-handling` (push back heard on the call), `follow-up-sequence` (what goes out next, from the recap), `sales-proposal` (takes the key lines and the figures), `pipeline-review` (takes the CRM note).

## Limits
Say that word counts are a rough stand in for time. Say that the targets are starting points and differ by call type. The scripts cannot hear tone, pace or interruptions, and they read English wording only.
