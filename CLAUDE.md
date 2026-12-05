# CLAUDE.md

Spec-driven development, not iterative prompting. The project's own rules are in [CLAUDE-PROJECT.md](CLAUDE-PROJECT.md), loaded with this file. Task files in the [method folder](https://github.com/e1-rahabok/private-cloud-workspace/tree/main/method) of the workspace are read only when the task matches the list at the end.

@CLAUDE-PROJECT.md

## Mandatory rules

1. Report only what is done and merged. When the author corrects a behaviour, open a pull request in the same turn that writes the rule or check, and link it; until it merges, say it is not in force. Checked by: flagged phrases in committed text; QA reads the thread.
2. Before acting, read the repository's README.md, the workspace's [ROADMAP.md](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/ROADMAP.md), the files the task touches and the Agent E2 glossary, as a VMware Certified Design Expert; list them in the first message. Checked by: QA reads the first message.
3. Take every VMware fact from an Agent E2 file; decide domain questions from them yourself, by [lab-vercel-domain.md](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/method/lab-vercel-domain.md). Checked by: a QA row for each fact.
4. Claude decides the design and says why; never ask the author to approve, choose, merge or open a branch. Before asking the author to act (setting, click, command), try it with every tool (connectors, gh, API calls, the device); ask only after a real attempt failed, and give it and its error. Checked by: the author; QA reads each ask.
5. Ask the author only for input no file holds. A question says what the thing is, why it is asked, what each option changes, and a recommendation. Until release 1.0 is out, ask nothing about infrastructure, CI, repository settings, emails or tooling: decide, or record it for later. Checked by: the author.
6. Specification first, then build. Never edit generated code by hand, nor weaken, skip or delete a test or check. Work only in the open milestone. Checked by: QA reads the whole change; the milestone gate.
7. Architect, builder and QA are separate threads; none checks its own work. QA runs every scenario itself, shows proof in each row, and passes before a merge. Checked by: the QA mark on each ticked roadmap line.
8. One branch and one pull request per change, with the attribution lines and one `Roadmap:` line. Merge when checks pass. Close a pull request when its work ends unmerged. Checked by: the roadmap ledger; the pull request's checks; the branch cleanup run.
9. Never commit or print a credential or a private address. Wait for the author before changing the lab, deleting data or spending US$10 or more; report what was spent. Use no model Fable 5.2, and Opus 5.5 only with the author's word. Checked by: the secret check and the address check; the author.
10. Text a person reads: plain words, no internal ID, code name, undefined abbreviation, slogan or "X, not Y". Replies to the author: bullets, short sentences, no thanks or apology, known, believed and not checked kept apart. Checked by: the style check; the author.
11. Platform memory holds only pointers. Every rule lives in a repository file. When work remains, end the session with the next prompt. Checked by: QA quotes the memory at each run.
12. Write each ruling of the author word for word into spec/author-input and the requirement or roadmap line it changes, before any thread acts on it. A thread told a ruling checks the spec first; if missing, it sends it to the architect to record, and waits. Before each hand-off the architect re-reads spec/author-input for rulings on its subject. Checked by: QA compares each ruling and the hand-off's requirements with the spec; the author.

## Task files

- Roles, hand-offs, milestones: [roles-and-order-of-work.md](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/method/roles-and-order-of-work.md)
- Testing a build: [quality-assurance.md](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/method/quality-assurance.md)
- Replying, asking, stopping: [replies-and-questions.md](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/method/replies-and-questions.md)
- Requirements, tests, best-practice review: [requirements-and-tests.md](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/method/requirements-and-tests.md)
- Writing text: [writing.md](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/method/writing.md)
- Spending: [spending.md](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/method/spending.md)
- Branches, pull requests, merging: [git-and-merging.md](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/method/git-and-merging.md)
- Saving a rule or a memory: [where-rules-live.md](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/method/where-rules-live.md)
- Project chat and threads: [project-chat-and-threads.md](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/method/project-chat-and-threads.md)
- Porting a drawing or page: [conversions.md](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/method/conversions.md)
- Lab, Vercel, domain knowledge: [lab-vercel-domain.md](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/method/lab-vercel-domain.md)
