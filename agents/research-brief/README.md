# Research brief

Writes a short, sourced research brief on a topic from Wikipedia, arXiv and Google News: what it is, the key facts, what changed recently, and open questions — with a link for every claim.

[Install in kweo](https://kweo.ai/agents/research-brief) · `kweo agent install research-brief`

| | |
|---|---|
| **Sites** (enforced) | `wikipedia.org`, `arxiv.org`, `news.google.com` |
| **Permissions** | open and read pages |
| **Runs as** | goal (kweo’s agent follows plain-English instructions) |
| **Schedule** | when you run it |

## Inputs

| Input | Type | Default | What it is |
|---|---|---|---|
| `topic` | string | — | Topic |
| `depth` | enum | quick | Depth |
| `audience` | string | a smart non-expert | Written for |

## What it returns

`summary`, `key_points`, `recent`, `open_questions`, `sources`

## Sources it can use

Wikipedia, arXiv and Google News headlines, and nothing else. That keeps it honest about where each claim comes from. Clicking through to a news article on another site is blocked, so it works from the headlines and snippets. Fork it and add sites (people see them before they install) if you need more.

## License

Apache-2.0 — see [LICENSE](../../LICENSE). Change it, fork it, publish your own under a new id.
