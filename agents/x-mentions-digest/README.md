# X mentions digest

Reads your recent mentions on X (Twitter) and sorts them: questions that deserve a reply, nice things people said, criticism worth reading, and spam — each with a link. It never likes, replies or posts.

[Install in kweo](https://kweo.ai/agents/x-mentions-digest) · `kweo agent install x-mentions-digest`

| | |
|---|---|
| **Sites** (enforced) | `x.com` |
| **Permissions** | open and read pages |
| **Runs as** | goal (kweo’s agent follows plain-English instructions) |
| **Schedule** | suggested `0 18 * * *`, off until you turn it on |

## Inputs

| Input | Type | Default | What it is |
|---|---|---|---|
| `max_items` | integer | 30 | At most this many mentions |

## What it returns

`reply_to`, `praise`, `criticism`, `spam_count`

## Read-only

It reads your mentions and hands back the sorted list. Replying is still yours to do.

## License

Apache-2.0 — see [LICENSE](../../LICENSE). Change it, fork it, publish your own under a new id.
