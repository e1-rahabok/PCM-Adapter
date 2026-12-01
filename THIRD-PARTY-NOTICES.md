# Third-party notices

What this repository holds or ships that is not the author's, with its owner, its licence and where it is used (R-WS-032 in the workspace's [workspace.md](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/requirements/workspace.md)). The repository has no licence file until the author answers Q-WS-147.

## The upstream project

The VCF vCommunity Adapter began as a fork of the VCF Operations vCommunity management pack by vmbro and its contributors (github.com/vmbro/VCF-Operations-vCommunity). The source files keep the upstream header (`Copyright 2026 VCF Operations vCommunity Management Pack`, with the upstream author's name and work address); the audit of 2026-12-01 left them in place (accepted by the author).

- Licence: isvara's dashboard blueprint code records the upstream licence as CC BY-NC 4.0. The audit has not read the upstream terms, and this repository holds no copy of them.
- Permission the author holds, in the author's words: "settled already. Close this" (the author, 2026-11-27, Q-WS-135) and "settled with the owner" (the author, 2026-12-01). No file records how it was settled. Until the author records it, the terms of the upstream licence apply to the code derived from it.

## Libraries

[`Management Pack/adapter_requirements.txt`](Management%20Pack/adapter_requirements.txt) pins the libraries the adapter runs with, and CI audits it with `pip-audit`.

| Package | Owner | Licence | Used for |
| --- | --- | --- | --- |
| `vmware-aria-operations-integration-sdk` | Broadcom | Apache-2.0 | building the management pack (`mp-build`) |
| `vmware-aria-operations-integration-sdk-lib` | Broadcom | Apache-2.0 | the runtime library that the container provides (`aria.ops`) |
| `pyvmomi` | Broadcom | Apache-2.0 | calls to vCenter |
| `requests` | Python Software Foundation | Apache-2.0 | REST calls to vCenter and file transfers |
| `cryptography` | the cryptography authors | Apache-2.0 or BSD-3-Clause | the generated certificate of the unit tests only |

## Images

The screenshots under `docs/` and the adapter's icon show the VCF Operations interface, which Broadcom owns. Not checked: who took each image; the author confirms this before the list is final.
