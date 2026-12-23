---
name: discovery-call
description: Prepare and run a sales discovery call that finds the real problem and ends with a dated next step. Builds a call plan with the goal, a 30 minute agenda, ten questions in order from situation to cost to decision, what to listen for, the qualification gaps to close and the recap email. Use when asked to prepare for a discovery call, an intro call or a first sales meeting, what questions to ask a prospect, to write a call agenda or a discovery script, to run a needs analysis, or to write the recap after a call.
metadata:
  version: 1.0.0
---

# Discovery call

A discovery call is for understanding, not for pitching. This skill prepares the call, puts the questions in an order that works and makes sure the call ends with a next step that has a date and an owner.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) for winning agency clients.

## Before you start (restate in five lines)
1. Who will be on the call and the role of each.
2. What is already known. The brief from `prospect-research` and anything they wrote.
3. What you need to learn. The unknowns in the brief and the gaps in BANT or MEDDIC.
4. The length of the call. Default to 30 minutes.
5. The next step you would propose if it is a fit, and what you will say if it is not.

## The 30 minute plan

| Minutes | Part | What happens |
|---|---|---|
| 0 to 2 | Open | Thank them, confirm the time, give the agenda, ask to take notes, ask what they want from the call |
| 2 to 17 | Their world | Situation, problem, a recent example, what it costs, what they tried |
| 17 to 22 | The decision | Who is involved, how they decide, money, timing |
| 22 to 25 | Say it back | Summarise in their words and ask if you got it right |
| 25 to 28 | Fit | Two sentences on how you would help, only if it fits |
| 28 to 30 | Next step | One step, a date and who does what |

## Ten questions, in order

| Number | Area | Question | Listen for |
|---|---|---|---|
| 1 | Situation | How does this work for you today | The process and who runs it |
| 2 | Problem | Where does it break down | The problem in their words |
| 3 | Example | Can you walk me through the last time that happened | Detail, which shows it is real |
| 4 | Cost | What does that cost you in a month, in money or hours | A number, even a rough one |
| 5 | Tried | What have you tried so far, and what happened | Past suppliers and why they failed |
| 6 | Doing nothing | If nothing changes in six months, what happens | Urgency, or the lack of it |
| 7 | Outcome | If this were fixed, what would be different, and how would you know | The measure of success |
| 8 | People | Who else would want a say in a change like this | The signer, the users, the blocker |
| 9 | Process and money | How do decisions like this usually get made here, and is there a range in mind | Steps, dates, budget |
| 10 | Timing | Is there a date this needs to work by, and what is driving it | A real deadline |

More questions for each area are in [question-bank.md](references/question-bank.md).

## How to listen
- Ask one question and stop. Count to three before you fill a silence.
- Follow the answer before the script. "Tell me more about that" is often the best question on the call.
- Write their exact words. You will use them in the recap and the proposal.
- Do not describe your service before the say back.
- When they ask the price early, give a range and what moves it, then return to the questions.
- Aim to talk for less than half of the call.

## When it is not a fit
Say so on the call. Name the reason, point them to something that would suit them better if you know one and thank them. A clear no saves both sides weeks.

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
Fill the qualification lines from `lead-qualification` and mark each as known, guessed or unknown. Update the deal with the next step and its date. If a transcript exists, run `sales-call-review`.

## Rules that matter
- No pitch in the first 20 minutes.
- Never end without a next step that has a date and an owner, or a clear no.
- Do not lead the witness. Ask what it costs, do not tell them what it costs.
- Ask before recording and say what the recording is for.
- Do not promise results or prices you have not worked out.
- The plan and the recap are drafts for the person to edit.

## Output format
1. The goal of the call in one sentence and the next step you will propose.
2. The agenda with times.
3. The ten questions, adapted to this prospect, with the unknowns they cover.
4. The three things you most need to learn.
5. The recap template, ready to fill.

## Related skills
`prospect-research` (the brief), `lead-qualification` (BANT and MEDDIC), `account-mapping` (who should be on the call), `objection-handling` (push back during the call), `sales-call-review` (afterwards), `sales-proposal` (when the call goes well).

## Limits
Say what the plan assumes about who attends and how long the call is. Questions are prompts, not a script to read. If the buyer takes the call somewhere useful, go with them.
