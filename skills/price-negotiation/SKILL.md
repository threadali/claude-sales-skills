---
name: price-negotiation
description: Handle a price or scope negotiation without giving your margin away. Finds the real constraint, sets your walk away point before you reply, offers trades such as a smaller scope, a longer term or faster payment in place of a discount, shows what a discount costs in profit and drafts the reply. Use when a buyer asks for a discount or a lower price, says a competitor is cheaper, pushes back on a quote, wants more for the same money or sends a counter offer, or when preparing for a pricing, procurement or contract conversation.
metadata:
  version: 1.0.0
---

# Price negotiation

A discount for the same scope teaches the buyer to ask again. This skill finds out what is really behind the request, works out what you can trade and drafts a reply that protects both the deal and the margin.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) for winning agency clients.

## Ground rules, never broken
- Trade, do not give. Every change in price comes with a change in scope or terms.
- No bluffing about other buyers, deadlines, costs or a boss who does not exist.
- The floor is private. It never appears in a draft, a shared file or a comment the buyer could open.
- Never make two offers in a row. Wait for theirs.
- Never invent a cost, a margin or a rival's price. Mark what is missing and ask.
- The reply is a draft. The person decides what to offer and sends it.
- Ask first before any offer that changes payment terms, ownership, liability or the length of the contract. Those outlive the price.

## Before you start (restate in five lines)
1. What the buyer asked for, in their exact words, and who asked.
2. The quote and the scope it covers.
3. Your floor. The lowest price, the scope limit and the payment terms you will accept.
4. What you can trade, and what you want in return.
5. Any deadline, and whether it is real.

Ask only when the answer changes the reply.

| Question | Why it matters | If nobody answers |
|---|---|---|
| What does the work cost you, with your own hours | Without it nobody knows what a cut takes | Use the margin table below and say the margin is assumed |
| What is the lowest you would accept for this same scope | It decides whether there is anything to discuss | Draft a trade that keeps the price, and list the floor as open |
| Have you already offered them something | A second cut follows a different path | Read the thread. If it is not there, ask |

## Where the facts come from
1. **The buyer's message**, word for word, for what was asked. "Can you do better" is not a number.
2. **The quote and the scope as sent**, not the draft on your drive.
3. **Your own time records and supplier prices** for the cost. A guess is marked as a guess.
4. **The rival quote itself**, when they share it. What they say about it is a claim until you see it.

When the thread and the notes disagree on what was offered, show both and ask. Never pick the kinder one.

## Which conversation is this

| Case | Start with | Watch for |
|---|---|---|
| "Can you do it for less", no number | The question about what is behind it | Naming a figure first. Let them name it |
| A counter offer with a number | The sums, then one trade | Meeting in the middle, which rewards a low first number |
| "We have a cheaper quote" | A like for like table | Attacking the rival |
| More work for the same price | A swap or a price for the extra | A friendly yes that nobody writes down |
| A buying department steps in | Who decides and what they are measured on | New terms that arrive late, such as 90 days to pay |
| A renewal with a request to pay less | What they used, what changed, what they would lose | Treating it as a new sale. You have a record to show |
| You want to raise a price | Early notice, the reason and a choice | An apology, or a long list of your own costs |
| They already said yes, then asked | Hold. The deal was made at the first price | Reopening the whole scope |

## The method
1. **Do not answer on the spot.** Thank them and say when you will come back. The same day is fine.
2. **Find the real constraint.** Use the ask step from `objection-handling`. A fixed budget, doubt about the result, an approval limit, a cheaper quote, or habit. The table below shows how to tell them apart.
3. **Write down your walk away point** before you reply. Decide it alone, not during the call. Price, scope and payment terms each have one.
4. **Write down what happens if you lose it.** The next best use of the same weeks. A full diary and an empty one lead to different floors, and it is better to know which you have.
5. **Work out what a discount would cost** with the script or the table.
6. **Choose a trade** that fits the constraint, and cost it. A trade that saves you nothing is a discount in disguise.
7. **Make one offer** in the form "if you can do this, then I can do that". Give the reason.
8. **Wait for their answer.** Do not improve your own offer while they are thinking.
9. **Go through the checks** in [negotiation-checks.md](references/negotiation-checks.md), forty eight lines, before the reply leaves and again before you agree.
10. **Put what was agreed in writing the same day.** Price, scope, what came out, terms, the date it holds until.

## Tell the constraint from the words

| They say | It may be | Ask |
|---|---|---|
| "Our budget is 7,000" | A fixed limit, or an opening | "Is that the limit for this quarter, or for the whole project?" |
| "It is a lot of money" | Doubt about the result | "What would it need to bring in for this to feel safe?" |
| "I can sign up to 5,000" | An approval limit | "Would two stages, each under that, be proper on your side?" |
| "Someone else is half the price" | A real option, or a test | "Could we put the two scopes side by side?" |
| "What is your best price" | Habit | "That is the price for this scope. Is there a part you could do without?" |
| "Procurement needs to see a saving" | They must show movement | "What counts as a saving for them, price only, or terms too?" |
| Silence after the number | They are thinking | Nothing. Let them speak first |

Splitting work to pass under an approval limit is only right when their own rules allow it. Ask, and let them check.

## What a discount costs in profit

| Your margin | 10 percent off | 15 percent off | 20 percent off |
|---|---|---|---|
| 30 percent | A third of the profit gone | Half gone | Two thirds gone |
| 40 percent | A quarter gone | Over a third gone | Half gone |
| 50 percent | A fifth gone | Under a third gone | Two fifths gone |

The cost of doing the work stays the same, so every point of discount comes straight out of profit.

For your own figures, run the script from this skill's folder. Use `python3` where `python` is not found.

```
python scripts/price_math.py --price 9000 --cost 5400 --ask 7000 --floor 8400 --trade "No landing pages,7200,4100" --trade "Full scope and a free report month,9000,5700"
```

The output, as printed.

```
| Option | Price | Cost | Profit | Margin | Profit against the quote |
|---|---|---|---|---|---|
| The quote | 9,000 | 5,400 | 3,600 | 40 percent |  |
| Same scope at their price | 7,000 | 5,400 | 1,600 | 23 percent | -56 percent |
| Same scope at your floor | 8,400 | 5,400 | 3,000 | 36 percent | -17 percent |
| No landing pages | 7,200 | 4,100 | 3,100 | 43 percent | -14 percent |
| Full scope and a free report month | 9,000 | 5,700 | 3,300 | 37 percent | -8 percent |

They ask for 2,000 off, which is 22 percent of the price and 56 percent of the profit.
At that price you need 2.2 jobs like this to earn what one earns at the quote.
To keep the same margin at their price, the work must cost 1,200 less.
Their price is below your floor.
Sums only. Check that the cost holds every hour, your own included.
```

Use `--margin 40` in place of `--cost` when only the margin is known. This table is for you. It never goes to the buyer.

How to read it.

| What the sums show | What to do |
|---|---|
| Their price is above your floor | You still trade. Being able to afford a cut is no reason to give one |
| Their price is between your cost and your floor | Smaller scope, or a polite no at this scope |
| Their price is below your cost | Say it cannot be done at that figure and show what can |
| A trade earns more than the quote | Check the cost again. If it holds, lead with it |
| Two trades earn about the same | Offer the one that is easier to deliver |

## What to trade in place of a discount

| They want | The constraint is often | Offer this trade |
|---|---|---|
| A lower total | A fixed budget | A smaller scope that fits the budget, with the rest as a later phase |
| A percentage off | Habit, or a test | The same price, or a small change in return for something of value to you |
| To match a cheaper quote | A real alternative | A like for like comparison of scope, then a price for the smaller scope if that is what they need |
| More for the same price | Scope creep | A swap. The new item in, another one out, or the extra priced on its own |
| To pay on results | Doubt about the result | Milestone payments, or a starter project with an exit |
| Longer payment terms | Cash flow | Agree, with a price that reflects it, or a small saving for paying up front |
| A decision this week at a lower price | Pressure | A real reason to move fast, such as a start date you can hold until Friday |

Things you can ask for in return. A longer commitment, payment up front, a faster decision, a case study they approve, an introduction, fewer meetings or revision rounds, a start date that suits your calendar.

Price each one before you accept it.

| You get | What it is worth to you | Only take it when |
|---|---|---|
| Payment up front | The cost of waiting and the risk of not being paid | The refund terms are written down |
| A longer commitment | Fewer weeks spent selling | The notice period holds for both sides |
| Fewer rounds or meetings | The hours, at your cost | Somebody will say no to the extra round |
| A later start | A gap filled that would have been empty | The date is fixed, not "when you are free" |
| A case study | Something to show the next buyer | They agree to the wording and the name in writing |
| An introduction | One conversation, not a sale | They name the person now |

"There will be a lot more work after this" is a hope. Take it as a volume price that starts when the volume does.

## How you move
- Make concessions small and make each one smaller than the last. Large equal steps tell the buyer to keep going.
- Give the reason with the number. "Without the landing pages it takes eight days less" can be checked. "As a favour" cannot.
- Settle the whole list before you settle any item. "Is there anything else besides the price" comes first, or the next request arrives after your last concession.
- Say a price and stop. The explanation after it sounds like doubt.
- Stay friendly. The person across the table may be the customer for years.
- Know the point where you say no, and say it politely when you reach it.
- Run `red-flag-check` before agreeing to anything unusual.

## If you have already given too much, smallest first
**Today**
1. Stop. Do not add another concession to close it.
2. Write down what was offered, to whom and until when.
3. If nothing is agreed yet, attach the missing half. "The 8,000 was for a start this month and payment up front."

**Before the signature**
4. Take scope out until the sums work, and say openly that you did the sums again.
5. Put an end date on the special price, with the full price printed beside it.

**After the signature**
6. Deliver what you promised. A cut you regret is not theirs to pay for.
7. Track the real hours, so the next price rests on facts.
8. Name the standard price well before the renewal, not at it.

**Needs approval**
9. Withdrawing an offer the buyer has already accepted. Take legal advice first.

## Worked example
The buyer wrote "We like option two. Can you do it for 7,000 instead of 9,000?"

```
Hi Sara,

Thank you, I am glad option two is the one.

I would rather not cut corners on the work, so I cannot do the same scope
for 7,000. Two ways to get close.

1. Keep everything except the ad landing pages, which brings it to 7,200.
   We can add them later.
2. Keep the full scope at 9,000, paid 50 percent up front, and I will add
   the first month of reporting at no charge.

Is the 7,000 a fixed budget, or is it more about being sure the form pays
back first? That would tell me which of the two fits better.

Maya
```

It holds the price for the scope, offers a smaller scope and a trade, and asks for the real constraint. The two options are the two trades in the script output above, and the floor of 8,400 is nowhere in the message.

What comes next depends on the answer.

| Sara replies | Then |
|---|---|
| "7,000 is all we have this year" | Option one, with 200 more taken out of the scope, or a second stage billed next year |
| "Jon is not sure it will pay back" | A first stage with its own result. The price was never the problem |
| "The other agency said 6,500" | Ask to compare scopes. Do not match |
| "Just do 8,000 and we sign today" | "I can hold a start on Monday for you. The price for this scope is 9,000, and option one is 7,200" |
| "Then we have to pass" | "I understand. The offer stands until the 30th, and I am glad to help if things change" |

## Illustration
Picture a made up furniture shop where the price rests on a trade. The customer collects and builds the furniture, and delivery or assembly can be bought on top. Nobody asks for the assembled wardrobe at the flat pack price.

Do the same with a service. Say what the buyer does in the lower priced version, such as writing the text or loading the products, and what it costs to have you do it. The lower price then has a reason, and the full price is still true.

## Pass criteria
- [ ] The buyer's words are quoted, and the constraint is marked known or guessed.
- [ ] The floor was set before the draft was written, and it is not in the draft.
- [ ] The sums use the person's own cost or margin, or say that it is assumed.
- [ ] Every lower price comes with less scope or better terms.
- [ ] The draft makes one offer or one clear choice of two, and asks one question.
- [ ] Nothing in it is a bluff, and each date is real.
- [ ] The rest of the list was asked for before the price moved.
- [ ] There is a line for what happens if they say no.
- [ ] The written summary will match the words of the deal.

Read the draft as the buyer's boss. It should look fair and firm, never annoyed.

## Output format
1. What they asked, and the most likely constraint, marked as a guess.
2. The question to ask first.
3. Your walk away point, as given by the person. Mark this block private.
4. Two trade options with what each costs you, from the script table.
5. The reply draft, usually under 120 words.
6. What to do if they say no, and the three most likely answers with a next line for each.
7. **Still open.** Costs that were assumed, the rival quote if you have not seen it, and anything a lawyer should read.

## Related skills
`objection-handling` (find the concern), `sales-proposal` (the options you are negotiating), `red-flag-check` (unusual terms), `follow-up-sequence` (after you reply), `pipeline-review` (update the amount and the close date).

## Limits
Say that the profit table assumes your costs do not change with the price. Say that this covers commercial terms and is not legal advice on a contract. The person knows their costs and their floor. This skill does not.
