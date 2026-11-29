# Hacker News top stories

A small Python agent: the Hacker News front page ranked by points, with links and comment counts. It reads Hacker News’ public search API through kweo, so it needs no account and no key.

[Install in kweo](https://kweo.ai/agents/hn-top-stories) · `kweo agent install hn-top-stories`

| | |
|---|---|
| **Sites** (enforced) | `hn.algolia.com`, `news.ycombinator.com` |
| **Permissions** | open and read pages; click and type |
| **Runs as** | Python (kweo’s contained Python, with its own kweo key) |
| **Schedule** | when you run it |

## Inputs

| Input | Type | Default | What it is |
|---|---|---|---|
| `count` | integer | 10 | How many stories |
| `min_points` | integer | 0 | Only stories with at least this many points |

## What it returns

`stories`

## A Python agent

`main.py` runs in kweo's contained Python with the kweo library and this agent's own key, so `kweo.connect()` can open pages only on its sites. It opens Algolia's public HN API (`hn.algolia.com`) as a page and reads the JSON. `news.ycombinator.com` is listed because the links it hands back point there. It doesn't open that site. It asks for "click and type" only to close the tab it opened when it's done.

Try it from the shell:

```
kweo agent install hn-top-stories
kweo agent run hn-top-stories -i count=5
```

## License

Apache-2.0 — see [LICENSE](../../LICENSE). Change it, fork it, publish your own under a new id.
