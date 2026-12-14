# Data schema

One JSON object per company. The build script validates it and injects it into `assets/template.html`. The quickest correct start is to copy `examples/anduril.json` (established) or `examples/fieldbook.json` (early) and replace the content.

## Contents
1. Top level
2. Claims: rows and facts
3. sheet
4. layers
5. Optional sections: comps, rivals, returns, unit, timeline, cases, readiness, risks, interview, gaps

## 1. Top level

| Field | Required | Type | Notes |
|---|---|---|---|
| `schemaVersion` | no | number | `1` |
| `key` | yes | string | Lowercase slug, such as `"anduril"`. Used as the page hash. |
| `name` | yes | string | Display name. The page title becomes "Name, taken apart". |
| `mode` | yes | `"established"` or `"early"` | Early mode shows layer statuses. |
| `switchLabel` | no | string | Shown under the name when several companies share one page. |
| `researched` | yes | string | The date of research, such as `"14 Dec 2026"`. |
| `currency` | no | string | Symbol used by calculators and charts. Default `"$"`. |
| `lede` | yes | string | One or two sentences: how the business works and the question that matters. |
| `stamp` | yes | `{title, body}` | Boxed summary: legal name, stage, founded, size, date. |
| `note` | no | string or null | A highlighted note, for example to say that the company is a fictional example or that there was no founder input. |
| `footer` | no | string | Footer text. A default "not investment advice" line is used if omitted. |
| `sources` | yes | object | `{key: {name, date, url, what}}`. Keys are short ids used by `src`. |
| `sheet` | yes | array | The tearsheet. See section 3. |
| `layers` | yes | array | 3 to 7 layers, top layer first. See section 4. |

## 2. Claims: rows and facts

Every tearsheet row and layer fact is a claim with these fields:

| Field | Required | Notes |
|---|---|---|
| `tag` | yes | `v` verified, `u` unconfirmed, `f` founder input, `b` benchmark, `a` analysis |
| `src` | for `v`, `u` and `b` | A source key, or an array of keys. Never on `f`. Optional on `a`. |
| `fit` | for `b` | `good`, `partial` or `poor` |
| `fitNote` | with `fit` | A few words on the mismatch: "US data, all sectors" |

## 3. sheet

```json
"sheet": [
  {"title": "Valuation and capital", "subtitle": "as of Dec 2026", "wide": false,
   "rows": [
     {"label": "Post-money valuation", "value": "$61B", "tag": "v", "src": "tc"},
     {"label": "SMB churn benchmark", "value": "~4.2% a month", "tag": "b", "src": "sx",
      "fit": "partial", "fitNote": "small businesses, not sole traders"}
   ]}
]
```

- Use 3 to 5 groups and 16 to 30 rows in total. `wide: true` spans both columns; use it for the last group if the count is odd.
- Keep `value` under about 28 characters. The validator warns above 32.
- The row's value links to its first source.

## 4. layers

```json
{"name": "Arsenal factories", "kind": "factory", "status": "built",
 "role": "One sentence on what this layer does in the business.",
 "callout": "$1B, 5M sq ft",
 "facts": [
   {"tag": "v", "text": "Arsenal-1 is a roughly $1B factory near Columbus, Ohio.", "src": "idt"},
   {"tag": "a", "text": "The bet: volume lowers unit cost enough to undercut incumbents."}
 ]}
```

- `kind`: one of the kinds in `layer-kinds.md`.
- `status`: `built`, `progress` or `assumed`. Required in early mode.
- `facts`: 3 to 6, one claim each, under about 45 words.

## 5. Optional sections

Each section's `title` and `intro` are optional. Defaults exist, but a specific title ("Priced between a prime and Palantir") is much better than a generic one.

### comps
```json
"comps": {"title": "...", "intro": "...",
  "columns": [{"key": "take", "label": "Revenue ÷ GMV"}],
  "rows": [{"name": "Palantir", "sub": "Software, NASDAQ: PLTR", "value": 433.3,
            "valueDate": "11 Dec 2026", "revenue": 4.475, "growth": "56%", "margin": "32%",
            "note": "", "focus": false, "tag": "v", "src": ["pl", "plm"],
            "currency": "$", "metrics": {"take": "n/a"}}],
  "analysis": "One or two sentences on what the comparison shows.",
  "fine": "Caveats on comparability."}
```
- `value` and `revenue` are numbers in billions of the row's `currency`, which defaults to the page currency.
- `value` is optional; without it the value cell reads "Not public" and no multiple is shown.
- `tag` is required: use the tag of the row's weakest figure.
- `valueDate` is required whenever `value` is tagged `v`.
- `columns` adds extra text columns; each row fills them through `metrics`.
- Missing cells show "n/a"; never estimate to fill them.
- Mark the subject with `focus: true`. The multiple column is calculated.

### rivals
```json
"rivals": {"rows": [{"name": "FreeAgent", "price": "£19 + VAT", "priceNum": 19,
  "freeRoute": "Free with partner banks", "builtFor": "Freelancers", "note": "The real threat",
  "tag": "v", "src": ["bs", "ctc"]},
  {"name": "Fieldbook (plan)", "price": "£14", "priceNum": 14, "freeRoute": "None",
   "builtFor": "Tradespeople", "note": "Must beat free on workflow", "tag": "f", "isSubject": true}],
  "analysis": "..."}
```
`priceNum` sizes the bar; use a midpoint for ranges.

### returns (established)
```json
"returns": {"baseRevenue": 2.2, "baseYear": 2025, "entryValue": 61, "entryDate": 2026.37,
  "projection": {"value": 4.3, "label": "~$4.3B projected"},
  "presets": {"bear": {"growth": 25, "exitYear": 2031, "multiple": 3, "dilution": 25},
              "base": {"growth": 45, "exitYear": 2031, "multiple": 8, "dilution": 15},
              "bull": {"growth": 60, "exitYear": 2031, "multiple": 12, "dilution": 10}},
  "hints": {"growth": "...", "exitYear": "...", "multiple": "...", "dilution": "..."},
  "labels": {"dilution": "Net share issuance"},
  "caveat": "..."}
```
- Money values are in billions. `entryDate` is a decimal year (mid-May 2026 is 2026.37).
- Presets must be slider-reachable, and the validator checks them: growth a whole number from 0 to 120, multiple 1 to 30 in steps of 0.5, dilution a whole number from 0 to 50, exit year 1 to 10 years after entry.
- For public companies, set `labels.dilution` to "Net share issuance" (stock awards minus buybacks). For private companies, the default "Dilution before exit" fits.
- Base the bear and bull multiples on the comparables.

### unit (early, subscription-like models)
```json
"unit": {"plan":  {"price": 14, "churn": 5, "cac": 60,  "gm": 80, "adds": 40, "grow": 12, "burn": 22, "cash": 400},
         "bench": {"price": 14, "churn": 7, "cac": 200, "gm": 75, "adds": 40, "grow": 8,  "burn": 22, "cash": 400},
         "hints": {"price": "...", "churn": "...", "cac": "...", "gm": "...", "adds": "...", "grow": "...", "burn": "...", "cash": "..."},
         "seedArr": 250000, "unitLabel": "customer", "caveat": "..."}
```
- Optional `capex` in both `plan` and `bench`: an upfront cost per new unit, such as hardware. It is added to acquisition cost in cash flow, LTV ÷ CAC and payback.
- Optional `unitLabel` (default `"customer"`) renames the unit in labels, for example `"MW"` or `"site"`.
- Units: `price` per unit per month; `churn`, `gm` and `grow` in percent per month (`gm` is a plain percent); `cac` per customer; `adds` is new customers in month 1; `burn` and `cash` in thousands.
- `plan` uses the founder's numbers. `bench` changes only the inputs that benchmarks contradict, and keeps the rest of the plan.
- `seedArr` is the annual revenue below which the verdict says the next round looks hard. Set it to what is typical for the market and stage, and mention the basis in the intro if it matters.

### timeline (established)
```json
"timeline": {"unit": "B",
  "valuation": [{"x": 2024.6, "v": 14, "label": "$14B"}],
  "revenue":   [{"x": 2024.5, "v": 1,  "label": "$1B"}],
  "projection":[{"x": 2026.5, "v": 4.3, "label": "~$4.3B"}],
  "annotation": {"x": 2025.9, "top": 52, "bottom": 2.6, "text": "27.7× revenue"}}
```
Log scale. `x` is a decimal year and `v` is in `unit`s of `currency`. Include at least 3 points in total.

### cases
`{"bull": [{"title", "text", "tag"}], "bear": [...]}`, with 3 to 5 each. Lead with the strongest argument.

### readiness (early)
`{"items": [{"label": "Traction", "score": 1, "note": "Waitlist only."}]}`. `score` runs from 0 to 4. Use 5 or 6 items: problem evidence, why now, team–market fit, traction, distribution proof, defensibility.

### risks
`{"items": [{"title", "text", "tag", "test"}]}`. Order by how much of the plan collapses if the assumption is wrong. `test` is a cheap experiment someone could run this month, with a pass mark.

### interview (early)
`[{"q": "Price and business model?", "a": "£14 a month subscription."}]`

### gaps
`["Gross margin: not disclosed.", ...]`. These are things a reader would want that you could not find or verify. Always include this field.
