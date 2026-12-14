# Test cases

These are realistic prompts run through the skill. The data files are the skill's output after the iteration-2 fixes. Rebuild them with:

```bash
python3 startup-teardown/scripts/build_teardown.py tests/duolingo.json tests/vinted.json tests/solarsweep.json -o tests/results.html
```

| Case | Prompt | What it tests |
|---|---|---|
| duolingo | "Tear down Duolingo. Is it worth its market cap?" | Large public company, moving market caps, comps, a public-company returns model |
| vinted | "Break down Vinted's business." | Private marketplace, euro reporting, take-rate comparables without a dated peer valuation |
| solarsweep | A founder pitch with partial answers (see below) | Early-stage hardware plus service, missing founder data, the market ceiling and customer value checks, hardware capex |

The solarsweep prompt: "My friend and I are building SolarSweep, a robot that cleans and inspects panels on UK solar farms. We've got a prototype that cleans one row, and two farm operators said they'd trial it next spring. We want to sell cleaning as a service, maybe £1,500 per MW per year. No revenue, raising £600k pre-seed. Don't know our acquisition cost or margins. Can you tear it apart?"

## What iteration 1 found, and the fixes

1. Comparables rows had no confidence tag, so an unsourced growth figure slipped in. Every row now needs a tag, and the validator enforces it.
2. Comps could only show value ÷ revenue. They now support custom metric columns (such as take rate), an optional value, and a currency per row.
3. The runway model had no hardware costs. It now has optional `capex` per unit and a custom unit label (such as MW).
4. Return sliders moved in 5% steps, so guidance figures couldn't be entered. They now move in 1% steps, preset values are validated, and the dilution label is configurable for public companies.
5. Market caps disagreed across sources. The protocol now requires a dated figure, confirmed by a second source where possible.
6. Source URLs containing spaces or curly quotes are now encoded automatically, with a warning.
7. Two checks that worked well became rules: a bottom-up market ceiling, and comparing what the customer gets with the price.
