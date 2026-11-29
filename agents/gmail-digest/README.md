# Gmail morning digest

Reads your Gmail inbox list and gives you a short digest: what needs you today, what can wait, and how much is noise. Read-only: it never opens, archives or marks anything.

[Install in kweo](https://kweo.ai/agents/gmail-digest) · `kweo agent install gmail-digest`

| | |
|---|---|
| **Sites** (enforced) | `mail.google.com` |
| **Permissions** | open and read pages |
| **Runs as** | goal (kweo’s agent follows plain-English instructions) |
| **Schedule** | suggested `0 8 * * 1-5`, off until you turn it on |

## Inputs

| Input | Type | Default | What it is |
|---|---|---|---|
| `hours` | integer | 24 | Look back (hours) |
| `max_items` | integer | 40 | At most this many messages |
| `skip_promotions` | boolean | true | Leave out promotions and newsletters |

## What it returns

`summary`, `needs_you`, `can_wait`, `noise_count`

## How it works

It looks at the inbox list the way you would in the morning: sender, subject and the snippet. Because it never opens a message, nothing is marked as read and your inbox looks exactly as it did.

Signed in to more than one Google account? It reads the first (`/u/0`). Fork it and change the address for another one.

## License

Apache-2.0 — see [LICENSE](../../LICENSE). Change it, fork it, publish your own under a new id.
