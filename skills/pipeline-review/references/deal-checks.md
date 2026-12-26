# Deal checks

Fifty six checks for a pipeline review. Sections A, B and G look at the list. Sections C to F look at one deal at a time, so start with the flagged and the largest deals. Each line names what to look for, what counts as a fault and the smallest fix. A fault needs a row, a value and its date.

## A. Is the list usable

- [ ] **A1. Every open deal has an amount.** Fault, zero or blank past the first stage. Fix, ask for the range given on the call. With no range, the deal goes back to the first stage.
- [ ] **A2. Amounts mean the same thing.** Fault, yearly value on one row and a monthly fee on another. Fix, pick one basis, such as first year value, and restate the rest.
- [ ] **A3. One currency.** Fault, signs were stripped in the export and mixed currencies are added together. Fix, convert with one rate, written in the notes with its date.
- [ ] **A4. No duplicates.** The script compares the first two words of each name. Fault, one buyer listed twice for the same project. Fix, keep the row with the latest contact and mark the other as a duplicate, never delete it without asking.
- [ ] **A5. A renewal is not a new deal.** Fault, renewals sit in the new business total and lift the win rate. Fix, report them on their own line.
- [ ] **A6. Last contact is contact.** Fault, an email you sent, a note or a CRM update counts as activity. Fix, use the last date the buyer replied, spoke or showed up.
- [ ] **A7. No contact in the future.** Fault, a booked meeting is logged as the last activity, so the deal looks fresh. Fix, move it to next step.
- [ ] **A8. Every open deal has an owner.** Fault, "team" or someone who left. Fix, name one person today.
- [ ] **A9. Lost deals are in the file.** Fault, the export holds open deals only, so no win rate can be worked out. Fix, export closed deals for at least two sales cycles.
- [ ] **A10. Nothing vanished.** Compare with the last list. Fault, a deal is gone with no outcome. Fix, put it back as lost, with the reason.

## B. Are the totals honest

- [ ] **B1. Only deals that can close in the period count.** Run the script with `--period-end`. Fault, coverage uses deals dated after the period or with no date. Fix, state coverage twice, for all open deals and for the period.
- [ ] **B2. The win rate matches its use.** Fault, a rate by count is applied to money when the large deals are the ones that are lost. Fix, work out both. Won count over closed count, and won value over closed value. Use the lower.
- [ ] **B3. The win rate has enough behind it.** Fault, a firm forecast from five closed deals. Fix, say how many deals it rests on and give a range.
- [ ] **B4. One deal does not carry the total.** The script marks any deal at 30 percent or more. Fault, the forecast fails if that deal slips. Fix, give the forecast with and without it.
- [ ] **B5. The stage chances are yours.** Fault, defaults kept for years. Fix, for each stage, count the deals that ever reached it and the share that were won.
- [ ] **B6. Time is left to win it.** Compare the usual sale length with the days left. Fault, a new deal is counted for a period that ends sooner than a sale takes. Fix, move it to the next period.
- [ ] **B7. Weighted is not a promise.** Fault, a weighted 9,600 for one 12,000 deal is read as money expected. It will be 12,000 or nothing. Fix, with fewer than about ten open deals, go deal by deal.
- [ ] **B8. The target is one number.** Fault, target in revenue and pipeline in contract value. Fix, convert one, and say how.

## C. Is the stage earned

- [ ] **C1. Qualified.** The buyer named a problem and answered at least once. Fault, a name on a list or a download. Fix, back to the lead list.
- [ ] **C2. Discovery.** A call took place and you can state the problem, its cost and who decides. Fault, one of the three is blank. Fix, keep the stage and make the blank the next step.
- [ ] **C3. Proposal.** The signer has the proposal and has reacted to it. Fault, it was emailed to a contact who said thanks. Fix, back to discovery until a walk through is booked.
- [ ] **C4. Negotiation.** They said yes to the plan and only price or terms are open. Fault, the talk is about price because the value was never agreed. Fix, back to proposal, and see `price-negotiation`.
- [ ] **C5. Won.** Signed. Fault, a verbal yes. Fix, keep it in negotiation with the signature date as the next step.
- [ ] **C6. No stage was skipped.** Fault, qualified to proposal in one move. Fix, list what discovery should have found and ask for it.
- [ ] **C7. A stage set by the buyer's act.** Ask "what did the buyer do that put it here". Fault, the answer starts with "I sent" or "I feel". Fix, move it back to the last stage the buyer earned.

## D. Is it moving

- [ ] **D1. A next step exists.** Fault, blank. Fix, agree one this week or close the deal.
- [ ] **D2. It has a day.** Fault, "follow up", "waiting for budget". Fix, turn it into something you do on a day, such as "call Priya on Thursday for the budget figure".
- [ ] **D3. The buyer knows about it.** Fault, the next step is a private reminder. Fix, send two times and get a yes to one.
- [ ] **D4. Contact is recent for its stage.** Two weeks is the default for stale. Late stages should be warmer, ideally a week or less. Fix, contact today with something new in it.
- [ ] **D5. It is not older than your wins.** Compare its age with the usual length of the sales you won. Fault, twice as old and still open. Fix, ask what changed, and close it if nothing has.
- [ ] **D6. The close date has not slipped twice.** Compare with earlier lists. Fault, two moves with no reason from the buyer. Fix, clear the date, ask for theirs and drop the deal from the period.
- [ ] **D7. The date is not a placeholder.** The script marks month ends. Fault, five deals on the same last day. Fix, "what needs to happen on your side, and by when", then set the date from the answer.
- [ ] **D8. Something changed since last week.** Fault, contact was made and nothing moved, two reviews in a row. Fix, change the person or the question, not the wording of the reminder.

## E. Can it be won

- [ ] **E1. The signer is known and has been spoken to.** Fault, "she will sell it internally". Fix, offer a one page summary to forward and ask for 15 minutes with the signer.
- [ ] **E2. More than one contact.** Fault, one person, and a deal large enough to need three. Fix, see `account-mapping`, and ask your contact who else is affected.
- [ ] **E3. The problem has a cost in the buyer's words.** Fault, only your estimate. Fix, ask the cost question before the next price conversation.
- [ ] **E4. A reason to act now.** Fault, no date and no trigger. Fix, "what happens if this waits until next quarter". If the answer is nothing, lower it or let it go.
- [ ] **E5. The rival is known, and doing nothing counts as one.** Fault, "no competition". Fix, ask what else is being considered, including leaving it alone.
- [ ] **E6. Their steps are known.** Legal, security, supplier set up, purchase order. Fault, close date set without them. Fix, write the steps with days next to each and count back from the date.
- [ ] **E7. The buyer has done something.** Sent data, brought a colleague, answered fast. Fault, all the effort is yours. Fix, ask for one small job. No reply is an answer.
- [ ] **E8. No open risk that was never raised.** Late payment, unclear scope, a method you should not use. Fix, run `red-flag-check`.

## F. The conversation with the seller

- [ ] **F1. Ask for the last thing the buyer said.** Fault, the seller gives an impression. Fix, ask for the words or the email.
- [ ] **F2. Ask what would make this deal lose.** Fault, "nothing". Fix, name the missing item from section E.
- [ ] **F3. One outcome per deal.** Advance, check or close. Fault, "keep an eye on it". Fix, pick one of the three before moving on.
- [ ] **F4. Good news is checked too.** Fault, only flagged deals are discussed and the largest healthy one falls through. Fix, two questions on the top deal every week, who signs and what is left.
- [ ] **F5. Help is offered.** Fault, the review only collects status. Fix, "what would you like someone else to do on this one".

## G. Losses and new deals

- [ ] **G1. Every loss has a reason.** The script lists the blanks. Fix, ask the buyer within a week, "what decided it for you".
- [ ] **G2. The reason came from the buyer.** Fault, the seller writes "price" for everything. Fix, mark each reason as said by the buyer or guessed by the seller.
- [ ] **G3. Price is tested.** Fault, "price" on a deal where no cost was ever found. Fix, record it as value not shown.
- [ ] **G4. The stage of the loss is noted.** Fault, most losses happen after the proposal and nobody noticed. Fix, note the last stage reached. Late losses point at discovery and access to the signer. Early ones point at targeting.
- [ ] **G5. No decision is its own group.** Fault, silent deals stay open for months. Fix, close them after the last follow up and count them.
- [ ] **G6. Wins are read as well.** Ask what the last three wins had in common, such as source, size, trigger and who signed. Fix, send it to `ideal-customer-profile`.
- [ ] **G7. Enough new deals arrive.** Count the deals added since last time. Fault, none for two weeks while everyone works on closing. Fix, protect time for outreach before the gap shows.
- [ ] **G8. New deals pass C1.** Fault, the list grows and the quality drops. Fix, check each one in the review, not a month later.
- [ ] **G9. Last week's actions were done.** Fault, the same action appears a third time. Fix, change the owner, split the action or drop the deal.
- [ ] **G10. Deals put to sleep have a wake up date.** Fault, "not now" with no date. Fix, set the date the buyer gave, or three months, and take the deal out of the open total.

## Places a careless review misses

- **The gap between two exports.** One list looks healthy. Two lists show a date that has moved three times.
- **The next step field with polite filler.** "Waiting for feedback" fills the box and hides the problem.
- **Healthy deals with no signer.** They carry no flag, because the CRM has no field for it.
- **Deals won last week.** They lift the mood and may not be signed.
- **The notes on lost deals.** The real reason sits in the last email, not in the drop down.
- **Amounts that match your price list exactly.** They may be a wish, not a scope the buyer has seen.
- **The seller's absence.** A deal with no contact for two weeks may only be missing a log entry after a holiday. Ask before closing.

## Working with exports

- **Dates come out in local order.** 03/04 is March or April depending on settings. Find a row with a day above 12 to tell which, then rewrite all dates as YYYY-MM-DD.
- **A spreadsheet can change dates when it opens a CSV.** Excel converts text that looks like a date unless you turn that off ([Microsoft](https://support.microsoft.com/en-us/excel/data-import-and-analysis-options-in-excel), checked 2026-12-26). Import the date columns as text, or fix them in the CRM view before the export.
- **Decimal commas.** The scripts drop commas, so 9.500,00 is misread. Change the number format first and compare the printed total with the CRM's own total.
- **Negative amounts and brackets.** The minus sign is dropped. Take credits and refunds out of the list.
- **Stage names differ by team.** Map them to one order before the run and keep the mapping in the notes.
- **Last activity may update by itself.** Find out whether bulk emails or field edits count as activity in your CRM. Check three deals by hand. If the field is not reliable, use the last meeting or the last reply.
- **Archived pipelines.** Check whether the export view leaves out other owners, other pipelines or deals older than a set date.
- **Keep the file you used.** Save each week's export with its date. The comparison in `pipeline_checks.py` needs it.
