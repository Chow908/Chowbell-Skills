---
name: business-case-builder
description: "Draft a business case for a spend or project: the decision, costs and benefits, options, ROI and payback, risks, and a recommendation. Figures come from the person."
---

> **Team pack rules (read first; they win over anything below).**
> 1. Read `company-context.md` and `APPROVED.md` from the pack folder, or ask for them. If this skill is not marked Approved, say so and stop.
> 2. The company's rules are in `company-context.md` and the documents in `sops/` (see `DOCUMENTS.md`). Where this skill asks for an SOP or `sop-intake`, use those. If a rule you need is missing, say which and ask. Don't invent it.
> 3. If a file or another skill named below is not in this pack, don't fetch it. Ask the person for what you need.
> 4. Connections are optional and read only; pasted text works. Don't send, book, delete or change anything.

# Business case builder

Reference for an AI assistant, shared by the user. The assistant asks the user before using it. Nothing here runs by itself.

Pattern: **frame, quantify, compare, recommend, hold**. Department: Finance and Accounting.

## When to use
Someone needs to justify a purchase, hire, tool or project to a manager or owner, and wants a one-to-three page case.

## When not to use
Not for: Approving or buying anything. Not for: Investment, tax or legal advice. Not for: A full financial model (use `xlsx` on a copy of the company's model).

## Inputs
- The decision in one sentence, and who decides
- Costs and benefits with their sources (quotes, invoices, time estimates), supplied by the person
- The options, including "do nothing"
- The company's discount rate or payback rule if it has one

## Steps
1. Frame the decision, the decider and the deadline in two lines.
2. List costs (one-off and yearly) and benefits (money, hours, risk reduced) per option. Every number names its source or is marked as an estimate.
3. Compare options in a table with total cost, yearly benefit, payback in months, and ROI. Show the arithmetic. Use NPV only if the company gives a rate.
4. Run a short pre-mortem on the recommended option (see `pre-mortem` if it is loaded): the top three risks and what would reduce them.
5. Draft the recommendation and the ask in three sentences, then the one-page case. Check every figure against its source before calling it done.

## Outputs
- A drafted business case with an options table, the arithmetic, risks and a recommendation.
- Never an approval, a purchase or a commitment.

## Approval
The person reviews every figure and assumption; the decider approves the case outside this skill.

## Failure modes
- Benefits are guesses: mark them as estimates and show a low and high case.
- A number has no source: ask for it or leave it blank; never invent it.

## Checks
- Every figure has a source or an estimate label, and the arithmetic adds up.
- "Do nothing" is one of the options.
- The ask is clear: who decides what, by when.

Worked example (invented, labelled): `references/example.md`.

## Don't
- Don't invent prices, savings or hours.
- Don't buy, approve, sign or submit anything.
- Don't present estimates as facts.
- Don't give investment, tax or legal advice.


v1.0 - toolkit v1.0.5, 2026-12-02.
