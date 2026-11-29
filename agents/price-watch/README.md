# Price watch

Checks a product page on a major store and tells you the current price, whether it is in stock, and whether it has dropped below your target. Run it daily on a schedule to catch a deal.

[Install in kweo](https://kweo.ai/agents/price-watch) · `kweo agent install price-watch`

| | |
|---|---|
| **Sites** (enforced) | `amazon.com`, `amazon.in`, `amazon.co.uk`, `amazon.de`, `ebay.com`, `bestbuy.com`, `walmart.com`, `target.com`, `flipkart.com` |
| **Permissions** | open and read pages |
| **Runs as** | goal (kweo’s agent follows plain-English instructions) |
| **Schedule** | suggested `0 9 * * *`, off until you turn it on |

## Inputs

| Input | Type | Default | What it is |
|---|---|---|---|
| `product_url` | string | — | Product page |
| `target_price` | number | 0 | Tell me when it is at or below |

## What it returns

`title`, `price`, `currency`, `in_stock`, `below_target`, `note`

## Stores

Amazon (.com, .in, .co.uk, .de), eBay, Best Buy, Walmart, Target and Flipkart. kweo keeps it to those: a product link anywhere else is refused before the page opens. Want another store? Fork it and add the site — people will see the new site before they install it.

## License

Apache-2.0 — see [LICENSE](../../LICENSE). Change it, fork it, publish your own under a new id.
