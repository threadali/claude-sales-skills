# Pipeline Full · Claude Sales Skills and Agents

Claude Code skills for sales that take you from an empty pipeline to a signed proposal. You get 19 skills and 6 agents for prospecting, lead generation, cold email, LinkedIn outreach, cold calls, discovery calls, objection handling, sales proposals and pipeline reviews. Install once and ask in plain words.

[![License MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-orange.svg)](#install-in-60-seconds)
[![Skills 19](https://img.shields.io/badge/skills-19-brightgreen.svg)](#the-19-sales-skills)
[![Agents 6](https://img.shields.io/badge/agents-6-brightgreen.svg)](#the-sales-agent-team)

**Who it is for.** Founders who sell, freelancers, agency owners, consultants, SDRs and small B2B sales teams who do their own outbound and want Claude to work like a careful salesperson, not a spam machine.

**What you get.**

- A customer profile built from your best and worst customers, with who to leave out
- A prospect list where every row has a source and a reason to make contact
- A short first cold email, usually under 60 words, built on one true observation and checked by a script before you see it
- LinkedIn notes and cold call scripts that sound like a person and stay inside cautious limits
- A discovery call plan with ten questions in order, then a review of the call with talk share and a verdict in words
- Calm replies to "too expensive", "not now" and "send me some information"
- A proposal with three priced options, and a negotiation reply that trades and does not discount
- A pipeline report with coverage, stale deals and one action for each deal
- Sixteen small Python scripts with nothing to install, and nothing sent, posted or dialled without your yes

## Install in 60 seconds

In Claude Code run

```
/plugin marketplace add threadali/claude-sales-skills
/plugin install pipeline-full-sales@pipeline-full-sales
```

Then just ask. "Write a cold email to the owner of this clinic", "Score these leads and tell me who to contact first" or "Review my pipeline for the quarter". Claude picks the right sales skill by itself. You can also call one by name, for example `/pipeline-full-sales:cold-email`.

Already use the [360 Marketing marketplace](https://github.com/threadali/claude-marketing-skills)? Then one line is enough.

```
/plugin install pipeline-full-sales@360-marketing
```

Prefer plain files? Copy the skills and agents into your Claude folder. This works in macOS, Linux and Git Bash on Windows.

```
git clone https://github.com/threadali/claude-sales-skills
mkdir -p ~/.claude/skills ~/.claude/agents
cp -r claude-sales-skills/skills/* ~/.claude/skills/
cp claude-sales-skills/agents/*.md ~/.claude/agents/
```

<details>
<summary>Update or remove</summary>

```
/plugin marketplace update pipeline-full-sales
/plugin uninstall pipeline-full-sales@pipeline-full-sales
```

</details>

## The 19 sales skills

The skills follow one path from the first list to the signed deal, so the output of one is the input of the next.

```mermaid
flowchart LR
  A[Target] --> B[Reach out]
  B --> C[Talk]
  C --> D[Close]
  D --> E[Review the pipeline]
  E --> A
```

### Prospecting and lead generation skills

| Skill | Ask it to |
|---|---|
| `ideal-customer-profile` | Define who to sell to from your best and worst customers, with must haves and exclusions |
| `prospect-list-building` | Build a lead list from public sources with one row per company and a source for every value |
| `buying-signals` | Find the trigger events that mean now and pick the one hook to open with |
| `prospect-research` | Write a one page account brief before a call or a pitch, with every fact sourced |
| `lead-qualification` | Rank leads with a reason for each, run BANT or MEDDIC and say who to contact first |
| `account-mapping` | Work out who decides inside a company and where to start |

### Cold email, LinkedIn and cold call outreach skills

| Skill | Ask it to |
|---|---|
| `cold-email` | Write a first cold email and a three email sequence, then check each draft |
| `linkedin-outreach` | Draft a connection note, a first message and one follow up, with cautious daily limits |
| `cold-call-script` | Write an opener, three questions, a voicemail and lines for the gatekeeper |
| `outbound-cadence` | Plan the touches across email, LinkedIn and phone and print the send dates |
| `cold-outreach-compliance` | Check a campaign against CAN-SPAM, GDPR, PECR, CASL and the Spam Act |

### Discovery call, objection handling and follow up skills

| Skill | Ask it to |
|---|---|
| `discovery-call` | Prepare a 30 minute call with an agenda, ten questions and the recap |
| `sales-call-review` | Review a call transcript against sixty checks for talk share, coverage and what to change |
| `objection-handling` | Draft a calm reply to price, timing, "send me information" and eleven more |
| `follow-up-sequence` | Follow up after a call, a proposal or a silence, and list who is overdue |

### Proposal, negotiation and pipeline skills

| Skill | Ask it to |
|---|---|
| `sales-proposal` | Turn discovery notes into a short proposal with three priced options, or review a draft before it goes out |
| `price-negotiation` | Answer a discount request with a trade and see what a discount costs in profit |
| `red-flag-check` | Screen a prospect or a deal and get a go, caution or stop verdict |
| `pipeline-review` | Total the pipeline, test each deal, weight the forecast, show what slipped and set the week's actions |

## Sixteen scripts that run

Each script uses only the Python standard library and comes with a sample file or a ready command, so you can try it the moment the pack is installed.

| Script | Skill | What it does |
|---|---|---|
| `test_profile.py` | `ideal-customer-profile` | Shows which traits your good customers share and your bad ones lack |
| `check_list.py` | `prospect-list-building` | Finds doubles, missing sources, failed must haves and people who must not be contacted |
| `score_leads.py` | `lead-qualification` | Gives a CSV of leads a rough first order and removes opt outs |
| `check_email.py` | `cold-email` | Checks a draft for length, subject rules, banned phrases, placeholders, links and the ask |
| `compare_drafts.py` | `cold-email` | Finds sentences and subjects repeated across a batch or a sequence |
| `check_note.py` | `linkedin-outreach` | Counts characters and words and spots links, pitches and stock phrases |
| `check_questions.py` | `discovery-call` | Marks questions that lead, hold two parts or can be answered with yes or no |
| `plan_dates.py` | `outbound-cadence` | Prints the send date of every touch, skipping weekends and days off, and the daily load for one sender (4 new people a day unless you change it) |
| `talk_ratio.py` | `sales-call-review` | Counts talk share, questions and the longest turn for each speaker in a transcript |
| `call_points.py` | `sales-call-review` | Points at the turns worth reading, with worries, numbers, pitches and promises |
| `check_reply.py` | `objection-handling` | Checks a reply for arguing, discounts, promises, pressure and length |
| `check_proposal.py` | `sales-proposal` | Checks a proposal for missing parts, promises, open scope, payment sums and a dated next step |
| `price_math.py` | `price-negotiation` | Shows what a discount, a floor or a trade does to your profit |
| `overdue.py` | `follow-up-sequence` | Lists which follow ups are overdue, due today or coming up |
| `pipeline_report.py` | `pipeline-review` | Totals deals by stage, weights the forecast, works out coverage and flags stuck deals |
| `pipeline_checks.py` | `pipeline-review` | Compares two exports and finds slipped dates, vanished deals and deals outside the period |

This is the pipeline report on the sample deal list, unedited.

```
Pipeline as of 2026-01-20

| Stage | Deals | Amount | Chance | Weighted |
|---|---|---|---|---|
| Qualified | 2 | 12,000 | 20 percent | 2,400 |
| Discovery | 2 | 14,000 | 40 percent | 5,600 |
| Proposal | 2 | 32,000 | 60 percent | 19,200 |
| Negotiation | 1 | 9,000 | 80 percent | 7,200 |
| Open total | 7 | 67,000 |  | 34,400 |

Won 2 deals worth 18,500. Lost 3.
Win rate 40 percent of closed deals (2 of 5).
That is a small sample, so treat the win rate as a rough guide.

Target 60,000. Still to win 41,500. Open pipeline covers that 1.6 times.
At your win rate you need about 2.5 times, so coverage is not enough.
The weighted forecast adds 34,400, which would bring the period to 52,900.

Deals that need attention (4 of 7 open)

| Deal | Stage | Amount | What is wrong |
|---|---|---|---|
| Bluepeak Software content retainer | Proposal | 18,000 | Stale, 33 days since contact. Close date passed on 2026-01-10. No next step |
| Tidewater Physio new site | Discovery | 8,000 | Stale, 42 days since contact. No next step |
| Kite Logistics lead tracking | Qualified | 12,000 | No close date |
| Quarry Road Motors ads and pages | Qualified | 0 | No amount |

38,000 of the open pipeline (57 percent) sits in flagged deals.

| Why deals were lost | Count |
|---|---|
| No decision | 2 |
| Chose a cheaper agency | 1 |

The chances per stage are defaults. Replace them with your own history when you have it.
```

## The sales agent team

Six Claude Code subagents that work like a small sales team. Talk to the lead. It plans the job, hands each part to a specialist, checks what comes back and gives you one answer. More in [docs/agent-team.md](docs/agent-team.md).

| Agent | Talk to it when |
|---|---|
| `sales-lead` | A request covers more than one stage and you want one plan and one answer |
| `prospect-researcher` | You need to know who to target, a lead list, an account brief or your leads ranked |
| `outreach-writer` | You need cold emails, LinkedIn notes, a call script, a cadence or a follow up |
| `discovery-call-coach` | You have a call to prepare, a transcript to review or an objection to answer |
| `proposal-writer` | You need a proposal, a risk check on a deal or a reply to a discount request |
| `pipeline-analyst` | You want the pipeline report, the forecast or the list of who is overdue |

## A worked example

One request in plain words, with the pack loaded and nothing else installed. Claude loaded the `cold-email` skill by itself.

```
Write a cold email to Dana, head of people at a 200 person logistics company in the US.
I sell payroll software. The only thing I know is that their careers page has a payroll
administrator ad that says 'must be comfortable fixing spreadsheet errors'. I saw the ad today.
```

The email it returned, unedited.

> **Subject:** your payroll admin ad
> (alternative: spreadsheet errors)

```
Hi Dana,

I saw your payroll administrator ad today. It says the person "must be comfortable fixing spreadsheet errors."

Where do most of those errors start: collecting hours, or calculating pay?

[Your name]
[Company], payroll software
[Postal address]
Not relevant? Reply "no" and I won't email again.
```

And the reason it gave.

> There's deliberately no pitch or meeting request. You know one thing about them, so the email asks about it, and "payroll software" in the signature tells Dana why you're asking. It doesn't claim their process is broken, because the ad doesn't say how bad the errors are or where they come from.

It also listed what to fill in and what to confirm before sending, such as checking that the ad is still live. The checker script gives this draft a pass with two notes, one for the brackets still to fill and one because the first line starts with the sender and not the reader. The whole reply and the checker output are in [docs/examples/cold-email-first-touch.md](docs/examples/cold-email-first-touch.md).

## How it behaves

Every skill restates your brief, works from public sources and your own data, and marks anything it could not check as not checked. Every fact about a prospect carries a source and a date. Drafts stay drafts. Nothing is emailed, messaged, posted, dialled or signed for you. An opt out is final on every channel. A risky tactic such as a bought list or LinkedIn automation gets one plain warning, and then the choice is yours. No skill promises replies, meetings or revenue.

## FAQ

### What are Claude Code skills?

A skill is a folder with a `SKILL.md` file that teaches Claude one job, such as writing a cold email or reviewing a pipeline. Claude reads the short description of every installed skill and loads the full method only when your request matches it. That keeps the context small and the method the same every time.

### Can Claude write cold emails that do not sound like AI?

Yes, when it has a method. The `cold-email` skill opens with one thing it can point to about the company, keeps the first email short, asks one question and then runs a checker that rejects stock phrases, unfilled placeholders, hype words and fake reply threads. A person still reads and sends every email.

### Can Claude find leads for me?

It can build a prospect list from public sources when web search is on. The `prospect-list-building` skill writes the search recipes, collects one row per company and records where each value came from. It is not a contact database. A guessed address is labelled as a guess, and with no web access it gives you the recipes and the template and says that nothing was looked up.

### Is cold email legal?

It depends on where the reader is and who they are, and sometimes on where you are. Some countries let you write first if you are honest about who you are and offer a way out. Others ask for consent before the first email, and some treat sole traders like private people. The `cold-outreach-compliance` skill sorts your list by country, names the official page to read for each one and checks the message and the opt out route. It gives general information and is not legal advice. A qualified lawyer in the reader's country decides.

### Does it send emails or connect to my CRM?

No. It writes drafts and reads files. Export your leads or deals from HubSpot, Pipedrive, Salesforce or a spreadsheet as a CSV, name the columns the way the skill lists them, and the scripts do the rest. If you already use a connector for your CRM in Claude, the skills work alongside it.

### How is this different from an AI SDR tool?

An AI SDR sends for you at volume. This pack does the opposite. It helps you choose fewer companies, write one specific message to each and approve every send yourself. It also covers what comes after the reply, which is the discovery call, the proposal, the negotiation and the pipeline.

### Will it automate LinkedIn?

No. Automated sending can break the LinkedIn user agreement and get an account restricted. The `linkedin-outreach` skill writes the notes and a person sends them by hand, inside cautious daily limits.

### What is the difference between a skill and an agent?

A skill is a method that Claude follows inside your current conversation. An agent, also called a subagent, is a separate worker with its own role, tools and context that reports back when it is done. The 6 agents here use the 19 skills, so you can work either way.

### Do I need to install anything for the scripts?

Only Python 3. The sixteen scripts use the standard library and read plain CSV or text files.

### Does it work outside Claude Code?

The skills are plain Markdown in the open Agent Skills format, so other tools that read `SKILL.md` folders can use them. The plugin commands and the agents need Claude Code.

### Is it free?

Yes. Everything here is under the MIT licence. You only need your own Claude plan.

## More Claude skills like these

All sets install the same way and work together. The hub that lists them all is [360 Marketing · Claude Skills](https://github.com/threadali/claude-marketing-skills).

| Skill set | What it helps with |
|---|---|
| [Inbox Ready](https://github.com/threadali/claude-email-marketing) | Email marketing and deliverability |
| [Human Touch](https://github.com/threadali/claude-copywriting) | Copywriting that reads like a person |
| [Feed Worthy](https://github.com/threadali/claude-social-media) | Social media content for LinkedIn, X, Facebook and Reddit |
| [SEO Agency Autopilot](https://github.com/threadali/claude-seo-agency) | Running an SEO agency day to day, from intake to reporting |
| [Converted](https://github.com/threadali/claude-cro) | Conversion rate optimisation |
| [Measured](https://github.com/threadali/claude-tracking-analytics) | Analytics and tracking |
| [Page One](https://github.com/threadali/claude-seo-skills) | SEO audits, keyword research, topical maps and content briefs |
| [Answerable](https://github.com/threadali/claude-aeo) | Getting cited by ChatGPT, Perplexity and Google AI Overviews |
| [Click Magnet](https://github.com/threadali/claude-ads-skills) | Google Ads and Meta Ads |
| [Press Worthy](https://github.com/threadali/claude-digital-pr) | Digital PR and earned coverage |
| [Scroll Stopper](https://github.com/threadali/claude-video-skills) | Short video |
| [Ship It](https://github.com/threadali/claude-web-dev) | Building and shipping websites and apps |
| [Pixel Perfect](https://github.com/threadali/claude-design-skills) | Design |
| [Fast Lane](https://github.com/threadali/claude-page-speed) | Web performance and Core Web Vitals |
| [Locked Down](https://github.com/threadali/claude-website-security) | Security |

## Why I built this

I run an SEO and marketing agency, and winning clients is the part of the work nobody teaches you. Most sales tools help you send more. My team works the other way. Know exactly who you sell to, open with one true thing you noticed, ask before you pitch and never send what you would not want to receive. I wanted Claude to sell the same way, so what it hands back is something you would be glad to put your name on.

## Contributing

Ideas and fixes are welcome as issues or pull requests. Please follow the [Contributor Covenant](https://www.contributor-covenant.org/). Report security problems privately through GitHub security advisories. To check the repo before a pull request run `python scripts/validate.py` and `python scripts/check_triggers.py`.

## Credits

Made by Ali Sheikh. [Website](https://rankarrow.com) · [LinkedIn](https://www.linkedin.com/in/thread-ali/) · [YouTube](https://www.youtube.com/@AliSheikhSEO) · [Facebook](https://www.facebook.com/AliSheikhSEO/)

**License** [MIT](LICENSE)
