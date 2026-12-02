# Requirements: clean-up of PCM-Adapter

The clean-up of PCM-Adapter in milestone M2 of the workspace's [ROADMAP.md](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/ROADMAP.md), R-REPO-009 after release 1.0: knowledge pages that belong to Agent E2. Question IDs point at the interview ([round 1](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/author-input/interview-round-1.md), [round 2](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/author-input/interview-round-2.md), [round 3](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/author-input/interview-round-3.md), [round 4](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/author-input/interview-round-4.md)); other IDs are explained in the [glossary](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/glossary.md).

## Knowledge in the right place

### R-REPO-001 Every fact in the VCF vCommunity Adapter's knowledge pages exists in Agent E2 first

Milestone: M2.

Why: Agent E2 owns the domain knowledge (DESIGN-2), so a fact found only in the adapter's pages is a second master.

Source: SCOPE-3 (the adapter's documentation points to the knowledge instead of repeating it); DESIGN-2 (Agent E2 owns domain knowledge).

- Given VCF vCommunity Adapter's knowledge pages: [docs/concepts/capacity-management.md](https://github.com/e1-rahabok/PCM-Adapter/blob/main/docs/concepts/capacity-management.md), [docs/concepts/kpi-scoring-models.md](https://github.com/e1-rahabok/PCM-Adapter/blob/main/docs/concepts/kpi-scoring-models.md), and the explanatory sections of the pages in [docs/reference/metrics](https://github.com/e1-rahabok/PCM-Adapter/tree/main/docs/reference/metrics)
- When their facts are compared with Agent E2's knowledge base
- Then every fact is found in a knowledge file, or is quoted word for word in a Q-E2 question in agent-e2's [author-questions.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/author-questions.md), with the adapter page and the commit it came from, so the author chooses what enters the knowledge (agent-e2 adds source documents only from the author)
- And a fact that contradicts the knowledge base is quoted the same way, beside the knowledge file it contradicts, for the author to settle
- And only then is the page trimmed by R-REPO-002; git keeps the page, and the question keeps each fact that was not in the knowledge base, so none is dropped

Test scenarios:
- T-REPO-001a (anywhere, manual with an AI comparison): extract the claims of each adapter page; for each, name the knowledge file and line that holds it, or the Q-E2 question that quotes it. Expect a complete table with no claim unaccounted for, kept in the pull request that trims the pages (R-REPO-002).

### R-REPO-002 VCF vCommunity Adapter's documentation keeps only what the adapter does

Milestone: M2.

Why: a concept page in the adapter repeats Agent E2's knowledge and drifts from it.

Source: SCOPE-3; the author's message of 2026-11-26 naming the adapter's concept and metric pages as knowledge that belongs to Agent E2.

- Given VCF vCommunity Adapter's documentation after R-REPO-001
- When a reader opens a metric or concept page
- Then it describes what the adapter computes and publishes (keys, inputs, settings, states) and how to install and run it
- And for what a metric means and how to use it, it links to the Agent E2 knowledge file
- And the README presents the adapter as one of three parts that work together, with links to Agent E2 and PCM (Private Cloud Manager, the web app), and names the simplest deployment: the pak file alone

Test scenarios:
- T-REPO-002a (anywhere, manual review by a fresh session): read every page of the adapter's docs; expect no explanation of a metric's meaning beyond one sentence, and a knowledge link on each metric page.
- T-REPO-002b (anywhere, automated by the adapter's existing link check, [check_links.py](https://github.com/e1-rahabok/PCM-Adapter/blob/main/tools/check-docs/check_links.py)): expect no broken link after the pages are trimmed.

### R-REPO-009 The adapter's documentation links to isvara.io's articles

Milestone: after release 1.0 (the author, 2026-12-02).

Why: isvara.io's articles are written for people from the knowledge files, which are written for a model.

Source: SCOPE-3 (the adapter's documentation points to the knowledge); [SCOPE-8](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/brief.md) (isvara.io's articles from Agent E2's knowledge files).

- Given the adapter's metric and concept pages after R-REPO-002, which link to Agent E2's knowledge files
- When isvara.io's rebuilt site is switched over in M7
- Then each link to a knowledge file becomes a link to the article written from it

Test scenarios:
- T-REPO-009a (anywhere, automated, in two parts of the adapter's link check, [check_links.py](https://github.com/e1-rahabok/PCM-Adapter/blob/main/tools/check-docs/check_links.py), to extend; it holds no test of these links today): a function `find_knowledge_link_problems` reads Markdown text and returns each link to a file under agent-e2's `knowledge/` or `ai-knowledge/`, and each link to isvara.io whose address is not an article address. A unit test runs it on fixtures now: expect a knowledge link, the bare site and `/download` returned, and an article address and a link to another site not returned. The check does not run on the repository's pages before M7, because R-REPO-002 requires those pages to link the knowledge files until then.
- T-REPO-009b (anywhere, automated, runs in M7 after the switch-over): the same function over the pages in scope, with the allowlist below applied to README.md only, returns nothing. A fixture README with a bare-site link outside its allowed lines, or any page of `docs/` with a link to `/download`, returns it.

Scope and terms of R-REPO-009:
- The pages in scope are the Markdown files of `docs/`, README.md and CONTRIBUTING.md. The files of `spec/` are out of scope: they name the knowledge files as text, to say what the pages link.
- An article address is `https://isvara.io/read/<book>/<page>`, with an optional `#<section>`, where the book and the page name a chapter page that isvara.io's chapter index lists.
- The bare site and `/download` are links to isvara.io that are not articles. The function always returns them (T-REPO-009a). The repository run (T-REPO-009b) removes from its result only the links of README.md's presentation of the three parts and its download line, so the allowlist is these two addresses, in README.md, and nowhere else.
