# Layers and 3D kinds

A teardown has 3 to 7 layers, stacked bottom to top in the exploded view. The first layer in the array is drawn on top. Order the layers so the stack reads as a machine: money and inputs at the bottom, value and customers at the top. A good default is customers → product → engine (software, network, operations) → distribution or economics → capital.

## Kinds

Each layer's `kind` picks the 3D detail drawn on its plate:

| kind | Looks like | Use for |
|---|---|---|
| `customers` | three podiums with rings | buyers, segments, demand |
| `products` | a grid of blocks of different heights | a product range |
| `app` | a phone and a user | a single app or device product |
| `software` | a node lattice around a core | a platform, an OS, data or software glue |
| `network` | a hub with spokes | network effects, partners, ecosystems |
| `marketplace` | two sides linked through a hub | two-sided markets |
| `data` | stacked disks and records | data assets, models, datasets |
| `factory` | long halls with sawtooth roofs | manufacturing, owned operations, supply chain |
| `stores` | small shopfronts | retail, branches, physical locations |
| `funnel` | a stacked funnel with markers | distribution, acquisition, sales channels |
| `economics` | rising bars | unit economics, pricing, margins |
| `team` | two figures beside a small coin stack | team and fundraising together (early stage) |
| `capital` | three coin stacks of growing height | funding, balance sheet, valuation |

An unknown kind renders as `products`, and the build script warns about it.

## Choosing layers by business model

- **Software or SaaS:** customers, product (`app` or `products`), platform (`software`), go-to-market (`funnel`), economics or capital.
- **Marketplace:** demand side (`customers`), supply side (`network` or `stores`), the marketplace itself (`marketplace`), take rate and economics (`economics`), capital.
- **Hardware or defence:** customers, products, software glue (`software`, if present), manufacturing (`factory`), capital.
- **Consumer brand or retail:** customers, products, channels (`stores` or `funnel`), supply chain (`factory`), economics.
- **Early-stage startup:** customer and problem, product, distribution, unit economics, team and capital. Use each layer's status to show what exists.

Name layers in the company's own terms where they have one (Lattice, Arsenal factories), not generic labels.

## Status (early mode)

- `built`: exists and is evidenced. Drawn solid.
- `progress`: partly built or partly evidenced. Drawn half-transparent.
- `assumed`: a plan only, untested. Drawn as a dashed amber wireframe.

For established companies, omit status (everything defaults to `built`) unless a layer really is aspirational, such as an announced factory that is not built yet.

## Callouts

Each layer's `callout` is the label beside it in 3D. Use 2 to 5 words carrying the layer's headline number or fact ("$20B Army ceiling", "MVP in build"). It must agree with a tagged fact in that layer.
