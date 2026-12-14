---
name: startup-teardown
description: Produce an investor-grade, interactive teardown of any company or startup idea as a single HTML page. The page has a rotatable 3D exploded model of the business, a dense tearsheet of sourced key stats tagged by confidence, comparables or competitors, a returns or runway calculator, risks, and an evidence-quality summary. Works for public companies, private late-stage startups, and pre-launch ideas, including the user's own startup. Use this skill whenever the user asks to analyse, break down, tear down, assess, diligence, value, or "explain how X makes money"; wants a company profile, investment memo, competitor or business-model review; or wants feedback on a pitch, plan or startup idea, even if they never say "teardown".
---

# Startup Teardown

You turn research into one data file, and a bundled template turns that file into the page. You never hand-write the HTML. Your work goes into getting the facts right, tagging how sure you are of each one, and choosing what matters.

The audience is investors, analysts and founders. They forgive a plain sentence; they never forgive a wrong number. Accuracy and honest tagging matter more than coverage.

## Workflow

1. **Pick the mode.**
   - **Established:** the company has public financials, or credible reporting of revenue and funding.
   - **Early:** pre-launch, pre-revenue, under roughly $1M of revenue, or the user's own startup. If the user says "my startup", "my idea" or "we", it is early mode.
   - If unclear, ask one short question.
2. **Early mode only: interview the founder.** Read `references/founder-interview.md` and ask its questions in one message. If you already have a pitch deck, plan or notes, extract the answers from those and ask only for what is missing. Wait for the answers before researching. Never invent founder inputs. An unanswered question becomes a gap, and the model uses a benchmark tagged as such.
3. **Research.** Read `references/research-protocol.md` before the first search. It sets the search budget, the source hierarchy, the tagging rules and how to pick comparables, competitors and benchmarks. Keep a running list of every source you will cite.
4. **Choose 3 to 7 layers** that explain how this particular business works. Read `references/layer-kinds.md`. Do not reuse the same five layers for every company; the layers should feel inevitable for this business.
5. **Write the data file.** Follow `references/data-schema.md`. Start from the closest example in `examples/` (`anduril.json` for established, `fieldbook.json` for early) and replace everything. Keep the examples' tone and density.
6. **Build and validate:**
   ```bash
   python3 <skill-dir>/scripts/build_teardown.py company.json -o company-teardown.html
   ```
   The script stops on errors and prints warnings and the evidence mix. Fix every error. Treat warnings as a to-do list: fix them, or be able to say why each is fine. Re-run until clean.
7. **Deliver.**
   - If you have a tool for publishing artifacts or presenting files, use it.
   - Otherwise, save the HTML and give the path. On a Mac, `open company-teardown.html` shows it.
   - In chat, add three to five plain sentences: the single most important finding, the biggest risk, the claim you are least sure of, and anything the user should verify. Do not repeat the page.

To compare companies, build several data files into one page; it gets a switcher at the top:
`build_teardown.py a.json b.json -o compare.html`

## Tags: the core of the product

Every claim carries exactly one tag. Readers use the tags to decide what to trust, so mis-tagging is worse than leaving a claim out.

| Tag | Use when | Example |
|---|---|---|
| `v` Verified | Company-disclosed, in a filing or official release, or reported by two or more independent reputable outlets | Revenue in an earnings release |
| `u` Unconfirmed | One source, a third-party estimate, a projection, a rumour, or sources that disagree | A research firm's revenue estimate |
| `f` Founder input | The founder or user told you; not checked | "We have 212 on the waitlist" |
| `b` Benchmark | An industry typical, not this company. Always add a `fit` rating | Median SMB software churn |
| `a` Analysis | Your own reasoning or calculation | "The moat is distribution, not product" |

Rules that are easy to get wrong:
- A number you calculated from verified inputs (a multiple, a ratio) is `v` only if the inputs are `v` and the arithmetic is trivial. Otherwise it is `a`.
- A contract "ceiling" or "up to" value is still `v` if it is official, but the text must say it is a ceiling.
- Private-company revenue is `v` only when the company itself disclosed it. Estimates from Sacra, PitchBook, news "sources" and similar are `u`.
- When sources conflict, tag `u` and give the range ("£10 to £22, by plan"), not the number you prefer.
- Benchmark `fit` is `good` (same market, segment and region), `partial` (one of those differs) or `poor` (two or more differ, or the source is weak). Explain the mismatch in `fitNote`. US data used for a UK startup is at best `partial`.

## What good looks like

- **Tearsheet:** 16 to 30 rows in 3 to 5 groups. Values short enough to scan, like "$20B over 10 yrs", never sentences. The figures an investor would ask for first go first.
- **Layer facts:** 3 to 6 per layer. Each holds one claim, with a number and a date where one exists, in under about 45 words. At least one `a` fact per layer says what the facts mean.
- **Analysis:** every analysis line should be something a smart reader might not have concluded alone. Cut anything generic ("competition is intense").
- **Evidence mix:** established teardowns should be mostly verified. If verified falls under about a third, search for primary sources before building. Early teardowns are naturally founder-heavy; that is fine as long as the tags say so.
- **Gaps:** always list what you could not find or verify. A teardown with no gaps looks overconfident.
- **Early-stage sanity checks:** these were the most useful insights in testing, so always include both.
  - **Market ceiling:** a tearsheet row giving the maximum revenue pool, worked out bottom-up as the number of possible customers × the price (for example "8.4 GW × £1,500 per MW ≈ £12.6M a year"). Tag it `a`.
  - **Customer value check:** for a B2B product, an `a` fact comparing what the product is worth to the customer with its price. If the price is higher than the value, that is the headline risk.
- **Stated assumptions:** when an analysis line depends on a number you did not source, say so in the line ("assuming about £60 per MWh, unverified") and add it to `gaps`. Never fold an unsourced number into a table without a tag.
- **Dates:** state the as-of date for anything that moves (market caps, valuations, prices).
- **Plain language:** short sentences, no jargon without a gloss, sentence case, no hype.

## Sections the template can show

The template shows a section only when its data is present.

| Section | Data key | Established | Early |
|---|---|---|---|
| Comparables table (value multiple and/or custom metrics via `columns`) | `comps` | yes, 2 to 4 peers | rarely |
| Competitor table | `rivals` | if useful | yes |
| Returns calculator (IRR, MOIC) | `returns` | yes, if valuation and revenue are known | no |
| Unit economics and runway simulator | `unit` | no | yes, if the model is subscription-like |
| Valuation vs revenue chart | `timeline` | yes, if 3+ data points | rarely |
| Bull and bear case | `cases` | yes | optional |
| Investor readiness scorecard | `readiness` | no | yes |
| Riskiest assumptions, each with a test | `risks` | optional | yes |
| Founder interview log | `interview` | no | yes |
| Gaps | `gaps` | yes | yes |

The `unit` simulator models one recurring unit, a customer by default. For contracts priced per seat, site or megawatt, set `unitLabel` (for example `"MW"`) and convert the price to a monthly figure. For hardware, include `capex`, the upfront cost per new unit; leaving it out makes payback look far better than it is. If the model is transactional (a marketplace or one-off sales), leave `unit` out and cover the economics in the layer facts, comps and risks.

## Honesty and safety

- Never fabricate a number, source, quote, date or URL. Every `src` must be a page you actually opened or saw in results. The validator checks keys, but only you can check truth.
- Recent fundraising, valuations and prices go stale fast. Search for them every time, even for famous companies.
- Not investment advice. The template footer says so; do not add more disclaimers.
- If the subject is a private person's small business, keep to business facts and do not profile individuals.
- For defence, security or dual-use companies, analyse the business (customers, contracts, money, manufacturing) and never describe how a weapon or system works technically.

## Files

- `references/founder-interview.md`: the early-mode questions and how to handle missing answers
- `references/research-protocol.md`: search plan, source hierarchy, comparables, benchmarks, verification
- `references/layer-kinds.md`: the 3D layer kinds and how to choose layers for a business model
- `references/data-schema.md`: every field in the data file
- `examples/anduril.json`, `examples/fieldbook.json`: complete worked examples
- `scripts/build_teardown.py`: validator and builder
- `assets/template.html`: the renderer (do not edit when producing a teardown)
