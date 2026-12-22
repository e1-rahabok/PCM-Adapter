# Resource Pool Performance

**Resource Pool Performance** scores a resource pool from its VMs. It is a 0 to 100 % value, published only when it has data. What it means: Agent E2's [Performance object relationships](https://github.com/e1-rahabok/agent-e2/blob/main/ai-knowledge/sp5-framework/performance/performance-level-1.md), where the Resource pool box names this score.

A resource pool has no contention of its own. It shares out the CPU and memory demand of its VMs, so its performance is the performance of those VMs.

Code: [`Management Pack/app/metrics/resource_pool/resource_pool_performance.py`](../../../Management%20Pack/app/metrics/resource_pool/resource_pool_performance.py)

## The value

Published as a metric on each resource pool of the vCenter.

| Metric | On object | Calculation |
| :--- | :--- | :--- |
| `vCommunity\|Resource Pool\|Resource Pool Performance` | Resource pool | The average [VM Performance Score](vm-performance.md) of the VMs in the pool and in its child pools. |

- **Which VMs.** The VMs directly in the pool and the VMs of every pool below it, each counted once. The structure is read from VCF Operations: a pool is the parent of its VMs and of its child pools.
- **Which score.** The VM Performance Score, not the [VM Guest OS KPI](vm-performance.md#vm-guest-os-kpi). A VM without VMware Tools has a VM Performance Score and no Guest OS score, and the pool still counts it.
- **Why an average.** The pool has no contention of its own, so the average of its VMs is its performance.

The VCF vCommunity Adapter reads the resource pools of every vCenter adapter instance.

## When there is no value

The adapter never publishes 0 to mean "no data".

- A VM with no current score is left out of the average. A powered-off VM, or a VM whose score is older than 10 minutes, has none.
- A pool with no VM that has a score publishes nothing.
- When the children of any pool cannot be read, no pool gets a value that cycle. The adapter log has `Resource Pool Performance failed`, and the next cycle tries again.

## Known limitations

- **One cycle behind.** The VM scores of the current cycle are stored at the end of it, so this value uses the scores of the previous cycle, as the Tier values do.
- **A value that stops being published is not cleared.** VCF Operations keeps the last value of a metric the adapter no longer publishes. A pool whose VMs are all powered off keeps its last value instead of going blank.
- **An average hides one bad VM.** A pool of nine good VMs and one starved VM scores high. When a pool scores low, read its VMs one by one to find the villain.
- **Live check.** The live validation has not run for this metric yet. It is listed for the lab session of the PCM live demo. Compare a few values with the VM Performance Scores of their VMs before relying on them.
- **Unit.** Percent, declared in the adapter definition on the Resource Pool object type.
