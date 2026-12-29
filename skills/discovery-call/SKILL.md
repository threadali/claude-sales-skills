---
name: discovery-call
description: Prepare and run a sales discovery call that finds the real problem and ends with a dated next step. Builds a call plan with the goal, a 30 minute agenda, ten questions in order from situation to cost to decision, what to listen for, the qualification gaps to close and the recap email. Use when asked to prepare for a discovery call, an intro call or a first sales meeting, what questions to ask a prospect, to write a call agenda or a discovery script, to run a needs analysis, or to write the recap after a call.
metadata:
  version: 1.0.0
---

# Discovery call

A discovery call is for understanding, not for pitching. This skill prepares the call, puts the questions in an order that works, gives you a card for the moments that go off plan and makes sure the call ends with a next step that has a date and an owner.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) for winning agency clients.

## Ground rules, never broken
- No pitch in the first 20 minutes.
- Never end without a next step that has a date and an owner, or a clear no.
- Do not lead the witness. Ask what it costs, do not tell them what it costs.
- Ask before recording and say what the recording is for. If the answer is no, stop.
- Do not promise results or prices you have not worked out.
- Never invent a fact about the buyer, a case or a mutual contact. A guess is marked as one and tested on the call.
- The plan and the recap are drafts for the person to edit. Nothing is sent and no meeting is booked from here.
- Ask first before inviting someone the buyer has not named, or before contacting a colleague behind their back.

## Before you start (restate in five lines)
1. Who will be on the call and the role of each.
2. What is already known. The brief from `prospect-research` and anything they wrote.
3. What you need to learn. The unknowns in the brief and the gaps in BANT or MEDDIC.
4. The length of the call. Default to 30 minutes.
5. The next step you would propose if it is a fit, and what you will say if it is not.

Ask only when the answer changes the plan.

| Question | Why it matters | If nobody answers |
|---|---|---|
| Did they come to you, or did you write to them | It decides the opening and how much interest to assume | Read the email thread. With none, plan for someone you contacted |
| What do you sell and at what range | You will need it when they ask the price | Leave the range in brackets and list it first under "bring to the call" |
| Who will be there | One owner and a group of five need different plans | Plan for the person named and add the question "who else should join" to the confirmation |

## Where the facts come from
1. **What the buyer wrote**, in the form, the emails and the invite.
2. **Their own site, product and job ads**, with the date you looked.
3. **Public profiles** of the people on the call, for role and time in it only.
4. **Your own records** of earlier contact.

When two disagree, turn it into a question. "Your site says three clinics and the form says four, which is right." Write "skipped, no web access" or "skipped, no thread supplied" where it applies, and mark every guess.

## Which call is this

| Case | Change to the plan |
|---|---|
| They came to you | Start with "what made you get in touch now". Interest is there, so spend the time on cost and decision |
| They replied to your email | Remind them in one line what you noticed. Their need is not proven, so spend longer on the problem |
| Someone introduced you | Thank the person by name, then ask what they were told about you |
| Owner of a small business | One person decides. Ask about money and time directly, and keep it short |
| A manager who reports to a signer | Help them make the case. Ask what their boss will want to see |
| A group of three or more | Name what each one cares about. Ask one question to each, and get the quiet one to speak |
| They have a supplier today | Ask what works before what does not. Do not attack a choice someone in the room made |
| A 15 minute slot | Four questions. Problem, cost, who else, next step. Use it to earn the longer call |
| They asked for a demo | Agree to show one thing, after three questions that tell you which one |

## The 30 minute plan

| Minutes | Part | What happens |
|---|---|---|
| 0 to 2 | Open | Thank them, confirm the time, give the agenda, ask to take notes, ask what they want from the call |
| 2 to 17 | Their world | Situation, problem, a recent example, what it costs, what they tried |
| 17 to 22 | The decision | Who is involved, how they decide, money, timing |
| 22 to 25 | Say it back | Summarise in their words and ask if you got it right |
| 25 to 28 | Fit | Two sentences on how you would help, only if it fits |
| 28 to 30 | Next step | One step, a date and who does what |

If the call runs late, cut the fit part first. Never cut the say back or the next step.

The opening, said aloud, takes about 20 seconds.

```
Thanks for making the time, Sara. I have us down for 30 minutes, does that
still work? I would like to understand how booking runs today. At the end we
decide together if a second call makes sense, and if not that is fine.
What would make this half hour useful for you?
```

## The method
1. **Read what they wrote** and list what is known, guessed and unknown.
2. **Write the goal** as one sentence with a decision in it.
3. **Pick the three unknowns** that decide whether there is a deal. For most calls they are the cost, the signer and the date.
4. **Choose the case** and change the plan to suit.
5. **Adapt the ten questions** to this buyer. Drop the ones they have already answered, and use a detail from their world wherever you have a true one.
6. **Check the list** with the script and with sections A and B of [discovery-checks.md](references/discovery-checks.md).
7. **Prepare the hard moments.** Your price range, your honest limit and what you will say if it is not a fit.
8. **Choose three next steps**, for yes, for not sure and for no.
9. **Run the call** with sections C to F as a card.
10. **Write the recap within a day** and pass it through section G.

## Ten questions, in order

| Number | Area | Question | Then ask | Listen for |
|---|---|---|---|---|
| 1 | Situation | How does this work for you today | Who runs it day to day | The process and who owns it |
| 2 | Problem | Where does it break down | What makes that matter now | The problem in their words |
| 3 | Example | Can you walk me through the last time that happened | What did you do next | Detail, which shows it is real |
| 4 | Cost | What does that cost you in a month, in money or hours | Is that measured or a feel for it | A number, even a rough one |
| 5 | Tried | What have you tried so far | What happened | Past suppliers and why they failed |
| 6 | Doing nothing | If nothing changes in six months, what happens | Where does it sit among your priorities | Urgency, or the lack of it |
| 7 | Outcome | If this were fixed, what would be different | How would you know | The measure of success |
| 8 | People | Who else would want a say in a change like this | What will each of them ask | The signer, the users, the blocker |
| 9 | Process and money | How do decisions like this usually get made here | Is there a range in mind | Steps, dates, budget |
| 10 | Timing | Is there a date this needs to work by | What is driving it | A real deadline |

Ask the first part, wait for the whole answer, then ask the second. More questions for each area are in [question-bank.md](references/question-bank.md).

## Check the question list
Save your list with one question per line and run the script from this skill's folder. Use `python3` where `python` is not found.

```
python scripts/check_questions.py assets/sample-questions.txt
```

The output for a sample list with faults in it, as printed.

```
| Number | Question | Result | Why |
|---|---|---|---|
| 1 | How do new patients book with you today? | OK |  |
| 2 | Do you have problems with your booking form? | FIX | can be answered with yes or no |
| 3 | Can you walk me through the last time someone gave up on it? | OK |  |
| 4 | Wouldn't you agree that you are losing patients? | FIX | leads the buyer |
| 5 | What have you tried so far, and who was involved, and how much did it cost? | FIX | more than one question |
| 6 | Who else would want a say in a change like this? | OK |  |
| 7 | What is your budget? | FIX | blunt, try "is there a range in mind" |

Areas nothing on the list covers. If nothing changes, Result wanted, How they decide, Timing.
7 questions for 30 minutes. About 10 fit, so there is room to follow answers.
The areas are matched by words, so check them by eye.
```

Pass `--minutes 15` for a shorter call. The script reads wording and nothing else. A question can pass and still be the wrong one for this buyer, so read each with their name in mind. With no shell, check by hand for yes or no, leading, double and long questions.

## Turn an answer into the next question

| They say | It may mean | Ask |
|---|---|---|
| "It is a bit of a mess" | They are used to it | "What does a bad day look like" |
| "We lose a lot" | Nobody has measured it | "Is it closer to ten a week or a hundred" |
| "It is not a priority" | True, or they do not see the cost | "What is above it on the list" |
| "I need to run it past a few people" | Others decide | "Who are they, and what will each want to know" |
| "What do you charge" | Early interest, or a quick filter | "Between X and Y, depending on two things. Can I ask about those" |
| "We tried an agency and it went badly" | Fear of repeating it | "What would have to be different this time" |
| "Can you just send a proposal" | A polite exit, or no time | "Happy to. What would it need to show for you to say yes" |
| "That sounds good" | Not agreement | "What part of it, and what would worry you" |
| "It is fine as it is" | No need, or no trust yet | "What made you take the call" |

## How to listen
- Ask one question and stop. Count to three before you fill a silence.
- Follow the answer before the script. "Tell me more about that" is often the best question on the call.
- Write their exact words. You will use them in the recap and the proposal.
- Do not describe your service before the say back.
- When they ask the price early, give a range and what moves it, then return to the questions.
- Aim to talk for less than half of the call.

A useful set of notes has four columns. Their words, their numbers, names, and conditions such as "as long as" or "I do not want".

## Which next step

| What you know at minute 25 | Propose |
|---|---|
| Problem, cost, signer and date, and it fits | A proposal, with a slot to go through it together |
| All but the signer | A short call with the signer. Offer a half page they can forward |
| All but the cost | One small check, such as a week of counting, then a 15 minute call |
| A technical unknown that could stop it | A call with the person who knows the system, on that one question |
| A real need, wrong time | A date to speak again, set by their event and not by yours |
| No cost, no date and no signer | No proposal. Say what you would need to know, and let them decide |
| It is not a fit | Say so now |

## When it is not a fit
Say so on the call. Name the reason, point them to something that would suit them better if you know one and thank them. A clear no saves both sides weeks.

```
Can I be straight with you? You need this live in two weeks and we would do
it badly in that time. A template from your booking software would get you
most of the way. If you outgrow it, I would be glad to talk again.
```

## The recap
Send it within a day. Keep it to what was said.

```
Subject: recap and next step

Hi Sara,

Thank you for the time today. Here is what I heard.

1. About 40 people a week start the booking form and about 6 finish.
2. You think a quarter of the rest would have booked. A new patient is
   worth about 900 dollars in the first year.
3. Ads cost about 2,500 a month and land on that form.
4. Jon needs to know the form can write into the patient system.

Next step. A 20 minute call with you and Jon on Thursday at one to check
the patient system. I have sent the invite.

Before then, could Jon tell me which patient system you use?

Maya
```

## After the call
1. Within ten minutes, write what surprised you and every number, while you still remember it.
2. Fill the qualification lines from `lead-qualification` and mark each as known, guessed or unknown.
3. Draft the recap and check it against section G.
4. Update the deal with the next step and its date.
5. If a transcript exists, run `sales-call-review`.

## How to fix a weak call, smallest first

| What went wrong | Fix |
|---|---|
| One fact missing | Ask it as the single question in the recap |
| No next step agreed | Send the recap with two times and the reason for the call |
| You said something you were not sure of | Correct it in the first lines of the recap |
| You pitched too early | Open the next call with "last time I talked too much, tell me about" and the thing they raised |
| The signer never came up | Ask who else should see the recap |
| No cost was found | Offer to count it together for a week, with one simple sheet |
| Two of the three unknowns are still open | Ask for 15 more minutes. Do not fill the gaps with a proposal |

## Illustration
You sell a customer support tool, and the buyer runs support for a furniture brand whose customers put the product together at home. The brand and the answers are made up to show the method.

- Weak plan. "Do you get many support tickets." The answer is yes, and nothing follows.
- Better plan. "What happens when someone opens the box and a part is missing." It is a scene from their world. It leads to who answers, how long it takes and what it costs to send the part.
- The three unknowns. How many such cases a week, what one costs from start to finish, and whether support or the stores own the budget.
- A guess to test and not to state. "I imagine it peaks after a sale. Is that right."

## Pass criteria
Before the call.

- [ ] The goal, the three unknowns and three possible next steps are written.
- [ ] The question list passes the script, nothing on it was already answered, and the true details from their world are used.
- [ ] Every fact in the plan has a source, and guesses are marked.
- [ ] The price range and the reasons to say no are ready.

After the call.

- [ ] Each of the three unknowns is answered, or has a date on which it will be.
- [ ] The recap holds only what was said, in under about 150 words, and can be forwarded to anyone it names.
- [ ] The next step has a day, a time, names and one job for the buyer, or the deal is closed with a reason.
- [ ] Figures in the recap match the notes, and guesses are labelled as theirs.

Read the recap against the notes once more before it is handed over.

## Output format
A plan is one page that can sit beside the call window.

1. The goal of the call in one sentence and the next step you will propose.
2. The agenda with times.
3. The questions, ten at most, adapted to this prospect, with the unknowns they cover.
4. The three things you most need to learn.
5. Known, guessed and unknown, as short bullets with sources.
6. Three moments to be ready for, each with a line to say.
7. The recap template, ready to fill.

After a call, give the recap, the qualification lines and what is **still open** with who can answer it.

## Related skills
`prospect-research` (the brief), `lead-qualification` (BANT and MEDDIC), `account-mapping` (who should be on the call), `objection-handling` (push back during the call), `sales-call-review` (afterwards, with the transcript and this plan), `sales-proposal` (when the call goes well, with the notes and the recap).

## Limits
Say what the plan assumes about who attends and how long the call is. Questions are prompts, not a script to read. If the buyer takes the call somewhere useful, go with them.
