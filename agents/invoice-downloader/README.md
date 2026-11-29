# Amazon invoice downloader

Finds your Amazon orders from a given month and downloads the invoice for each, ready for your accountant or expense report. It only opens order and invoice pages: it never buys, cancels or returns anything.

[Install in kweo](https://kweo.ai/agents/invoice-downloader) · `kweo agent install invoice-downloader`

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
| `month` | string | — | Month (YYYY-MM) |
| `max_orders` | integer | 20 | At most this many orders |

## What it returns

`downloaded`, `missing`

## Where the files go

Into your normal kweo downloads folder, named the way Amazon names them. The run's result lists each order with its file, plus any order that didn't have an invoice yet.

## License

Apache-2.0 — see [LICENSE](../../LICENSE). Change it, fork it, publish your own under a new id.
