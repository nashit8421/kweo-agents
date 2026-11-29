# GitHub notifications triage

Reads your unread GitHub notifications and sorts them into needs-you (review requests, mentions, failing checks on your PRs), FYI and noise, with a one-line reason each. It never marks anything as read.

[Install in kweo](https://kweo.ai/agents/github-notifications) · `kweo agent install github-notifications`

| | |
|---|---|
| **Sites** (enforced) | `github.com` |
| **Permissions** | open and read pages |
| **Runs as** | goal (kweo’s agent follows plain-English instructions) |
| **Schedule** | suggested `30 8 * * 1-5`, off until you turn it on |

## Inputs

| Input | Type | Default | What it is |
|---|---|---|---|
| `max_items` | integer | 40 | At most this many notifications |
| `focus` | string |  | Focus on these repos (optional) |

## What it returns

`needs_you`, `fyi`, `noise_count`

## Tip

Run it each morning before standup. It only reads, so your notifications are still unread afterwards: triage them in GitHub as usual, starting with the needs-you list.

## License

Apache-2.0 — see [LICENSE](../../LICENSE). Change it, fork it, publish your own under a new id.
