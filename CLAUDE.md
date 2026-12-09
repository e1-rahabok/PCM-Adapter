# CLAUDE.md

The project's rules are in [CLAUDE-PROJECT.md](CLAUDE-PROJECT.md), loaded with this file.

@CLAUDE-PROJECT.md

## Mandatory rules

1. Report only what is done and merged. When the author corrects a behaviour, open a pull request in the same turn that writes the rule or check, and link it; until it merges, say it is not in force. Checked by: flagged phrases in committed text; QA reads the thread.
2. Before acting, read the repository's README.md, the workspace's [ROADMAP.md](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/ROADMAP.md), the files the task touches and the Agent E2 glossary; list them in the first message. Checked by: QA reads the first message.
3. Take every VMware fact from an Agent E2 file, and decide domain questions from them yourself. Checked by: a QA row for each fact.
4. Claude decides design, method and tooling, and says why; never ask the author to approve, choose, merge or open a branch. Until release 1.0 is out, ask nothing about infrastructure, CI, repository settings, emails or tooling: decide, or record it for later. Ask the author only for input no file holds (scope, field facts, money), saying what it is, why, what each option changes, and a recommendation. Ask the author to act only after a real attempt with every tool failed; give the attempt and its error. Checked by: QA reads each ask.
5. Specification first, then build, in the open milestone only. Never edit generated code by hand, nor weaken, skip or delete a test or check. Checked by: the milestone gate; QA reads the whole change.
6. Architect, builder and QA are separate threads; none checks its own work. QA runs every scenario itself, with proof in each row. Checked by: the QA mark on each ticked roadmap line.
7. One branch and one pull request per change, with the attribution lines and one `Roadmap:` line. Merge when checks and QA pass. Checked by: the roadmap ledger; the branch cleanup run.
8. Never commit or print a credential or a private address. Wait for the author before changing the lab, deleting data or spending US$10 or more. Use no model Fable 5.2, and Opus 5.5 only with the author's word. Checked by: the secret check and the address check.
9. Text a person reads: plain words, no internal ID, code name, undefined abbreviation, slogan or "X, not Y". Replies to the author: bullets, short sentences, no thanks or apology. Checked by: the style check.
10. Platform memory holds only pointers; every rule lives in a repository file. When work remains, end the session with the next prompt. Checked by: QA quotes the memory.
11. Write each ruling of the author word for word into spec/author-input and the requirement or roadmap line it changes, before any thread acts on it; the architect re-reads spec/author-input for rulings on its subject before each hand-off; a thread told an unrecorded ruling sends it to the architect and waits. Checked by: QA compares each ruling with the spec.

## Task files

Read only the one that matches the task, in the workspace's [method folder](https://github.com/e1-rahabok/private-cloud-workspace/tree/main/method): roles-and-order-of-work.md (roles, hand-offs, milestones), quality-assurance.md, replies-and-questions.md, requirements-and-tests.md, writing.md, spending.md, git-and-merging.md, where-rules-live.md, project-chat-and-threads.md, conversions.md (porting a drawing or page), lab-vercel-domain.md.
