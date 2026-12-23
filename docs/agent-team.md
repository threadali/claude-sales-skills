# The sales agent team

Six Claude Code agents that work like a small sales team. You talk to the sales lead. The lead plans the work, hands each part to the right specialist, checks what comes back and gives you one result. Nothing is sent, posted, called or signed without your approval.

| Agent | Does | Skills it uses |
|---|---|---|
| `sales-lead` | Plans, hands off, checks and reports back | all, through the team |
| `prospect-researcher` | Works out who to target and finds them | ideal-customer-profile, prospect-list-building, buying-signals, prospect-research, account-mapping, lead-qualification |
| `outreach-writer` | Drafts emails, LinkedIn notes, call scripts and follow ups | cold-email, linkedin-outreach, cold-call-script, outbound-cadence, follow-up-sequence, cold-outreach-compliance |
| `discovery-call-coach` | Prepares calls and reviews them | discovery-call, sales-call-review, objection-handling |
| `proposal-writer` | Writes proposals and negotiation replies | red-flag-check, sales-proposal, price-negotiation, objection-handling |
| `pipeline-analyst` | Reports on the pipeline and what is overdue | pipeline-review, follow-up-sequence, lead-qualification |

## How a job flows
1. You ask the lead, for example "find me ten dental groups in Texas and draft the first email to the best three".
2. The lead restates the brief in five lines and plans the tasks.
3. Each specialist gets a short brief with the goal, the inputs, the scope and what done looks like.
4. The lead checks each result and sends back anything with a gap.
5. You get one answer with the conclusion first, then the drafts or the plan, then the open questions with a recommended answer for each.

## How to start it
Run Claude Code with the lead as the main agent, then ask in plain words.

```
claude --agent pipeline-full-sales:sales-lead
```

You can also name an agent in a normal session, for example "use the pipeline analyst to review deals.csv".

## Rules every agent follows
- Agents draft. You approve and send. No agent emails, messages, calls, posts or signs anything.
- Public sources only, with a source and a date for every fact. A guess is labelled as a guess.
- No invented signals, results, testimonials or deadlines, and no promised outcomes.
- An opt out is final on every channel.
- A request for a risky tactic gets one plain warning with the reason, and then the decision is yours.
