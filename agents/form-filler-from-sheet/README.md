# Google Form filler from a Sheet

Fills a Google Form from the rows of a Google Sheet, matching each column to the form question it answers. By default it fills only the first row and leaves it for you to check before anything is submitted.

[Install in kweo](https://kweo.ai/agents/form-filler-from-sheet) · `kweo agent install form-filler-from-sheet`

| | |
|---|---|
| **Sites** (enforced) | `docs.google.com` |
| **Permissions** | open and read pages; click and type |
| **Runs as** | goal (kweo’s agent follows plain-English instructions) |
| **Schedule** | when you run it |

## Inputs

| Input | Type | Default | What it is |
|---|---|---|---|
| `sheet_url` | string | — | Google Sheet with the answers |
| `form_url` | string | — | Google Form to fill |
| `max_rows` | integer | 5 | At most this many rows |
| `submit` | boolean | false | Submit each response (otherwise fill one row and stop for you to check) |

## What it returns

`mapping`, `rows_done`, `problems`

## Check first, then submit

The first run (with **Submit** off) fills one response and stops, so you can look at the filled form and confirm the column ↔ question mapping it reports. When it's right, turn **Submit** on and run it again for every row.

## License

Apache-2.0 — see [LICENSE](../../LICENSE). Change it, fork it, publish your own under a new id.
