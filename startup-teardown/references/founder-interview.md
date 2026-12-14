# Founder interview (early mode)

Ask these in a single message, numbered, so the founder can answer in one go. Say up front that "don't know yet" is a fine answer, because a gap is more useful than a guess. If a deck, plan or notes are available, fill in what you can from them first, then ask only the remaining questions.

1. What are you building, in one sentence?
2. Who is the first customer, as specifically as possible? (Role, size, location.)
3. Why now? What changed that makes this possible or necessary?
4. What exists today? (Prototype, MVP, live product, nothing yet.)
5. What evidence do you have? (Interviews, waitlist, pilots, letters of intent, pre-orders, revenue.) Give numbers.
6. How do you make money, and at what price?
7. How will you reach the first 100 customers, and what do you expect each to cost to acquire?
8. Who is on the team, and what makes them right for this?
9. How much are you raising, on what terms, and what is your monthly burn?
10. What gross margin do you expect, and what drives your costs per customer?
11. Who do customers use instead today?
12. What would have to be true for this to fail?

## Using the answers

- Tag every answer `f` and record each question and answer in the `interview` array, paraphrased to one line.
- An unanswered or "don't know" question goes into `gaps`. Fill the model with a benchmark instead, tagged `b` with a fit rating, and say so in the fact text.
- Check founder claims that can be checked: market sizes, regulations, competitor prices, named partners. When research contradicts the founder, keep both, tag the research `v` or `u`, and say plainly in an `a` fact that they disagree.
- Answer 12 is usually the best seed for the `risks` section. Add the risks the founder did not mention; those are the valuable ones.
- Set each layer's `status` from the evidence: `built` if it exists and works, `progress` if partly done or partly evidenced, `assumed` if it is only a plan.
- Never improve the founder's numbers. Present the plan as given, and let the benchmark-adjusted inputs in `unit.bench` show the gap.

## If the user won't answer

If the user wants the teardown without an interview (for example, a startup they do not run), research what is public. Mark founder-type fields as gaps, use benchmarks for the model, and set most layer statuses to `assumed`. Say in the `note` field that no founder input was available.
