# Flight price check

Looks up a route on Google Flights and reports the cheapest options for your dates: price, airline, times and stops, and whether it is under your budget. It never books anything.

[Install in kweo](https://kweo.ai/agents/flight-price-check) · `kweo agent install flight-price-check`

| | |
|---|---|
| **Sites** (enforced) | `www.google.com` |
| **Permissions** | open and read pages; click and type |
| **Runs as** | goal (kweo’s agent follows plain-English instructions) |
| **Schedule** | suggested `0 7 * * *`, off until you turn it on |

## Inputs

| Input | Type | Default | What it is |
|---|---|---|---|
| `origin` | string | — | From (city or airport) |
| `destination` | string | — | To (city or airport) |
| `depart` | string | — | Departure date (YYYY-MM-DD) |
| `return_date` | string |  | Return date (YYYY-MM-DD, empty = one way) |
| `cabin` | enum | economy | Cabin |
| `max_price` | number | 0 | Budget (0 = none) |

## What it returns

`cheapest`, `options`, `under_budget`, `price_insight`

## Only Google Flights

It is held to `www.google.com` (not the rest of Google), so it can search and read Google Flights but can't follow a "Book" link to an airline. Put it on a schedule to watch a fare.

## License

Apache-2.0 — see [LICENSE](../../LICENSE). Change it, fork it, publish your own under a new id.
