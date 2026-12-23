---
name: cold-email
description: Write B2B cold emails that get replies. Produces a first email built on one true observation about the prospect, a three email sequence with a new angle each time, subject lines and a pre send check for length, banned phrases, placeholders and spam tells. Use when asked to write a cold email, a prospecting or outreach email, a cold email sequence or template, to fix or review a cold email that gets no replies, to write subject lines for outreach, or to personalise emails for a list. Use it even for one short email, because it runs the checker script on the draft.
metadata:
  version: 1.0.0
---

# Cold email

A cold email earns a reply when it is short, true and about the reader. This skill writes the first email from one observation, plans two follow ups that each add something, and checks every draft before a person approves it.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) for winning agency clients.

## Before you start (restate in five lines)
1. The reader. Name, role and company.
2. The one signal to open with, its link and whether you saw it yourself. With none, run `buying-signals` first.
3. What you sell and the proof you can honestly claim.
4. The sender's real name, role and usual tone.
5. The reader's country, because the rules differ. See `cold-outreach-compliance`.

## The sequence

| Email | Job | Length | When |
|---|---|---|---|
| 1. Observation | One true thing you noticed and one easy question. No offer | 25 to 45 words, 60 at most | Day 1 |
| 2. Angle | Why it matters to them, with one fact or a small proof. One small ask | About 50 words, 75 at most | Five working days later, same thread |
| 3. Close the loop | A last short note. Say you will stop and leave the door open | About 30 words | Five more working days, same thread |

Three unanswered emails is the limit. After that the lead moves to nurture.

## The method
1. **Choose one signal** that you saw yourself. No verified signal means no email yet.
2. **Pick one frame** from the table below and stay inside it.
3. **Open with them.** The first line says what you noticed. It does not introduce you.
4. **Make one ask** that takes one line to answer. A question beats a meeting request in the first email.
5. **Write the subject.** Two to five words, lowercase, no punctuation, true to the content.
6. **Sign with a real name and role.** Add the address and opt out line that the reader's country requires.
7. **Run the checker** and fix every line marked FIX.
8. **Apply the paste test.** Any sentence that could go to another company unchanged gets cut.
9. **Show the draft** with the signal, its source and the status "needs approval". Nothing is sent by this skill.

## Frames

| Frame | Shape | Use it for |
|---|---|---|
| Observation and question | What I saw. One question about it | Email 1 |
| Problem, cost, fix | The problem. What it costs. How it gets fixed, in one line | Email 2 |
| Before, after, bridge | Where they are. Where they could be. The small step between | Email 2 |
| Close the loop | I will stop here. One line of value. The door stays open | Email 3 |

One frame per email. Mixing two makes it long.

## Subject lines

| Works | Fails | Why |
|---|---|---|
| booking page on mobile | Quick Question! | Vague, capitalised, shouting |
| your coordinator role | Re: our call | A fake thread |
| austin form step two | Boost your revenue 10x | Hype and a promise |

## Check every draft
Save the draft as a text file. The first line is `Subject:` followed by the subject. Put the sender's name, postal address and opt out line under a line that holds only `--`, so the checker does not count them as part of the message. Then run the checker from this skill's folder. Use `python3` where `python` is not found.

```
python scripts/check_email.py assets/sample-good.txt
```

The output for the sample draft, as printed.

```
Subject  "booking page on mobile"
Body     42 words
Footer   4 lines, not counted

| Check | Result | Detail |
|---|---|---|
| Subject length | OK | 4 words, aim for 2 to 5 |
| Subject case | OK | lowercase |
| Subject punctuation | OK | none |
| Body length | OK | 42 words |
| Banned phrases | OK | none found |
| Unfilled placeholders | OK | none |
| Links | OK | 0 |
| One clear ask | OK | 1 question |
| Exclamation marks | OK | 0 |
| Plain text | OK | plain |
| About them | OK | you and your 2, I and we 0 |
| Opening line | OK | Opens with them |

Result: PASS. 0 to consider. A person still reads and approves it before it is sent.
```

The same check on `assets/sample-bad.txt` ends with a result line that says FIX 9 problems before approval, and it names 13 banned phrases. For a later email in the thread add `--followup` and `--max-words 75`. The phrase list is plain text in [banned-phrases.txt](references/banned-phrases.txt), so add your own.

With no shell, check by hand against the same list. Word count, subject rules, banned phrases, placeholders, links, one ask, plain text.

## A worked sequence
Three emails to the owner of a made up dental group, from a made up studio. The signal was seen on the day of writing.

```
Subject: booking page on mobile

Hi Sara,

Your Google listing sends people to a booking page that asks for 14 fields
on a phone. Three recent reviews mention giving up and calling.

Is the long form there on purpose, or is it something you would want shorter?

--
Maya
Fieldnote Studio
12 Example Street, Austin, Texas
Not for you? Reply "no thanks" and I will not write again.
```

```
Hi Sara,

One more detail on the booking form. Your search ads for "emergency dentist
Austin" land on that same page, so the clicks you pay most for meet the
longest form.

We shortened a form like this for a clinic group last year. Would a two line
summary of what we changed be useful?

Maya
```

```
Hi Sara,

I will stop here so I do not crowd your inbox. If the booking form comes up
again, the offer of a short summary stands.

Maya
```

## What to write in place of the usual lines

| In place of | Write |
|---|---|
| A greeting about their wellbeing | The thing you noticed |
| Who you are and what your company does | Nothing in email 1. One sentence in email 2 |
| Praise for their work | One specific page, post or number |
| "Just following up" | One new fact or angle |
| A meeting request as the only ask | One question they can answer in a line |
| A deadline that is not real | No deadline |

## Sending basics
- Plain text, no images, no tracking pixel and no link in email 1.
- Send from a real mailbox that a person reads, on a domain with SPF, DKIM and DMARC set up.
- Start with 10 to 20 new people a day per mailbox and raise it only while replies stay healthy.
- Mid week mornings in the reader's time zone are a sensible first guess. Your own reply log decides after that.

## Rules that matter
- Never invent a signal, a result, a client name or a mutual contact.
- No fake reply threads and no false urgency.
- The first line of email 1 is written for one company. A merge field is not a first line.
- An opt out ends contact on every channel at once. Keep the address on the opt out list.
- Say so honestly if someone asks whether a message was written with AI.
- A person reads and approves every email before it is sent.

## Output format
1. The email or the three email sequence, each in a code block, with word counts.
2. Two subject options for email 1.
3. The signal used, its link, the date seen and what was assumed.
4. The checker result for each draft.
5. Status "needs approval" and the fields the person should edit.

## Related skills
`buying-signals` (the observation), `prospect-research` (the brief), `outbound-cadence` (dates and channels), `linkedin-outreach` and `cold-call-script` (the other channels), `follow-up-sequence` (after they reply), `cold-outreach-compliance` (what the footer needs).

## Limits
Say that no email can promise a reply and that word limits are starting points. Say which facts in the draft you checked and which the sender must confirm. The checker reads text. It cannot tell whether a claim is true.
