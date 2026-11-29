# YouTube Watch Later summary

Goes through your YouTube Watch Later list and tells you what is in it: each video’s length and a one-line summary from its description and transcript, so you can decide what is worth your time.

[Install in kweo](https://kweo.ai/agents/youtube-watch-later) · `kweo agent install youtube-watch-later`

| | |
|---|---|
| **Sites** (enforced) | `youtube.com` |
| **Permissions** | open and read pages |
| **Runs as** | goal (kweo’s agent follows plain-English instructions) |
| **Schedule** | when you run it |

## Inputs

| Input | Type | Default | What it is |
|---|---|---|---|
| `max_videos` | integer | 10 | At most this many videos |
| `summarize` | boolean | true | Open each video for a one-line summary (slower) |

## What it returns

`videos`, `total_minutes`

## Tip

Run it on Sunday evening and pick two videos for the week. It never removes anything from your list.

## License

Apache-2.0 — see [LICENSE](../../LICENSE). Change it, fork it, publish your own under a new id.
