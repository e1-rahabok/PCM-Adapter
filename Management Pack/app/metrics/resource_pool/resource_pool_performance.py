#  Copyright 2026 VCF Operations vCommunity Management Pack
"""Resource Pool Performance, on the ResourcePool objects of the vCenter: R-ADP-029 in spec/requirements/adapter.md.

One 0-100 % metric per resource pool:

    Resource Pool Performance   average of the VM Performance Score of the VMs in the pool and in its child pools

A pool has no contention of its own: it shares out the demand of its VMs, so its performance is theirs. The VM
Performance Score is used, not the VM Guest OS KPI, because a VM without VMware Tools has a VM Performance Score and no
Guest OS score, and the pool still counts that VM. Each VM counts once, however many paths lead to it.

A value is published only when it has data. A VM with no current score (powered off, or its score older than two
collection cycles) is left out. A pool with no VM that has a score publishes nothing, not 0. When the VMs of the pools
cannot be read, no pool value is published, so no value is built from part of the pools (R-ADP-018). The values use
the VM scores of the last cycle, as the other metrics read from VCF Operations do, because the VM scores of this cycle
are stored only at the end of it.

The pools and their children are read from VCF Operations, not from vCenter.
"""
import logging
from typing import Dict, Iterable, List, Optional, Set
from aria.ops.object import Object
from aria.ops.result import CollectResult
from aria.ops.suite_api_client import SuiteApiClient, key_to_object
from constants.main import VCENTER_ADAPTER_KIND
from utils.ops_stats import RESOURCES_QUERY_PATH, Related, read_latest_stats, read_related

logger = logging.getLogger(__name__)

GROUP = "Resource Pool"
METRIC = "Resource Pool Performance"

POOL_KIND = "ResourcePool"
VM_KIND = "VirtualMachine"

# The VM Performance Score, published by metrics/vm/vm_performance_metrics.py.
VM_SCORE_STAT = "vCommunity|VM Performance|VM Performance Score"


def pool_performance(vm_scores: List[float]) -> Optional[float]:
    """The average of the VM scores of a pool. None when no VM has a score."""
    if not vm_scores:
        return None
    return round(sum(vm_scores) / len(vm_scores), 2)


def vms_of_pools(children_by_pool: Dict[str, List[Related]]) -> Dict[str, Set[str]]:
    """{pool id: ids of the VMs in the pool and in all its child pools}, from each pool's children.

    A VM counts once. A child pool that is not in children_by_pool has no known VMs and adds none. A cycle in the data
    is followed once, not for ever.
    """
    result: Dict[str, Set[str]] = {}

    def resolve(pool: str, seen: frozenset) -> Set[str]:
        if pool in result:
            return result[pool]
        vms: Set[str] = set()
        for child in children_by_pool.get(pool, []):
            if child.kind == VM_KIND:
                vms.add(child.id)
            elif child.kind == POOL_KIND and child.id not in seen and child.id != pool:
                vms |= resolve(child.id, seen | {pool})
        # A pool resolved inside a cycle is incomplete, so only a pool resolved from the top is kept.
        if not seen:
            result[pool] = vms
        return vms

    for pool in children_by_pool:
        resolve(pool, frozenset())
    return result


def _pool_objects(suite_api_client: SuiteApiClient) -> Dict[str, Object]:
    """{VCF Operations id: SDK object} of every resource pool, under every vCenter adapter instance.

    The SDK's query_for_resources() drops the ids, which the relationship reads need, so the query is made here.
    """
    query = {"adapterKind": [VCENTER_ADAPTER_KIND], "resourceKind": [POOL_KIND]}
    response = suite_api_client.paged_post(RESOURCES_QUERY_PATH, "resourceList", json=query)
    return {item["identifier"]: key_to_object(item["resourceKey"]) for item in response.get("resourceList", [])}


def read_children(suite_api_client: SuiteApiClient, pool_ids: Iterable[str]) -> Dict[str, List[Related]]:
    """{pool id: its VM and pool children}, one CHILD relationship request per pool. Raises if any request fails."""
    return {
        pool_id: [item for item in read_related(suite_api_client, pool_id, "CHILD") if item.kind in (VM_KIND, POOL_KIND)]
        for pool_id in pool_ids
    }


def collect_resource_pool_performance(suite_api_client: SuiteApiClient, result: CollectResult) -> None:
    """Publishes the Resource Pool Performance of every pool that has a value. A failure is logged and publishes
    nothing for any pool: the other collections go on."""
    try:
        pools = _pool_objects(suite_api_client)
        if not pools:
            return
        vms_by_pool = vms_of_pools(read_children(suite_api_client, pools))
        vm_ids = sorted({vm for vms in vms_by_pool.values() for vm in vms})
        scores = read_latest_stats(suite_api_client, vm_ids, [VM_SCORE_STAT]) if vm_ids else {}
        values = {}
        for pool_id, vms in vms_by_pool.items():
            value = pool_performance([scores[vm][VM_SCORE_STAT] for vm in vms if VM_SCORE_STAT in scores.get(vm, {})])
            if value is not None:
                values[pool_id] = value
        # Published only after every read has worked, so a failure above leaves no pool with a partial value.
        for pool_id, value in values.items():
            pools[pool_id].with_metric(f"vCommunity|{GROUP}|{METRIC}", value)
            result.add_object(pools[pool_id])
    except Exception as e:
        logger.warning(f"Resource Pool Performance failed, so no pool value this cycle - {repr(e)}")
