# Startup Teardown

**A Claude skill that takes any company apart, from Anduril to the startup you haven't launched yet.**

Ask Claude to "tear down" a company and you get one interactive page:

- a rotatable **3D exploded model** of how the business works;
- a dense **tearsheet** of key stats, each linked to its source;
- a **confidence tag on every claim**: verified, unconfirmed, founder input, benchmark or analysis;
- **comparables** and a **returns calculator** (IRR and money multiple) for established companies;
- a **runway and unit-economics simulator**, competitor table and **riskiest assumptions, each with a test you can run this month** for early-stage startups;
- an **evidence-quality panel** showing what the analysis rests on and what couldn't be found.

> 📸 *Add a demo GIF here: rotate the 3D model, flip the runway simulator to benchmark-adjusted inputs.*
>
> 🔗 **Live demo:** `https://<your-username>.github.io/startup-teardown/` (enable GitHub Pages on the `docs/` folder)

## Why it's different

Most AI company research reads confidently whether it's right or not. Startup Teardown makes Claude show its work:

- **Every number is tagged and sourced.** A projection never looks like a fact. A US benchmark used for a UK startup is flagged as a weak fit.
- **Pre-launch mode.** Claude interviews the founder, researches the market, and draws untested parts of the business as ghosted wireframes in 3D. You can see what exists and what is only a hope.
- **It stress-tests your plan.** One click swaps the founder's assumptions for benchmark-realistic ones. In the example, runway falls from 19 months to 13.
- **Consistent output.** Claude writes only a data file; a fixed template renders it, and a validator checks it first (missing sources, untagged claims, unrated benchmarks).

## Install

**Claude Code**
```bash
git clone https://github.com/<your-username>/startup-teardown.git
cp -r startup-teardown/startup-teardown ~/.claude/skills/
```

**Claude.ai / Claude app**: download `startup-teardown.zip` from the Releases page, then upload it in **Customize → Skills**.

## Use

Just ask:

- "Tear down Anduril."
- "Do a teardown of Revolut versus Monzo."
- "Here's my pitch deck. Pull my startup apart before I raise."
- "Is Duolingo worth its valuation? Show me what has to be true."

For your own startup, Claude asks about a dozen quick questions first. "Don't know yet" is a fine answer; it becomes a listed gap, not a guess.

## How it works

```
startup-teardown/
├── SKILL.md                     workflow, tagging rules, quality bar
├── references/
│   ├── founder-interview.md     early-stage questions
│   ├── research-protocol.md     search plan, source hierarchy, comps, benchmarks
│   ├── layer-kinds.md           13 kinds of 3D layer and how to pick them
│   └── data-schema.md           every field in the data file
├── scripts/build_teardown.py    validator and builder (Python 3, no dependencies)
├── assets/template.html         renderer (three.js, no build step)
└── examples/                    anduril.json, fieldbook.json
```

1. Claude picks the mode: established company, or early-stage startup.
2. For early-stage companies, Claude interviews the founder.
3. Claude researches, following the protocol, and tags every claim.
4. Claude writes `company.json`.
5. `build_teardown.py` validates the file and renders one self-contained HTML page.

Build pages yourself:
```bash
python3 startup-teardown/scripts/build_teardown.py my-company.json -o my-company.html
python3 startup-teardown/scripts/build_teardown.py a.json b.json -o compare.html   # adds a switcher
```

## Examples

- **Anduril:** a late-stage defence company. The teardown covers the $61B valuation, the comparables (Palantir and Lockheed Martin), the $20B Army ceiling, and the Arsenal-1 factory.
- **Fieldbook:** an invented pre-launch UK startup, voice-first bookkeeping for tradespeople, built to show the early-stage mode. Its founder inputs are made up; its market, competitor and benchmark data are real and sourced.

## Roadmap

- [ ] More layer kinds (biotech pipeline, fintech balance sheet)
- [ ] Unit models for marketplaces and hardware
- [ ] Export to a one-page PDF memo
- [ ] Live data connectors for public comparables

Contributions are welcome. Open an issue with a company the skill handled badly; those make the best test cases.

## Disclaimer

Not investment advice. Figures are researched by an AI and can be wrong or out of date. The page shows its sources so you can check.

## License

MIT
