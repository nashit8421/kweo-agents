# Job application helper

Reads a job posting (LinkedIn, Greenhouse, Lever or Ashby) and drafts a tailored cover letter and answers to its application questions from the background you give it. It never applies for you.

[Install in kweo](https://kweo.ai/agents/job-application-helper) · `kweo agent install job-application-helper`

| | |
|---|---|
| **Sites** (enforced) | `linkedin.com`, `boards.greenhouse.io`, `job-boards.greenhouse.io`, `jobs.lever.co`, `jobs.ashbyhq.com` |
| **Permissions** | open and read pages |
| **Runs as** | goal (kweo’s agent follows plain-English instructions) |
| **Schedule** | when you run it |

## Inputs

| Input | Type | Default | What it is |
|---|---|---|---|
| `job_url` | string | — | Job posting |
| `about_me` | string |  | About you |
| `tone` | enum | warm | Tone |

## What it returns

`role`, `company`, `must_haves`, `fit_notes`, `cover_letter`, `answers`

## Never applies

It reads the posting and writes drafts. You copy what you like into the application yourself. Anything it doesn't know about you comes back as `[add: …]` rather than being made up.

## License

Apache-2.0 — see [LICENSE](../../LICENSE). Change it, fork it, publish your own under a new id.
