# News digest

A two-step workflow: the top stories on Google News right now, then the latest on a topic you choose with a three-sentence catch-up. Same steps every run; put it on a schedule for a daily briefing.

[Install in kweo](https://kweo.ai/agents/news-digest) · `kweo agent install news-digest`

| | |
|---|---|
| **Sites** (enforced) | `news.google.com` |
| **Permissions** | open and read pages |
| **Runs as** | workflow |
| **Schedule** | suggested `0 7 * * *`, off until you turn it on |

## Inputs

| Input | Type | Default | What it is |
|---|---|---|---|
| `topic` | string | artificial intelligence | Your topic |
| `count` | integer | 8 | Stories per list |

## What it returns

`top_stories`, `topic_news`

## A workflow agent

It runs `workflow.yaml`, two fixed steps, so every run does the same thing. Open it in kweo (**Agents → Open as workflow**) to see the steps in the editor, add one, or remix it into your own.

## License

Apache-2.0 — see [LICENSE](../../LICENSE). Change it, fork it, publish your own under a new id.
