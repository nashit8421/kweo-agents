# kweo-agents

Open-source agents for [kweo](https://kweo.ai), the AI browser. Each one is a folder with an `agent.yaml`: what it does,
**the sites it may open** and **what it may do**, its inputs, and how it runs. kweo shows all of that before you install
an agent, gives it its own key with only those permissions, and holds it to those sites.

Install any of them from **[kweo.ai/agents](https://kweo.ai/agents)** ("Install in kweo"), from **kweo → Agents → Discover**,
or from the shell:

```sh
pip install kweo
kweo agent search gmail
kweo agent install gmail-digest
```

Every agent here is reviewed and co-signed by kweo, so it shows **Verified by kweo**.

## The agents

| Agent | What it does | Sites | Runs as | Category |
|---|---|---|---|---|
| [GitHub notifications triage](agents/github-notifications) | Reads your unread GitHub notifications and sorts them into needs-you (review requests, mentions, failing checks on your PRs), FYI and noise, with a one-line reason each. | `github.com` | goal | dev |
| [Amazon invoice downloader](agents/invoice-downloader) | Finds your Amazon orders from a given month and downloads the invoice for each, ready for your accountant or expense report. | `amazon.com`, `amazon.in`, `amazon.co.uk` +1 | goal | finance |
| [Job application helper](agents/job-application-helper) | Reads a job posting (LinkedIn, Greenhouse, Lever or Ashby) and drafts a tailored cover letter and answers to its application questions from the background you give it. | `linkedin.com`, `boards.greenhouse.io`, `job-boards.greenhouse.io` +2 | goal | jobs |
| [Google Form filler from a Sheet](agents/form-filler-from-sheet) | Fills a Google Form from the rows of a Google Sheet, matching each column to the form question it answers. | `docs.google.com` | goal | productivity |
| [Gmail morning digest](agents/gmail-digest) | Reads your Gmail inbox list and gives you a short digest: what needs you today, what can wait, and how much is noise. | `mail.google.com` | goal | productivity |
| [YouTube Watch Later summary](agents/youtube-watch-later) | Goes through your YouTube Watch Later list and tells you what is in it: each video’s length and a one-line summary from its description and transcript, so you can decide what is worth your time. | `youtube.com` | goal | productivity |
| [Hacker News top stories](agents/hn-top-stories) | A small Python agent: the Hacker News front page ranked by points, with links and comment counts. | `hn.algolia.com`, `news.ycombinator.com` | Python | research |
| [News digest](agents/news-digest) | A two-step workflow: the top stories on Google News right now, then the latest on a topic you choose with a three-sentence catch-up. | `news.google.com` | workflow | research |
| [Research brief](agents/research-brief) | Writes a short, sourced research brief on a topic from Wikipedia, arXiv and Google News: what it is, the key facts, what changed recently, and open questions — with a link for every claim. | `wikipedia.org`, `arxiv.org`, `news.google.com` | goal | research |
| [Amazon order history](agents/amazon-order-history) | Lists your recent Amazon orders, with dates, items, totals and status, and adds up what you spent. | `amazon.com`, `amazon.in`, `amazon.co.uk` +1 | goal | shopping |
| [Flight price check](agents/flight-price-check) | Looks up a route on Google Flights and reports the cheapest options for your dates: price, airline, times and stops, and whether it is under your budget. | `www.google.com` | goal | shopping |
| [Price watch](agents/price-watch) | Checks a product page on a major store and tells you the current price, whether it is in stock, and whether it has dropped below your target. | `amazon.com`, `amazon.in`, `amazon.co.uk` +6 | goal | shopping |
| [LinkedIn inbox replies](agents/linkedin-inbox) | Reads your unread LinkedIn messages and writes short, friendly replies in your style. | `linkedin.com` | goal | social |
| [X mentions digest](agents/x-mentions-digest) | Reads your recent mentions on X (Twitter) and sorts them: questions that deserve a reply, nice things people said, criticism worth reading, and spam — each with a link. | `x.com` | goal | social |

**Runs as**: *goal* agents are plain-English instructions that kweo's agent follows in a window of its own (the most
robust kind: they read pages the way you do); *workflow* agents run a fixed kweo workflow; *Python* agents run in kweo's
contained Python with the kweo library and their own key.

Agents that can do something you can't undo (send a message, submit a form) **default to drafting**. You turn that on.
Suggested schedules start **off**.

## Write your own

```sh
kweo agent init my-agent           # a working template (--kind goal|python|workflow)
kweo agent validate my-agent       # check agent.yaml and see its permission screen
kweo agent test my-agent           # install it in your kweo, run it, print the result
kweo agent keygen                  # once: your author signing key (~/.kweo/agent-signing.key)
kweo agent publish my-agent        # pack + sign + submit to kweo's registry for review
```

The full guide (format, signing, review, the registry API): **[kweo.ai/developers/agents](https://kweo.ai/developers/agents)**.

## Contributing

Pull requests are welcome: a new agent, or a fix to one of these.

1. **One folder per agent**: `agents/<id>/agent.yaml`, a `README.md`, and any files it runs (`main.py`, `workflow.yaml`).
   The id is 3–40 lowercase letters, digits and dashes, and it is the folder's name.
2. **Least privilege.** List every site the agent opens (and nothing more) in `sites`, and only the `permissions` it
   needs. kweo's review fails an agent whose instructions or code name a site it doesn't declare.
3. **Safe defaults.** Anything irreversible (send, post, submit, pay, delete) is behind a boolean input that defaults to
   `false`, so the agent drafts and the person decides. Never take passwords, keys or card numbers as inputs (kweo types
   saved passwords itself), and never read cookies or page storage.
4. **Say what not to do.** Good goals list what the agent must not touch: "don't mark anything as read", "never start a
   booking".
5. **Validate** with `kweo agent validate agents/<id>` before you open the PR. Bump `version` for any change: published
   versions are immutable.

Agents in this repository are published to kweo's registry by kweo after review. To publish your own agent under your
own name, use `kweo agent publish` from your own repository; it goes through the same review.

## License

Apache-2.0. See [LICENSE](LICENSE).
