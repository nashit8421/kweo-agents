# Amazon order history

Lists your recent Amazon orders, with dates, items, totals and status, and adds up what you spent. Handy for budgeting, returns windows and expense reports. It never buys, cancels or returns anything.

[Install in kweo](https://kweo.ai/agents/amazon-order-history) · `kweo agent install amazon-order-history`

| | |
|---|---|
| **Sites** (enforced) | `amazon.com`, `amazon.in`, `amazon.co.uk`, `amazon.de` |
| **Permissions** | open and read pages; click and type |
| **Runs as** | goal (kweo’s agent follows plain-English instructions) |
| **Schedule** | when you run it |

## Inputs

| Input | Type | Default | What it is |
|---|---|---|---|
| `store` | enum | amazon.com | Your Amazon store |
| `months` | integer | 3 | Look back (months) |
| `max_orders` | integer | 50 | At most this many orders |

## What it returns

`orders`, `total_spent`, `returnable`

## Why it asks for "click and type"

Only to change the order-history time filter and move between pages of results. Its instructions forbid buying, cancelling and returning, and it's held to Amazon's sites.

## License

Apache-2.0 — see [LICENSE](../../LICENSE). Change it, fork it, publish your own under a new id.
