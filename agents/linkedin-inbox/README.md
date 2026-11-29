# LinkedIn inbox replies

Reads your unread LinkedIn messages and writes short, friendly replies in your style. By default it only drafts them in the message box for you to check; it sends only if you turn sending on.

[Install in kweo](https://kweo.ai/agents/linkedin-inbox) · `kweo agent install linkedin-inbox`

| | |
|---|---|
| **Sites** (enforced) | `linkedin.com` |
| **Permissions** | open and read pages; click and type |
| **Runs as** | goal (kweo’s agent follows plain-English instructions) |
| **Schedule** | when you run it |

## Inputs

| Input | Type | Default | What it is |
|---|---|---|---|
| `style` | string | short, warm and direct | Reply style |
| `max_threads` | integer | 5 | At most this many conversations |
| `send` | boolean | false | Send replies (otherwise leave them as drafts) |

## What it returns

`replied`, `skipped`

## Drafts by default

With **Send replies** off (the default), each reply waits in its conversation's message box. Open LinkedIn, read it, edit it, press Send yourself. Turn sending on only once you trust the replies it writes.

## License

Apache-2.0 — see [LICENSE](../../LICENSE). Change it, fork it, publish your own under a new id.
