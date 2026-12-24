# VCF vCommunity Adapter requirements

What [PCM-Adapter](https://github.com/e1-rahabok/PCM-Adapter) must do in release 1.0, written from the author's answers in [interview round 1](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/author-input/interview-round-1.md) and the workspace's [brief](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/brief.md) and [system design](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/design/system.md). Short names and IDs are explained in the [glossary](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/glossary.md).

The pack keeps its identity: adapter kind `vCommunity`, display name "VCF vCommunity Adapter" and key prefix `vCommunity|` ([CONSTRAINT-2](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/brief.md)).

## Scope and conventions

- **Area:** the management pack in VCF Operations, its build and lab tools, and its side of two contracts: [C1, the KPI definitions](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/glossary.md#c1), and [C2, the KPI metric keys](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/glossary.md#c2), both described in [contracts](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/design/system.md#contracts).
- **Milestones** ([ROADMAP.md](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/ROADMAP.md)): R-ADP-005 to R-ADP-008, R-ADP-010, R-ADP-011 and R-ADP-025 belong to M2, and R-ADP-018 to R-ADP-023, R-ADP-026 and R-ADP-029 to R-ADP-031 to M8, the PCM live demo. R-ADP-019, R-ADP-020 and R-ADP-023 are needed before M8's first slice, the first live cluster in PCM. R-ADP-013 to R-ADP-017, the state codes, come after release 1.0 ([DESIGN-17](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/design/system.md)). R-ADP-007 is needed before M8 goes past its first slice, when PCM also reads hosts, VMs and vCenter. R-ADP-024 depends on the new lab repository [lab-build](https://github.com/e1-rahabok/lab-build) and comes after release 1.0 ([SCOPE-17](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/brief.md)).
- **Keys** start with `vCommunity|` ([CONSTRAINT-2](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/brief.md)).
- **The adapter may change anything.** No installed instance or upgrade path needs protecting: Q-WS-I4 and Q-WS-2 in [round 1](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/author-input/interview-round-1.md), recorded as SCOPE-7 in the workspace's [brief](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/brief.md), with CONSTRAINT-2 for the identity the pack keeps.
- **How lab scenarios run.** From the author's laptop over VPN, with the repository's own tools ([tools/README.md](https://github.com/e1-rahabok/PCM-Adapter/blob/main/tools/README.md)): [build.ps1](https://github.com/e1-rahabok/PCM-Adapter/blob/main/tools/build/build.ps1), [install.ps1](https://github.com/e1-rahabok/PCM-Adapter/blob/main/tools/install/install.ps1), [restart.ps1](https://github.com/e1-rahabok/PCM-Adapter/blob/main/tools/restart/restart.ps1), then one collection cycle, then [validate.ps1](https://github.com/e1-rahabok/PCM-Adapter/blob/main/tools/validate/validate.ps1). This sequence is called "install and validate" below. The live validation checks the build installed on the lab, so a lab scenario passes only after that build is installed ([validate.md](https://github.com/e1-rahabok/PCM-Adapter/blob/main/tools/validate/validate.md#L12)).
- **Test names marked "(new)"** do not exist yet. Each is written as part of its requirement.

## Pack identity

### R-ADP-001 Dropped: the pack has its own identity in VCF Operations

Source: [CONSTRAINT-2](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/brief.md).

Dropped by CONSTRAINT-2: the pack keeps adapter kind `vCommunity`, display name "VCF vCommunity Adapter", manifest name `iSDK_vCommunity`, its image and its pak name.

### R-ADP-002 Dropped: every key has the new prefix, set in one place

Source: [CONSTRAINT-2](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/brief.md).

Dropped by CONSTRAINT-2: every key keeps the prefix `vCommunity|`.

### R-ADP-003 Dropped: the old pack is replaced on the lab

Source: [CONSTRAINT-2](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/brief.md).

Dropped by CONSTRAINT-2: with the identity kept, the pack is upgraded in place and keeps its history.

### R-ADP-004 Dropped: the shipped content uses the new keys and names

Source: [CONSTRAINT-2](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/brief.md).

Dropped by CONSTRAINT-2: the shipped content keeps its keys and its names, "vCommunity" included.

### R-ADP-005 No file names the old repository

Milestone: M2. The pack's identity names stay (CONSTRAINT-2): adapter kind `vCommunity`, display name "VCF vCommunity Adapter", manifest name `iSDK_vCommunity`, key prefix `vCommunity|`, its image and its pak name.

Why: an old name sends a reader or a link to a repository that no longer exists.

Source: Q-WS-3 in [round 1](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/author-input/interview-round-1.md) ("agree": one pull request per repository, archive files left as they are); Q-WS-80 in [round 2](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/author-input/interview-round-2.md) (the dated engineering reviews and the README's sentence about the vCommunity keep the old name).

- Given the files git tracks in the PCM-Adapter repository, outside the dated engineering reviews and `spec/requirements/`, which names the old names and phrases to forbid them
- When they are searched
- Then none contains "VCF-vCommunity-Adapter" or "private-cloud-management", the old names of two repositories
- And the README badges, the link in [resources.properties](https://github.com/e1-rahabok/PCM-Adapter/blob/main/Management%20Pack/resources/resources.properties#L7), the release command in [validate.md](https://github.com/e1-rahabok/PCM-Adapter/blob/main/tools/validate/validate.md#L135) and the image path in [dark-site.md](https://github.com/e1-rahabok/PCM-Adapter/blob/main/docs/installation-guide/dark-site.md#L48) and [system-requirements.md](https://github.com/e1-rahabok/PCM-Adapter/blob/main/docs/installation-guide/system-requirements.md#L19) carry no old repository name

Test scenarios:
- T-ADP-005a (anywhere, automated by [test_repository_names.py](https://github.com/e1-rahabok/PCM-Adapter/blob/main/Management%20Pack/tests/test_repository_names.py), run in CI like [test_docs_links.py](https://github.com/e1-rahabok/PCM-Adapter/blob/main/Management%20Pack/tests/test_docs_links.py)): run `git ls-files`, read each text file outside the archive, and search for the two old repository names; expect no match outside the engineering reviews and `spec/requirements/`, which names them to forbid them.

### R-ADP-025 One name for the management pack

Milestone: M2.

Why: six names for one pack made readers ask whether they were six things (DESIGN-6).

Source: DESIGN-6 (guessable names, one word per concept); CONSTRAINT-2 (the display name "VCF vCommunity Adapter" stays). An audit on 2026-11-27 found six names for the pack in the PCM-Adapter repository.

- Given the files git tracks in the PCM-Adapter repository, outside the dated engineering reviews and `spec/requirements/`, which names the old names and phrases to forbid them
- When a file names the management pack
- Then it uses "VCF vCommunity Adapter", and "the adapter" only after that name in the same file
- And no file uses "vCommunity MP", "vCommunity Management Pack" or "the pack" for it
- And "PCM-Adapter" names only the repository
- And the copyright lines at the top of the code files stay as they are

Test scenarios:
- T-ADP-025a (anywhere, automated by [test_repository_names.py](https://github.com/e1-rahabok/PCM-Adapter/blob/main/Management%20Pack/tests/test_repository_names.py), the test of T-ADP-005a): read each tracked text file outside the engineering reviews and `spec/requirements/`, which names the phrases to forbid them; skip each code file's copyright line and the author line under it; expect no "vCommunity MP", no "vCommunity Management Pack" and no "the pack" as whole words in any case ("the package" does not match).

## Metric keys and names

### R-ADP-006 A metric's label equals the Agent E2 catalog name

Milestone: M2.

Why: the author's knowledge names each metric in Agent E2's catalog, so a different label in VCF Operations shows the same part under two names.

Source: Q-WS-1 in [round 1](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/author-input/interview-round-1.md) ("For key, adapter is correct. For name, Agent E2 is correct."); Q-WS-89 in [round 2](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/author-input/interview-round-2.md) (a key column in every catalog row); Q-WS-88 in [round 3](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/author-input/interview-round-3.md) (the run queue is per vCPU); [SCOPE-7](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/brief.md); [DESIGN-2](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/design/system.md), Agent E2 as the source of domain knowledge.

- Given a KPI row in any of the six KPI modules under [Management Pack/app/metrics](https://github.com/e1-rahabok/PCM-Adapter/tree/main/Management%20Pack/app/metrics)
- When the adapter definition is built
- Then the row's key is its adapter name, as today
- And its label, the name VCF Operations shows, is the catalog's metric name without its unit
- And this holds for the 11 VM Performance and Guest OS Performance rows that have no catalog label today, with the Guest OS run queue row named "Peak run queue length per vCPU" after agent-e2 renames it
- And the KPI definitions check matches adapter rows to catalog rows by key, using the catalog's key column
- And the known name gaps in [the KPI definitions check](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/contract-checks/kpi_definitions.py) (`NAME_GAPS`) are empty

Test scenarios:
- T-ADP-006a (anywhere, automated by [contract-checks/kpi_definitions.py](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/contract-checks/kpi_definitions.py) through `uv run contract-checks/run_all.py`): with `NAME_GAPS` emptied; expect 0 differences for all six KPIs.
- Its lab check is T-ADP-026a, in M8 ([R-ADP-026](#r-adp-026-the-installed-pack-matches-the-catalog-on-the-lab)).

### R-ADP-007 The declared keys equal the published keys

Milestone: M2.

Why: a key published but not declared, or declared but never published, makes the pack's list of metrics disagree with its data.

Source: Q-WS-29 in [round 1](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/author-input/interview-round-1.md) (its recommendation: fix issue [#85](https://github.com/e1-rahabok/PCM-Adapter/issues/85) before PCM reads host, VM and vCenter keys; the answer does not change that); the author on issue #85, 2026-11-28: "Verify against live instance."

- Given every object type the adapter publishes on: cluster, host, VM, datastore, vCenter, vSphere World, datacenter, and its own types
- When the adapter definition is compared with what the collectors publish
- Then each published key is declared, with the same groups and spelling
- And each declared key is published by some collector
- And the case in issue #85 is fixed in the code, including the cluster property declared as `Host Isolation` ([definition.py](https://github.com/e1-rahabok/PCM-Adapter/blob/main/Management%20Pack/app/definition.py#L336)) and published as `Response \ Host Isolation` ([ha_properties.py](https://github.com/e1-rahabok/PCM-Adapter/blob/main/Management%20Pack/app/properties/cluster/ha_properties.py#L12))

Test scenarios:
- T-ADP-007a (anywhere, automated by [test_declared_keys.py](https://github.com/e1-rahabok/PCM-Adapter/blob/main/Management%20Pack/tests/test_declared_keys.py)): build the definition; run every collector against the fakes; expect the two key sets to be equal, for each object type.
- Its lab check is T-ADP-026b, in M8 ([R-ADP-026](#r-adp-026-the-installed-pack-matches-the-catalog-on-the-lab)). Issue #85 stays open until that check passes.

### R-ADP-008 Each sub-metric reads the statistic its catalog name states

Milestone: M2.

Why: a sub-metric that reads another statistic than its name states gives a number the reader misjudges.

Source: Q-WS-19 in [round 1](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/author-input/interview-round-1.md) ("20-second. If a metric does not have the word peak, it's likely a 5-minute average."); Q-WS-81 in [round 2](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/author-input/interview-round-2.md) (the catalog's interval is the rule); [SCOPE-7](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/brief.md); [ASSUMPTION-8](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/brief.md) (`net|droppedTxPct_max` is the 20-second peak of dropped TX packets, Q-WS-137 in [round 6](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/author-input/interview-round-6.md)).

- Given a KPI row whose catalog limits are given for the `20s` interval, a 20-second peak
- When the adapter reads its input from VCF Operations
- Then it reads a 20-second peak stat: one whose key contains `20_sec_peak`, or `net|droppedTxPct_max`, which VCF Operations names Peak Transmitted Packet Dropped within collection cycle
- And a row whose catalog limits are given for `5m` reads a 5-minute value
- And each `Metric` row in [kpi_score.py](https://github.com/e1-rahabok/PCM-Adapter/blob/main/Management%20Pack/app/metrics/kpi_score.py#L67) records its interval, `20s` or `5m`
- And the KPI definitions check compares that interval with the catalog interval whose limits matched

Test scenarios:
- T-ADP-008a (anywhere, automated by [contract-checks/kpi_definitions.py](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/contract-checks/kpi_definitions.py), extended): for each matched row, expect the adapter's interval to equal the catalog interval that holds the matching limits.
- T-ADP-008b (anywhere, automated by [`Management Pack/tests/test_statistics.py`](../../Management%20Pack/tests/test_statistics.py)): for every `20s` row, expect it to read a 20-second peak stat: a key that contains `20_sec_peak`, or one of the listed peak keys without it, today only `net|droppedTxPct_max`; expect a `5m` row to read neither; expect each listed key to be read by a `20s` row. Known cases, settled by Q-WS-81 in round 2 (agent-e2 adds "peak" to the memory wait names) and Q-WS-137 in round 6: VM Network Dropped Tx reads `net|droppedTxPct_max` ([vm_performance_metrics.py](https://github.com/e1-rahabok/PCM-Adapter/blob/main/Management%20Pack/app/metrics/vm/vm_performance_metrics.py#L97)), the 20-second peak its catalog name says ([thresholds-performance.yaml](https://github.com/e1-rahabok/agent-e2/blob/main/ai-knowledge/catalog/thresholds-performance.yaml#L61)). The memory wait rows read a 20-second peak ([memory_wait.py](https://github.com/e1-rahabok/PCM-Adapter/blob/main/Management%20Pack/app/metrics/vm/memory_wait.py#L25)), but their catalog names have no "peak" ([thresholds-performance.yaml](https://github.com/e1-rahabok/agent-e2/blob/main/ai-knowledge/catalog/thresholds-performance.yaml#L39)).

## Scoring tables compared with the Agent E2 catalog

### R-ADP-009 Dropped: the scoring formula reproduces the catalog's worked examples

Source: DESIGN-4.

Dropped by DESIGN-4. The catalog holds no scoring rules or worked examples. The adapter's own tests ([test_kpi_score.py](https://github.com/e1-rahabok/PCM-Adapter/blob/main/Management%20Pack/tests/test_kpi_score.py)) cover its scoring code.

### R-ADP-010 The score bands equal the catalog's score rows

Milestone: M2.

Why: PCM shows the adapter's bands, and Agent E2 explains them from the catalog; the two must match for the explanation to hold.

Source: Q-WS-15 in [round 1](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/author-input/interview-round-1.md) ("All their logic should come from Agent E2. PCM Adapter must implement the same."); [SCOPE-7](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/brief.md); DESIGN-4.

- Given the catalog's score rows for Cluster Risk ([thresholds-risk.yaml](https://github.com/e1-rahabok/agent-e2/blob/main/ai-knowledge/catalog/thresholds-risk.yaml#L23)) and Cluster Consumption ([thresholds-capacity.yaml](https://github.com/e1-rahabok/agent-e2/blob/main/ai-knowledge/catalog/thresholds-capacity.yaml#L40)), and a score row for Cluster Performance that agent-e2 adds first (the catalog has none today)
- When the adapter colours a KPI value, in `band()` of [periodic_cluster_check.py](https://github.com/e1-rahabok/PCM-Adapter/blob/main/Management%20Pack/app/metrics/cluster/periodic_cluster_check.py#L97)
- Then its band limits (25, 50 and 75 on the health scale today) equal the catalog's score limits for that KPI

Test scenarios:
- T-ADP-010a (anywhere, automated by [contract-checks/kpi_definitions.py](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/contract-checks/kpi_definitions.py), extended to the `score` sections): expect the adapter's `RED_BELOW`, `ORANGE_BELOW` and `YELLOW_BELOW` to equal each catalog score row, after the "higher is worse" flip. A KPI with no score row in the catalog fails.
- T-ADP-010b (anywhere, automated by the existing tests `test_bands` and `test_a_value_on_a_limit_belongs_to_the_better_band` in [test_periodic_cluster_check.py](https://github.com/e1-rahabok/PCM-Adapter/blob/main/Management%20Pack/tests/test_periodic_cluster_check.py#L84)): expect them to pass.

### R-ADP-011 The closure levels equal the catalog's

Milestone: M2.

Why: a cluster closes for business at the level the knowledge sets, and Agent E2 explains the verdict PCM shows (DESIGN-18).

Source: Q-WS-15 and Q-WS-16 in [round 1](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/author-input/interview-round-1.md) (Q-WS-16: "agree", one Cluster Risk level for every cluster); Q-WS-138 in [round 6](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/author-input/interview-round-6.md) (both levels kept as Agent E2's practice; release 1.0 applies the production level to every cluster); SCOPE-7 in the workspace's [brief](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/brief.md); DESIGN-18 in its [system design](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/design/system.md).

- Given the catalog's Close for Business decisions in [thresholds-capacity.yaml](https://github.com/e1-rahabok/agent-e2/blob/main/ai-knowledge/catalog/thresholds-capacity.yaml#L55)
- When the Periodic Cluster Check decides Close for Business
- Then Consumption closes above 80 (red) and above 60 (orange), Performance below 20 (red) and below 40 (orange), as in `CLOSE_RED_BELOW` and `CLOSE_ORANGE_BELOW` ([periodic_cluster_check.py](https://github.com/e1-rahabok/PCM-Adapter/blob/main/Management%20Pack/app/metrics/cluster/periodic_cluster_check.py#L104))
- And Risk decides above 60 for every cluster
- And that level equals the catalog's production row, `closure-cluster-risk-prod`, which the catalog says release 1.0 applies to every cluster; the non-production row is Agent E2's practice and is not compared
- And the default window, 24 hours with 5 % of the worst samples ignored, equals the catalog's "95th percentile of the last 24 hours" (5th percentile for Performance)

Test scenarios:
- T-ADP-011a (anywhere, automated by [contract-checks/kpi_definitions.py](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/contract-checks/kpi_definitions.py), extended to the `decisions` section): expect every closure level, the Risk level against the production row, and the default period and percent, to equal the catalog.
- T-ADP-011b (anywhere, automated by the existing tests from `test_closure_levels_sit_inside_the_display_bands` to `test_open_when_healthy` in [test_periodic_cluster_check.py](https://github.com/e1-rahabok/PCM-Adapter/blob/main/Management%20Pack/tests/test_periodic_cluster_check.py#L98)): expect them to pass.
- Its lab check is T-ADP-026c, in M8 ([R-ADP-026](#r-adp-026-the-installed-pack-matches-the-catalog-on-the-lab)).

### R-ADP-012 Dropped: usable capacity is Total − HA − Buffer

Source: DESIGN-4.

Dropped by DESIGN-4. The formula is domain knowledge in Agent E2, and the adapter's existing test `test_consumption_is_against_usable_capacity` covers its code. Closing issue [#14](https://github.com/e1-rahabok/PCM-Adapter/issues/14) is the adapter repository's own work.

## Explicit data states

The adapter today publishes nothing for a row with no data. A Suite API "latest" read then returns the last old value as if it were current ([metrics/README.md](https://github.com/e1-rahabok/PCM-Adapter/blob/main/docs/reference/metrics/README.md#L138)). The author asked for this to be fixed in the adapter (Q-WS-28), so that PCM shows what the adapter publishes and says "No data" when it is stale ([SCOPE-5](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/brief.md)).

In release 1.0, only R-ADP-018 is built: a value from a partial read is not published. PCM shows "No data" for a stale value from the time of the value (R-LIVE-015 in [live-demo.md](https://github.com/e1-rahabok/private-cloud-manager/blob/main/spec/requirements/live-demo.md)). The state codes below, which say why a row has no value, come after release 1.0 ([DESIGN-17](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/design/system.md)).

The states use one code each:

| Code | State | Applies to | Meaning |
|---|---|---|---|
| 0 | Counted | row, KPI | The value is published and counts in the KPI; for a KPI, the score is published |
| 1 | Excluded when green | row | The value is published, and left out of the KPI while green |
| 2 | Not applicable | row, KPI | The object has nothing to measure: no host with memory tiering, no powered-on VM, or no running host |
| 3 | Not collected | row | VCF Operations does not collect an input, for example a policy counter that is off |
| 4 | No current data | row, KPI | An input has no sample in the last 10 minutes ([ops_stats.py](https://github.com/e1-rahabok/PCM-Adapter/blob/main/Management%20Pack/app/utils/ops_stats.py#L32)); for a KPI, no row has data |
| 5 | Read failed | row, KPI | A stats request to VCF Operations failed, fully or for part of the objects |
| 6 | No usable capacity | row, KPI | Cluster Consumption only: HA and the buffer leave nothing for VMs; the KPI is 100 |

### R-ADP-013 Every row and every KPI has a state, every cycle

Milestone: after release 1.0 ([DESIGN-17](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/design/system.md)).

Why: a blank row cannot tell the reader whether data is missing, not applicable or zero.

Source: Q-WS-28 in [round 1](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/author-input/interview-round-1.md) ("we should fix them in the PCM Adapter"); [SCOPE-7](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/brief.md) ("Data absent by design is made explicit by the adapter"); Q-WS-27 and [SCOPE-5](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/brief.md) (PCM says "No data" when a value is stale).

- Given an object with a KPI: a cluster, host or VM
- When a collection cycle publishes that KPI
- Then for each row the adapter publishes `vCommunity|<KPI>|State|<row key>` with one code from the table
- And for the KPI it publishes `vCommunity|<KPI>|State|<KPI key>`
- And the states carry the same timestamp as the values of that cycle
- And a row's value is published exactly when its state is 0 or 1
- And the code table is in the adapter's [Metrics reference](https://github.com/e1-rahabok/PCM-Adapter/blob/main/docs/reference/metrics/README.md) and in the C2 contract

Test scenarios:
- T-ADP-013a (anywhere, automated by `Management Pack/tests/test_data_states.py` (new)): for each of the six KPI modules, call its collect function with fakes for each state; expect one state per row and per KPI, a value exactly for states 0 and 1, and one timestamp for the cycle.
- T-ADP-013b (lab, automated by a new validate.ps1 check): install and validate; on every sampled cluster, host and VM, expect a state key for every row and KPI, no state older than the KPI's newest sample, and a value next to every state 0 or 1.

### R-ADP-014 Memory tiering rows say when a cluster has no tiering

Milestone: after release 1.0 ([DESIGN-17](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/design/system.md)).

Why: the physical lab has no memory tiering (CONSTRAINT-7), and an empty tiering row must say why instead of looking broken.

Source: Q-WS-28 and Q-WS-38 in [round 1](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/author-input/interview-round-1.md) (Q-WS-38: "the physical host does not have memory tiering"); [SCOPE-17](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/brief.md), the lab-build decision.

- Given a cluster where no host has an NVMe memory tier (`mem:NVMe|memory_tier_size` is 0 or missing)
- When Cluster Risk and Cluster Consumption are published
- Then Worst ESXi Active Memory, Worst ESXi Memory Tiering Latency, Cluster-wide ESXi DRAM Consumed and Cluster Memory Tiering Consumption have state 2
- And the same holds for the tiering row of ESXi Performance on such a host

Test scenarios:
- T-ADP-014a (anywhere, automated by `Management Pack/tests/test_data_states.py` (new)): hosts without the tier stat; expect state 2 on the four rows and no value.
- T-ADP-014b (lab, automated by the new validate.ps1 state check): install and validate; on every physical lab cluster, expect state 2 on the four rows.

### R-ADP-015 Bad network packets say when the policy counters are off

Milestone: after release 1.0 ([DESIGN-17](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/design/system.md)).

Why: with the policy counters off, the bad packets row has no data, and the reader must know it is a setting, not a healthy network.

Source: Q-WS-28 in [round 1](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/author-input/interview-round-1.md); the policy page [policy.md](https://github.com/e1-rahabok/PCM-Adapter/blob/main/docs/configuration-guide/policy.md#L7) (Total Packets Received and Transmitted are off by default).

- Given hosts that report the dropped and error packet counters, but not `net|packetsRx_summation_sum` and `net|packetsTx_summation_sum` ([host_bad_network_packets.py](https://github.com/e1-rahabok/PCM-Adapter/blob/main/Management%20Pack/app/metrics/host/host_bad_network_packets.py#L20))
- When Cluster Performance and ESXi Performance are published
- Then the bad packets row has state 3
- And when the two counters are on, the row has state 0 or 1

Test scenarios:
- T-ADP-015a (anywhere, automated by `Management Pack/tests/test_data_states.py` (new)): fake host stats with and without the two counters; expect state 3, then state 0 or 1.
- T-ADP-015b (lab, automated by the new validate.ps1 state check): with the lab policy as it is; expect state 3 if the counters are off. Then the counters are turned on (Q-WS-85); after one cycle, expect state 0 or 1. **Verify on the lab** that a counter turned off is absent from `stats/latest`, so that "off" can be told from "late".

### R-ADP-016 VM rows say when a cluster or host has no powered-on VM

Milestone: after release 1.0 ([DESIGN-17](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/design/system.md)).

Why: VM contention rows have nothing to measure without a powered-on VM, and a blank must not read as no contention.

Source: Q-WS-28 in [round 1](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/author-input/interview-round-1.md).

- Given a cluster or host with no powered-on VM
- When Cluster Performance or ESXi Performance is published
- Then the 8 VM contention rows have state 2
- And the KPI is scored from the rows that remain, with state 0, or has state 2 when none remains

Test scenarios:
- T-ADP-016a (anywhere, automated by `Management Pack/tests/test_data_states.py` (new)): a cluster whose VMs are all powered off; expect state 2 on the 8 rows.
- T-ADP-016b (lab, manual with the author, because it powers VMs off): on a lab host chosen by the author, with its VMs moved or powered off; expect state 2 on its ESXi Performance VM rows after one cycle.

### R-ADP-017 Cluster Consumption says when it is full or when no host runs

Milestone: after release 1.0 ([DESIGN-17](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/design/system.md)).

Why: a full cluster and a cluster with no running host both look like extreme values, and the reader needs to know which it is.

Source: Q-WS-28 in [round 1](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/author-input/interview-round-1.md); the two cases in [cluster_consumption_metrics.py](https://github.com/e1-rahabok/PCM-Adapter/blob/main/Management%20Pack/app/metrics/cluster/cluster_consumption_metrics.py#L336).

- Given a cluster whose hosts run, while HA and the buffer leave no usable capacity
- When Cluster Consumption is published
- Then the KPI is 100 with state 6, and the rows of that resource have state 6
- And given a cluster where no host runs (down, powered off, in maintenance mode or disconnected), the KPI and every row have state 2 and no value

Test scenarios:
- T-ADP-017a (anywhere, automated by `test_usable_zero_is_full_but_missing_usable_is_no_data` in [test_cluster_consumption_metrics.py](https://github.com/e1-rahabok/PCM-Adapter/blob/main/Management%20Pack/tests/test_cluster_consumption_metrics.py#L146), extended with the states): expect state 6, then state 2.
- T-ADP-017b (lab, manual with the author, because it puts hosts into maintenance mode): on a two-host cluster chosen by the author, with one host in maintenance mode and HA tolerating one failure; expect state 6 and a KPI of 100.

### R-ADP-018 A value built from a partial read is not published

Milestone: M8.

Why: a value built from a partial read looks normal and is wrong (DESIGN-17).

Source: Q-WS-28 in [round 1](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/author-input/interview-round-1.md) (its evidence names issue [#60](https://github.com/e1-rahabok/PCM-Adapter/issues/60): values from partial reads look normal); DESIGN-17 (in release 1.0, without the state code).

- Given a stats request that fails for one batch of objects ([ops_stats.py](https://github.com/e1-rahabok/PCM-Adapter/blob/main/Management%20Pack/app/utils/ops_stats.py#L155): "resources have no stats this cycle")
- When a row aggregates over those objects, for example the worst VM of a cluster
- Then the row and its KPI are not published that cycle
- And the log names the KPI and the number of objects not read
- And issue #60 is closed

Test scenarios:
- T-ADP-018a (anywhere, automated by `Management Pack/tests/test_data_states.py` (new)): a fake Suite API that answers HTTP 500 to the second batch, with a small batch size; expect no value on every row and KPI built from that read, and one log line per KPI.

## Key list from the live environment

PCM must take the keys it reads from a live environment (Q-WS-29). The adapter's part is to make the full key set visible on any one object, every cycle, so one read gives the list.

**How the keys are read today.** `GET /suite-api/api/resources?adapterKind=VMWARE&resourceKind=ClusterComputeResource` lists the clusters, then `GET /suite-api/api/resources/stats/latest?resourceId=<id>` returns every stat of one object, with `values[].stat-list.stat[].statKey.key`, `timestamps` and `data`. validate.ps1 does this ([validate.ps1](https://github.com/e1-rahabok/PCM-Adapter/blob/main/tools/validate/validate.ps1#L142)) and keeps the keys that start with the prefix. The adapter itself uses `POST /suite-api/api/resources/stats/latest/query` with a list of resource IDs and stat keys ([ops_stats.py](https://github.com/e1-rahabok/PCM-Adapter/blob/main/Management%20Pack/app/utils/ops_stats.py#L16)). The Suite API returns keys only. The names come from the Agent E2 catalog (R-ADP-006). A row with no data is missing from that read, so the list depends on the object. In release 1.0 the expected set comes from the module tables (R-ADP-007), and the lab read checks that no other key appears ([DESIGN-17](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/design/system.md)).

Two other endpoints may give the declared keys with their names: `GET /suite-api/api/resources/<id>/statkeys` and `GET /suite-api/api/adapterkinds/vCommunity/resourcekinds/<kind>/statkeys`. Neither is used in the repository. **Verify on the lab** what each returns for a vCenter cluster.

### R-ADP-019 One read of one object gives its full key set

Why: only a live read shows which keys VCF Operations really has, and a key missing from the expected set breaks PCM's page.

Source: Q-WS-29 in [round 1](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/author-input/interview-round-1.md) ("You will need to get from a live environment"); Q-WS-1 (key from the adapter, name from the catalog); DESIGN-17 (no state keys in release 1.0).

- Given one lab cluster, one host and one VM, after one collection cycle of the new pack
- When `GET /suite-api/api/resources/stats/latest?resourceId=<id>` is read for each, keeping the keys that start with `vCommunity|`
- Then every key found is in the expected set for its object type
- And the expected set for a cluster is the one listed in [Cluster keys](#cluster-keys) below
- And every expected key that no object of the type carries is listed, with the reason its row has no data

Test scenarios:
- T-ADP-019a (anywhere, automated by `Management Pack/tests/test_declared_keys.py` (new)): from the module tables (`GROUP`, `KPI_KEY`, `PUBLISHED_METRICS`), build the expected key set per object type; expect it to equal the keys the collectors publish with fakes.
- T-ADP-019b (lab, automated by a new validate.ps1 check that confirms the declared keys on the lab objects; PCM's key list itself comes from the module tables, R-LIVE-023): install and validate; for every sampled cluster, host and VM, expect no key outside the expected set, and a list of the expected keys not seen, each with its reason (for example no memory tiering, packet counters off).

## Periodic Cluster Check settings

The author asked how PCM gets the check's settings (Q-WS-31).

**How they are read today.** The settings are Advanced Settings of each VCF vCommunity Adapter instance, and are not published on the cluster ([periodic-cluster-check.md](https://github.com/e1-rahabok/PCM-Adapter/blob/main/docs/reference/metrics/periodic-cluster-check.md#L46)). `GET /suite-api/api/adapters?adapterKindKey=vCommunity` returns `adapterInstancesInfoDto[]`. Each instance has `resourceKey.resourceIdentifiers[]`, a list of `identifierType.name` and `value` pairs:

- `cluster_check_period_hours`: stored zero-padded, "01" to "24" ([periodic_cluster_check.py](https://github.com/e1-rahabok/PCM-Adapter/blob/main/Management%20Pack/app/metrics/cluster/periodic_cluster_check.py#L61))
- `periodic_cluster_check_time`: "HH:MM" in UTC
- `cluster_check_worst_percent`: 0 to 50
- `host`: the vCenter the instance collects

An empty value means the default: 24 hours, 00:00 and 5 %. validate.ps1 reads them this way ([validate.ps1](https://github.com/e1-rahabok/PCM-Adapter/blob/main/tools/validate/validate.ps1#L115) and [L270](https://github.com/e1-rahabok/PCM-Adapter/blob/main/tools/validate/validate.ps1#L270)). It takes the first instance's values for every cluster, which is wrong when two instances differ.

Linking a cluster to its instance takes three more steps:

1. Match the instance's `host` to the `VCURL` identifier of a VMware vCenter adapter instance ([adapter.py](https://github.com/e1-rahabok/PCM-Adapter/blob/main/Management%20Pack/app/adapter.py#L406)).
2. Find that instance's ID through `GET /suite-api/api/adapters?adapterKindKey=VMWARE`.
3. Query the clusters with that `adapterInstanceId` ([collectClusterData.py](https://github.com/e1-rahabok/PCM-Adapter/blob/main/Management%20Pack/app/collectors/cluster/collectClusterData.py#L70)).

**Verify on the lab** that a read-only account may call `GET /api/adapters`. Because this path is long, R-ADP-020 publishes the settings on each cluster.

### R-ADP-020 Each cluster carries its check settings and each result its window

Why: PCM shows the periodic cluster check, and it must read the check's settings and window from the adapter, the only place they exist.

Source: Q-WS-31 in [round 1](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/author-input/interview-round-1.md) ("PCM gets from the PCM Adapter"); [SCOPE-5](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/brief.md) (PCM shows what the VCF vCommunity Adapter publishes).

- Given a cluster collected by a VCF vCommunity Adapter instance
- When a collection cycle runs
- Then the cluster has the properties `vCommunity|Periodic Cluster Check|Period (hours)`, `vCommunity|Periodic Cluster Check|Time (UTC)` and `vCommunity|Periodic Cluster Check|Worst Percent`, with the values the check uses after defaults
- And each time the check publishes its four values, it also publishes the metric `vCommunity|Periodic Cluster Check|Window End`, the end of the window in UTC as epoch milliseconds, with the same timestamp
- And PCM can read both with the cluster, through `GET /suite-api/api/resources/<id>/properties` and `stats/latest`, with no read of the adapter instances

Test scenarios:
- T-ADP-020a (anywhere, automated by [test_periodic_cluster_check.py](https://github.com/e1-rahabok/PCM-Adapter/blob/main/Management%20Pack/tests/test_periodic_cluster_check.py), extended from `test_publish`): with set and empty settings; expect the three properties with the values in use, and Window End equal to the window the values cover.
- T-ADP-020b (lab, automated by validate.ps1 check 19, changed to read Window End and the properties of each cluster): install and validate after a window ends; expect each sampled cluster's properties to match its instance's Advanced Settings, and Window End to equal the latest window end.

## Credentials for the lab tools

### R-ADP-021 Reading and validating use a read-only account

Why: reading needs no right to change the lab, and the work stays read-only against VCF Operations (DESIGN-9).

Source: Q-WS-40 in [round 1](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/author-input/interview-round-1.md) ("agree": two DPAPI files in `$HOME\.secrets\`); [DESIGN-9](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/design/system.md), the decision on lab credentials.

- Given the author's laptop, with the read-only VCF Operations login saved as the DPAPI file `$HOME\.secrets\vcf-ops-readonly.xml` (Q-WS-84; `Export-Clixml`, the format in [validate.md](https://github.com/e1-rahabok/PCM-Adapter/blob/main/tools/validate/validate.md#L24): `Url` and `Credential`)
- When validate.ps1 or screenshot.ps1 runs with no `-SecretFile`
- Then it reads that file
- And no script reads `.secrets` inside the repository folder, as all four do today ([validate.ps1](https://github.com/e1-rahabok/PCM-Adapter/blob/main/tools/validate/validate.ps1#L32))
- And [tools/README.md](https://github.com/e1-rahabok/PCM-Adapter/blob/main/tools/README.md#L51), [validate.md](https://github.com/e1-rahabok/PCM-Adapter/blob/main/tools/validate/validate.md#L24) and [CLAUDE-PROJECT.md](https://github.com/e1-rahabok/PCM-Adapter/blob/main/CLAUDE-PROJECT.md) describe the two files

Test scenarios:
- T-ADP-021a (anywhere, automated by `Management Pack/tests/test_tool_secrets.py` (new)): read the `param` blocks of the four scripts; expect each default `-SecretFile` under `$HOME\.secrets\`, and the read-only file for validate.ps1 and screenshot.ps1.
- T-ADP-021b (lab, automated by validate.ps1): run it with the read-only file; expect exit 0 and every check that passes with the admin login to pass. **Verify on the lab** that the read-only account can read adapters, solutions and resources, and can open the pages screenshot.ps1 takes.

### R-ADP-022 Installing and restarting use the admin account

Why: installing and restarting the pack need admin rights, kept in a file of their own so reading never uses them (DESIGN-9).

Source: Q-WS-40 in [round 1](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/author-input/interview-round-1.md); [DESIGN-9](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/design/system.md).

- Given the admin login saved as the DPAPI file `$HOME\.secrets\vcf-ops-admin.xml` (Q-WS-84)
- When install.ps1 or restart.ps1 runs with no `-SecretFile`
- Then it reads the admin file
- And when it is given the read-only file, it stops with a message naming the admin file, before it uploads or stops anything

Test scenarios:
- T-ADP-022a (anywhere, automated by `Management Pack/tests/test_tool_secrets.py` (new)): expect the admin file as the default of install.ps1 and restart.ps1.
- T-ADP-022b (lab, automated by the install and validate sequence): install.ps1 and restart.ps1 with the admin file, then validate.ps1 with the read-only file; expect all three to pass.
- T-ADP-022c (lab, run once by hand): restart.ps1 with the read-only file; expect it to stop with the message and every Adapter Instance still collecting.

## Live checks and the tiering lab

### R-ADP-023 The inputs not yet seen live are checked on the lab

Why: the adapter compares against values of power and maintenance state that no fake can confirm.

Source: Q-WS-38 in [round 1](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/author-input/interview-round-1.md) (lab facts to confirm before M8's first slice); issue [#2](https://github.com/e1-rahabok/PCM-Adapter/issues/2) ("Verify on a live system"); [SCOPE-17](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/brief.md).

- Given the lab VCF Operations
- When a read-only script reads the lab hosts and VMs
- Then the values of `runtime|powerState` and `runtime|maintenanceState` that the adapter compares against are recorded for a powered-on host and a host in maintenance mode ([cluster_consumption_metrics.py](https://github.com/e1-rahabok/PCM-Adapter/blob/main/Management%20Pack/app/metrics/cluster/cluster_consumption_metrics.py#L73))
- And the VCF Operations version is recorded in the workspace's [system design](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/design/system.md#lab), section Lab
- And issue #2 is brought up to date: it still names the old Daily Cluster Check

Test scenarios:
- T-ADP-023a (lab, automated by a new read-only option of validate.ps1, with one manual step): the author puts one host into maintenance mode; the script reads both properties on every host; expect values that the adapter's comparison, with case and spaces ignored, classifies as the code expects.

### R-ADP-026 The installed pack matches the catalog on the lab

Why: the code's tests prove the code; only the installed pack on the lab proves what VCF Operations shows.

Source: [DESIGN-21](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/design/system.md) (every test scenario that needs the lab runs in M8); the sources of [R-ADP-006](#r-adp-006-a-metrics-label-equals-the-agent-e2-catalog-name), [R-ADP-007](#r-adp-007-the-declared-keys-equal-the-published-keys) and [R-ADP-011](#r-adp-011-the-closure-levels-equal-the-catalogs), and of [R-KPI-003](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/requirements/kpi-definitions.md#r-kpi-003-each-parts-key-and-name-agree-between-catalog-and-adapter).

Milestone: M8.

- Given the pack built from main after M2, installed and validated on the lab
- When its metric names, keys and Periodic Cluster Check results are read on the lab VCF Operations
- Then they equal what R-ADP-006, R-ADP-007 and R-ADP-011 require, as their tests that run anywhere already show on the code

Test scenarios:
- T-ADP-026a (lab, automated by a new [screenshot.ps1](https://github.com/e1-rahabok/PCM-Adapter/blob/main/tools/screenshot/screenshot.md) entry, reviewed by hand): install; open the metric tree of one lab cluster and one lab VM; expect the catalog names. **Verify on the lab:** the labels are declared on the adapter's own object type "Cluster Compute Resource" ([definition.py](https://github.com/e1-rahabok/PCM-Adapter/blob/main/Management%20Pack/app/definition.py#L310)), while the values land on the vCenter adapter's `ClusterComputeResource` ([collectClusterData.py](https://github.com/e1-rahabok/PCM-Adapter/blob/main/Management%20Pack/app/collectors/cluster/collectClusterData.py#L70)). Nothing yet shows that VCF Operations displays those labels on the vCenter objects.
- T-ADP-026b (lab, automated by a new validate.ps1 check): for one object of each type, read the `vCommunity|` keys from `GET /suite-api/api/resources/stats/latest?resourceId=<id>` and from `GET /suite-api/api/resources/<id>/properties`; expect each to be in the declared set. **Verify on the lab** that the properties endpoint returns the adapter's properties for a vCenter object. When it passes, close issue [#85](https://github.com/e1-rahabok/PCM-Adapter/issues/85) with the result.
- T-ADP-026c (lab, automated by validate.ps1 check 20): install and validate after a window has ended; expect the published Close for Business to follow the rule from the published Worst values on every sampled cluster.
- T-ADP-026d (lab, automated by a new read-only validate.ps1 check): on one lab VM, read the stat keys of `GET /suite-api/api/resources/<id>/statkeys`; expect `net|droppedTxPct_max` among them, the key the dropped TX row reads (Q-WS-137).

### R-ADP-024 Memory tiering is tested on nested hosts built by lab-build

Milestone: after release 1.0 ([SCOPE-17](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/brief.md)).

Why: the physical lab has no memory tiering (CONSTRAINT-7), so the tiering rows can be tested only on nested hosts.

Source: Q-WS-38 in [round 1](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/author-input/interview-round-1.md) ("Create the automatic build https://github.com/e1-rahabok/lab-build using Virtual ESXi"); [SCOPE-17](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/brief.md); requirements in [lab-build.md](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/requirements/lab-build.md).

Depends on lab-build: a cluster of nested ESXi hosts with an NVMe memory tier, monitored by the lab VCF Operations.

- Given that cluster, after one collection cycle of the new pack
- When the tiering rows are read
- Then Worst ESXi Active Memory, Worst ESXi Memory Tiering Latency, Cluster-wide ESXi DRAM Consumed and Cluster Memory Tiering Consumption have state 0 or 1 with a value
- And the inputs marked "not checked on a live host yet" have values: `mem|active_average` ([cluster_risk_metrics.py](https://github.com/e1-rahabok/PCM-Adapter/blob/main/Management%20Pack/app/metrics/cluster/cluster_risk_metrics.py#L212)) and `mem:NVMe|bandwidth.read_latest` ([memory_wait.py](https://github.com/e1-rahabok/PCM-Adapter/blob/main/Management%20Pack/app/metrics/vm/memory_wait.py#L26))
- And Memory Wait on a VM that reads from the tier is higher than its Memory Contention

Test scenarios:
- T-ADP-024a (lab, automated by the new validate.ps1 state check, pointed at the lab-build cluster): expect the four rows with state 0 or 1 and a value, and the two inputs present in `stats/latest`.
- T-ADP-024b (lab, automated by a lab-build load step, then validate.ps1): a VM on a tiered host whose memory exceeds the DRAM it may use; expect its VM Performance memory wait above its `mem|20_sec_peak_host_contentionPct`.

## Cluster keys

The value keys a cluster carries. After release 1.0, each row also gets a state key, `vCommunity|<KPI>|State|<row key>`, and each KPI a state key, `vCommunity|<KPI>|State|<KPI key>` (R-ADP-013). The keys after the prefix are the adapter's row names today.

| KPI | KPI key | Row keys | Defined in |
|---|---|---|---|
| Cluster Performance | `vCommunity\|Cluster Performance\|Cluster Performance Score` | Worst VM CPU Ready, Worst VM CPU Co-Stop, Worst VM Memory Latency, Worst VM Disk Latency, 90th Percentile VM CPU Ready, 90th Percentile VM CPU Co-Stop, 90th Percentile VM Memory Latency, 90th Percentile VM Disk Latency, Highest ESXi Bad Network Packets | [cluster_performance_metrics.py](https://github.com/e1-rahabok/PCM-Adapter/blob/main/Management%20Pack/app/metrics/cluster/cluster_performance_metrics.py#L28), [contention_by_vms.py](https://github.com/e1-rahabok/PCM-Adapter/blob/main/Management%20Pack/app/metrics/vm/contention_by_vms.py#L47) |
| Cluster Risk | `vCommunity\|Cluster Risk\|Cluster Risk Score` | Highest ESXi CPU Thread Utilization, Worst ESXi CPU Imbalance, Worst ESXi Memory Ballooned, Worst ESXi Memory Zip Swap, Worst ESXi Active Memory, Worst ESXi Memory Tiering Latency, Highest ESXi CPU Reservation, Highest ESXi Memory Reservation, Highest ESXi CPU Overcommit Ratio, Highest ESXi Memory Overcommit Ratio, Highest CPU Monster VM to Host Ratio, Highest Memory Monster VM to Host Ratio | [cluster_risk_metrics.py](https://github.com/e1-rahabok/PCM-Adapter/blob/main/Management%20Pack/app/metrics/cluster/cluster_risk_metrics.py#L349) |
| Cluster Consumption | `vCommunity\|Cluster Consumption\|Cluster Consumption Score` | Cluster-wide ESXi CPU Thread Utilization, Cluster-wide ESXi Memory Consumed, Cluster-wide ESXi DRAM Consumed, Cluster Memory Tiering Consumption, Cluster-wide ESXi Memory Ballooned, Cluster-wide ESXi Memory Zip Swap | [cluster_consumption_metrics.py](https://github.com/e1-rahabok/PCM-Adapter/blob/main/Management%20Pack/app/metrics/cluster/cluster_consumption_metrics.py#L284) |
| Periodic Cluster Check | none | Worst Cluster Performance, Worst Cluster Risk, Worst Cluster Consumption, Close for Business, Window End (new, R-ADP-020) | [periodic_cluster_check.py](https://github.com/e1-rahabok/PCM-Adapter/blob/main/Management%20Pack/app/metrics/cluster/periodic_cluster_check.py#L81) |

## Questions for round two

The questions on this file, with their decisions, are in the [interview, round 2](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/author-input/interview-round-2.md): Q-WS-72 to Q-WS-89. None is open.

### R-ADP-027 A new Adapter Instance checks the vCenter certificate

Why: an Adapter Instance in Trust on First Use mode connects to a vCenter without checking its certificate and sends the vCenter user and password, so a machine in the middle could read them; a new instance must verify unless the owner chooses otherwise on purpose.

Source: the security review of 2026-12-01 ([security-review.md](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/design/security-review.md), finding SEC-12); R-WS-037; DESIGN-24; ASVS V9.2; the author, 2026-12-01 (a fix for new Adapter Instances only).

Milestone: M4.

- Given an Adapter Instance created after this change
- When it is created with no certificate mode chosen
- Then its mode is Enabled or Pinned, and Trust on First Use is a mode the owner picks on purpose
- And an Adapter Instance created before this change keeps the mode it has
- And the adapter's documentation on TLS and security says which mode is the default and what Trust on First Use sends without verification

Test scenarios:
- T-ADP-027a (anywhere, automated by a unit test in `Management Pack/tests`, to write): a new instance's default mode is not Trust on First Use, and an existing instance configured with it still connects with it. A default left as Trust on First Use fails this.

### R-ADP-028 A pinned vCenter login stays pinned when the proxy sets a certificate file

Why: an administrator who pins a vCenter certificate chose to trust that one certificate and no chain; when the host sets `REQUESTS_CA_BUNDLE` or `CURL_CA_BUNDLE`, the library replaces a session-level setting of no chain check with the file, so the login of a Pinned or Trust on First Use instance fails on a self-signed vCenter before the fingerprint check runs, and the pin the administrator chose does not work.

Source: the security review of 2026-12-01 ([security-review.md](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/design/security-review.md), finding SEC-12); R-ADP-027; R-WS-037; DESIGN-24; ASVS V9.2; the PCM-Adapter pull request 155, which found the fault on a Cloud Proxy with the variable set.

Milestone: M4.

- Given an Adapter Instance in Pinned or Trust on First Use mode, and `REQUESTS_CA_BUNDLE` or `CURL_CA_BUNDLE` set in the environment
- When the adapter logs in to the vCenter REST API, reads from it and logs out
- Then each of the three calls carries the instance's own certificate setting on the call, so the environment variable changes none of them
- And a vCenter whose certificate matches the pin accepts the login
- And a vCenter whose certificate has another fingerprint receives no request: the connection fails closed with a fingerprint error
- And no code path turns certificate checking off outside the modes the owner chose

Test scenarios:
- T-ADP-028a (anywhere, automated by `test_pinned_rest_login_reaches_a_server_with_the_pinned_certificate` in `Management Pack/tests/test_library_collection.py`, to extend: the build sets `REQUESTS_CA_BUNDLE` with `monkeypatch.setenv`, as `test_guest_http.py` does, and the test runs with it set): a server with the pinned certificate receives the login. A login that still uses the session-level setting fails this when the variable is set.
- T-ADP-028b (anywhere, automated by `test_pinned_rest_login_sends_nothing_to_a_server_with_another_certificate` in the same file, to extend: the build sets the variable the same way): a server with another certificate sees no request and the call raises a fingerprint error. A build that falls back to the chain check or to no check fails this.
- T-ADP-028d (anywhere, automated by a unit test in `Management Pack/tests/test_library_collection.py`, to write): with `REQUESTS_CA_BUNDLE` set through `monkeypatch.setenv`, the login, the read and the logout of an instance in Pinned mode and of one in Trust on First Use mode each carry the instance's certificate setting. The test observes each call twice: the server records the `POST` login, the `GET` read and the `DELETE` logout it receives, and a wrapper on the session adapter's `send` records the `verify` value each of the three requests carries. The shared test server `Management Pack/tests/tls_server.py` gains a login answer with a session id, a JSON `GET` answer and a `DELETE` handler, and `test_guest_http.py` still passes with it. The logout's failure is swallowed by `LibraryReader.__exit__`, so the test reads the recorded value and not the outcome of the call. A build whose read or logout drops the setting fails this, tried by removing `verify` from the read alone and from the logout alone, in each mode; a Trust on First Use instance that fails on a self-signed vCenter fails this.
- T-ADP-028c (anywhere, automated by `test_no_hardcoded_tls_bypass_in_the_code` in `Management Pack/tests/test_tls.py`): no code turns certificate checking off outside the chosen modes.

## Resource pool performance

### R-ADP-029 Each resource pool has a Resource Pool Performance, the average of its VMs

Why: Agent E2's Performance Level 1 file says the Resource pool box has a score and names none, and the adapter publishes none. A pool shares out the demand of its VMs and has no contention of its own, so its score is the contention of its VMs, as the Tier score is the average of the Tier's VMs. The VM Performance Score is the input and the VM Guest OS KPI is left out, because a VM without VMware Tools has a VM Performance Score and no Guest OS score, so the pool then still counts it.

Source: DESIGN-2; the author, 2026-12-22, recorded in the workspace's [2026-12-22-resource-pool-performance.md](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/author-input/2026-12-22-resource-pool-performance.md): "No metric yet. We need to build. Use the average performance of VMs. Update PCM Adapter accordingly."; R-E2-064 in agent-e2's [flow-structure.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/requirements/flow-structure.md); R-ADP-018.

Milestone: M8.

- Given a resource pool of a vCenter, with VMs in it and in its child pools
- When a collection cycle runs
- Then the pool carries `vCommunity|Resource Pool|Resource Pool Performance`, a 0 to 100 % metric, equal to the average of the `vCommunity|VM Performance|VM Performance Score` of those VMs, each VM counted once
- And a VM with no current score (powered off, or its score older than two cycles) is left out of the average
- And a pool with no VM that has a score gets no value, and never 0
- And when the VMs of any pool cannot be read, no pool value is published that cycle, so no value is built from part of the pools (R-ADP-018)
- And the value uses the scores of the last cycle, as the Tier score does
- And the definition declares the metric on the Resource Pool object type with the unit percent, and the metric page in the documentation says how it is calculated and where it is limited

Test scenarios:
- T-ADP-029a (anywhere, automated by `Management Pack/tests/test_resource_pool_performance.py` (new)): a pool with two VMs scoring 90 and 70 gets 80; a VM without a score is left out. A build that averages over all VMs of the cluster fails this.
- T-ADP-029b (anywhere, automated by the same file): a pool with a child pool counts the child's VMs, and a VM reachable through two paths is counted once.
- T-ADP-029c (anywhere, automated by the same file): a pool with no scored VM publishes nothing, and a failed relationship read publishes nothing for any pool. A build that publishes 0 fails this.
- T-ADP-029d (anywhere, automated by `Management Pack/tests/test_declared_keys.py`): the declared keys of the Resource Pool object type equal the published keys.
- T-ADP-029e (lab, run by hand in M8's lab session, with the live validation of R-ADP-023): install and validate; for a sampled pool, the published value equals the average of the VM Performance Scores of its VMs, read from VCF Operations.

## Business application performance

### R-ADP-030 A business application scores as its worst Kubernetes namespace or tier

Why: the adapter took the highest value of the namespaces and the worst tier, so a good namespace hid a slow tier. The parts of an application work in sequence, so the slowest part sets the pace ([business-application-kpi.md](https://github.com/e1-rahabok/agent-e2/blob/main/ai-knowledge/sp5-framework/performance/business-application-kpi.md)).

Source: DESIGN-2; the author, 2026-12-23, recorded in the workspace's [2026-12-23-agent-e2-is-the-source-of-truth.md](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/author-input/2026-12-23-agent-e2-is-the-source-of-truth.md): "yes it should be worst (K8 Namespace, VM Tier)".

Milestone: M8.

- Given a Business Application with Kubernetes namespaces, tiers or both
- When a collection cycle runs
- Then `vCommunity|Business Application|Business Application Performance` is the lowest value among the Performance of its namespaces and the Tier Performance of its tiers
- And a namespace or a tier with no value is left out
- And an application with no value in any part publishes nothing, and never 0

Test scenarios:
- T-ADP-030a (anywhere, automated by `Management Pack/tests/test_business_app_performance.py`): a namespace at 90 and a tier at 70 give 70; a namespace at 50 and a tier at 70 give 50. A build that takes the highest value fails this.
- T-ADP-030b (anywhere, automated by the same file): a tier without a value is left out, and an application with no value publishes nothing.
- T-ADP-030c (lab, run by hand in M8's lab session, with the live validation of R-ADP-023): install and validate; for one application with a namespace and a tier, the published value equals the lower of the two values read from VCF Operations.

### R-ADP-031 A host that is not powered on is 0% available

Why: the adapter gave 25 points to each condition on its own, so a powered-off host that still read as connected, not in maintenance and not in quarantine showed 75%. Agent E2 gives a powered-off host 0% ([availability.md](https://github.com/e1-rahabok/agent-e2/blob/main/ai-knowledge/vsphere/object-types/cluster/metrics/availability.md)), because it can run no VM.

Source: DESIGN-2; the author, 2026-12-24, recorded in the workspace's [2026-12-23-agent-e2-is-the-source-of-truth.md](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/author-input/2026-12-23-agent-e2-is-the-source-of-truth.md): "that's a bug. Show me the code".

Milestone: M8.

- Given an ESXi host
- When a collection cycle scores its Operational Availability
- Then a host that is not powered on is 0%, whatever the other three conditions are
- And a host with no power state from the last 10 minutes is 0%
- And a powered-on host is 25%, plus 25% each for connected, not in maintenance and not in quarantine
- And its cluster counts it with that value

Test scenarios:
- T-ADP-031a (anywhere, automated by `Management Pack/tests/test_operational_availability.py`): a powered-off host with the other three conditions met is 0; a build that adds the conditions on their own gives 75 and fails.
- T-ADP-031b (anywhere, automated by the same file): a cluster of two hosts without a spare host, one powered off, is 50.
- T-ADP-031c (lab, run by hand in M8's lab session, with the live validation of R-ADP-023): run only if a host in the lab is already powered off, and never power one off for it. Install and validate; the cluster value counts that host as 0%. With no powered-off host, report the test as not run.
