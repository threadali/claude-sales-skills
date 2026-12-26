# Worked example. A first cold email from one job ad

One request in plain words, with this pack loaded in Claude Code and nothing else installed. Claude loaded the `cold-email` skill by itself. The reply is shown as it came back, unedited. The model was Claude Sonnet. The company and the person in the request are made up.

## The request

```
Write a cold email to Dana, head of people at a 200 person logistics company in the US.
I sell payroll software. The only thing I know is that their careers page has a payroll
administrator ad that says 'must be comfortable fixing spreadsheet errors'. I saw the ad today.
```

## The reply

**Subject:** your payroll admin ad
(alternative: spreadsheet errors)

```
Hi Dana,

I saw your payroll administrator ad today. It says the person "must be comfortable fixing spreadsheet errors."

Where do most of those errors start: collecting hours, or calculating pay?

[Your name]
[Company], payroll software
[Postal address]
Not relevant? Reply "no" and I won't email again.
```

There's deliberately no pitch or meeting request. You know one thing about them, so the email asks about it, and "payroll software" in the signature tells Dana why you're asking. It doesn't claim their process is broken, because the ad doesn't say how bad the errors are or where they come from.

If you'd rather state the offer, add this after the question. Use it only if it's true of your product:

> I sell payroll software meant to cut that kind of manual fixing.

**Before sending:** fill in the three bracketed fields, and check that the ad is still live and the quote matches word for word. If you send it after today, change "today" to the day you saw it. US rules require the postal address and a way to opt out.

I checked the length and wording by hand; the automated email checker didn't run because the command wasn't approved. I can also write the two follow-ups if you want them.

**Added on review, 2026-12-26.** US rules also want the message to be clear that it is an ad or a sales message, and the draft above does not say so. The footer needs a line such as "This is a sales email". See [official-sources.md](../../skills/cold-outreach-compliance/references/official-sources.md). This is general information, and a qualified lawyer in the reader's country decides.

## The checker on that draft

In this run the test settings did not approve the shell command, so Claude checked the draft by hand and said so, which is what the skill tells it to do when there is no shell. This is what the checker prints for the file Claude wrote.

```
python scripts/check_email.py email.txt
```

```
Subject  "your payroll admin ad"
Body     31 words
Footer   4 lines, not counted

| Check | Result | Detail |
|---|---|---|
| Subject length | OK | 4 words, aim for 2 to 5 |
| Subject case | OK | lowercase |
| Subject punctuation | OK | none |
| Body length | OK | 31 words |
| Banned phrases | OK | none found |
| Unfilled placeholders | OK | none |
| Footer to fill in | NOTE | Fill before sending: [Your name], [Company], [Postal address] |
| Links | OK | 0 |
| One clear ask | OK | 1 question |
| Exclamation marks | OK | 0 |
| Plain text | OK | plain |
| About them | OK | you and your 1, I and we 1 |
| Opening line | NOTE | It opens with the sender. Open with what you noticed about them |

Result: PASS. 2 to consider. A person still reads and approves it before it is sent.
```

No problems and two notes. The brackets in the footer are for the sender to fill in. The message opens with "I saw", and the method prefers to open with the reader, for example "Your payroll administrator ad says".
