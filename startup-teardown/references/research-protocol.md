# Research protocol

## Contents
1. Search plan and budget
2. Source hierarchy
3. What to collect, by mode
4. Comparables (established)
5. Competitors (early, or where useful)
6. Benchmarks and fit
7. Verification pass before building

## 1. Search plan and budget

Aim for 10 to 25 searches for an established company and 8 to 15 for an early one, plus page fetches for the most important sources. Search each topic separately; a combined query returns shallow results for everything.

Always search fresh for these, even for famous companies, because they change month to month: latest funding round and valuation, latest revenue figure, market caps of comparables, major contracts or customers in the last year, leadership changes, and competitor prices.

Fetch the full page for any source that supports a headline number. Search snippets truncate and lose context such as "ceiling", "projected" or "unaudited".

## 2. Source hierarchy

From most to least reliable:
1. The company's own filings, earnings releases, investor letters, official blog posts.
2. Government and regulator data (statistics offices, tax authorities, contract award databases).
3. Major outlets with their own reporting (Reuters, Bloomberg, FT, WSJ, TechCrunch for funding rounds, trade press for sector specifics).
4. Data providers (Carta, PitchBook, Sacra, Crunchbase). These are fine for estimates, but tag them `u`.
5. Comparison sites, blogs and aggregators. Use these only for prices and features, never for financials, and cross-check them.

Avoid forums, SEO listicles that cite nobody, and AI-generated summaries. If a number only appears in low-quality sources, either leave it out or tag it `u` and say "low-confidence source".

Record each source as `{name, date, url, what}`, where `what` is a few words on what it supports. Use the publication date, or the date the figures are as of.

## 3. What to collect, by mode

**Established**, aiming for all of these:
- Valuation (latest round, or market cap with its date), last two or three rounds, total raised, lead investors.
- Revenue for the last two to three years, growth, the latest projection if any (`u`), margins or losses if known.
- Customers and concentration, largest contracts (with ceiling or committed noted), backlog.
- Products, and what is actually shipping versus announced.
- Operations specific to the business: factories, stores, fleet, headcount, regions.
- Two to four comparables with value, revenue, growth and margin.
- The three or four strongest bull points and bear points.

**Early**, aiming for all of these:
- The founder interview answers.
- Market size from official or primary data: the number of potential customers, not a top-down "$X billion market" from a report nobody can read.
- The regulatory or technology change behind "why now", with dates.
- Three to six competitors or substitutes, with price, any free route, and who they are built for.
- Benchmarks for churn, acquisition cost, margin and round sizes, each with a fit rating.

## 4. Comparables (established)

Pick peers an analyst would defend:
- Include one peer that represents what the company is today (its current business model), and one that represents what bulls say it will become. The gap between them is the story; Anduril's prime versus Palantir is the pattern.
- Prefer public companies, because their values are observable and dated.
- **Match the metric to the business model.** Value ÷ revenue suits software and most growth companies. For marketplaces, add take rate (revenue ÷ GMV) and GMV growth through `comps.columns`. For profitable mature companies, add a margin or earnings multiple. If no dated value exists for a peer, leave `value` out and compare operating metrics only; the table still works.
- **Market caps move.** Sources for the same stock can differ by 10% or more within a few weeks. Use the most recent dated figure, confirmed by a second source within about 5% if possible, prefix it with "~", and always fill `valueDate`. If you can only find an undated figure, tag the row `u` and say so in `fine`.
- **Currencies.** A multiple is currency-neutral as long as each row's value and revenue use the same currency, so set the row's own `currency` and do not convert. Never mix currencies inside one row. If you must convert, give the rate and date in `fine`, and tag the row `a`.
- **Tag every row by its weakest figure.** A row with a verified revenue but an undated market cap is `u`. Any cell you could not source is "n/a", not an estimate.

## 5. Competitors (early, or where useful)

Include what a customer would really use instead, including "do nothing", spreadsheets, a free bundled tool or an incumbent's cheap tier. The subject company goes last with `isSubject: true`, tagged `f`. Note prices as entry prices with tax treatment ("£10 + VAT"). When comparison sites disagree, give the range and tag `u`.

## 6. Benchmarks and fit

Benchmarks fill gaps for early companies. They are also the easiest way to mislead, so:
- Name the population: "software sold to small businesses", "US pre-seed rounds on Carta".
- Rate fit against the subject on three axes: market or segment, customer size, and region.
  - `good`: all three match.
  - `partial`: one differs.
  - `poor`: two or more differ, or the source is weak.
- Put the mismatch in `fitNote` in a few words, such as "US data, all sectors".
- Use benchmarks to build `unit.bench`. Pick values a skeptical investor would use: the median or slightly worse, not the best case.
- If no benchmark exists for an input (a robot's cost per MW, for example), you may put an illustrative value in `unit.bench`. Say in that input's hint that it is a placeholder, and list it in `gaps`.

## 6b. Early-stage checks that matter most

- **Market ceiling.** Count the possible customers from official data (installed capacity, businesses in a category, people affected by a rule). Multiply by the founder's price, and put the result in the tearsheet. A small ceiling is the most common thing founders miss.
- **Customer value.** For B2B, work out what the product saves or earns the customer, in the same units as the price. Research the inputs (energy prices, wage rates, error rates). State any input you could not source.
- **Substitutes, including free ones.** The incumbent is often "do nothing": rain cleans panels, banks bundle software, spreadsheets are free. Put it in the competitor table.

## 7. Verification pass before building

Before running the build script, re-read every `v` claim and confirm that a source you opened says it. Downgrade to `u` anything you cannot match. Then check that:
- every number has a date, or the date is obvious from context;
- no claim was rounded in a direction that flatters the company;
- each `a` fact follows from the facts around it;
- the gaps list includes the obvious things a reader would want but you could not find, such as audited financials, margins or committed contract values.
