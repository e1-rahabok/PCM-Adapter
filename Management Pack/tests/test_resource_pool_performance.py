#  Copyright 2026 VCF Operations vCommunity Management Pack
"""Resource Pool Performance: the average of the VM Performance Score of the VMs in a pool and its child pools.
T-ADP-029a to T-ADP-029c, of R-ADP-029 in spec/requirements/adapter.md.

Run from the "Management Pack" folder:  python -m pytest tests
"""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "app"))

from aria.ops.result import CollectResult
from metrics.resource_pool import resource_pool_performance as rpp
from utils.ops_stats import Related

KEY = "vCommunity|Resource Pool|Resource Pool Performance"
SCORE = rpp.VM_SCORE_STAT


class FakeResponse:
    def __init__(self, body, status_code=200):
        self.body = body
        self.status_code = status_code

    def json(self):
        return self.body


class FakeSuiteApi:
    """Resource pools, their children, and the VM Performance Score of the VMs.

    pools:     [(id, name)]
    children:  {id: [(kind, child id)]}, for the CHILD relationship. Missing ids have no children.
    stats:     {id: {stat key: value}}, read as the latest value.
    stale:     ids whose stats are an hour old.
    failing:   ids whose relationship request fails with HTTP 500.
    """

    def __init__(self, pools=None, children=None, stats=None, stale=(), failing=()):
        self.pools = pools or []
        self.children = children or {}
        self.stats = stats or {}
        self.stale = set(stale)
        self.failing = set(failing)

    def paged_post(self, path, key, json):
        assert json["adapterKind"] == ["VMWARE"] and json["resourceKind"] == ["ResourcePool"]
        return {key: [
            {"identifier": pool_id, "resourceKey": {
                "adapterKindKey": "VMWARE", "resourceKindKey": "ResourcePool", "name": name, "resourceIdentifiers": []}}
            for pool_id, name in self.pools
        ]}

    def get(self, url):
        resource_id = url.split("/")[2]
        if resource_id in self.failing:
            return FakeResponse({}, 500)
        return FakeResponse({"resourceList": [
            {"resourceKey": {"resourceKindKey": kind},
             "links": [{"rel": "SELF", "href": f"/suite-api/api/resources/{child}"}]}
            for kind, child in self.children.get(resource_id, [])
        ]})

    def post(self, path, json):
        now_ms = time.time() * 1000
        values = []
        for resource_id in json["resourceId"]:
            age_ms = 3600 * 1000 if resource_id in self.stale else 0
            stats = [
                {"statKey": {"key": key}, "data": [value], "timestamps": [now_ms - age_ms]}
                for key, value in self.stats.get(resource_id, {}).items() if key in json["statKey"]
            ]
            values.append({"resourceId": resource_id, "stat-list": {"stat": stats}})
        return FakeResponse({"values": values})


def value_of(result, name):
    for obj in result.objects.values():
        if obj.get_key().name == name:
            values = obj.get_metric_values(KEY)
            return values[-1] if values else None
    return None


def published_names(result):
    return [obj.get_key().name for obj in result.objects.values()]


# ---------------------------------------------------------------------------
# The formulas.
# ---------------------------------------------------------------------------

def test_pool_is_the_average_of_its_vm_scores():
    assert rpp.pool_performance([90.0, 70.0]) == 80.0


def test_pool_with_no_vm_score_has_no_value():
    assert rpp.pool_performance([]) is None


def test_vms_of_a_pool_include_the_vms_of_its_child_pools():
    children = {
        "root": [Related("VirtualMachine", "vm1"), Related("ResourcePool", "child")],
        "child": [Related("VirtualMachine", "vm2"), Related("ResourcePool", "grandchild")],
        "grandchild": [Related("VirtualMachine", "vm3")],
    }
    vms = rpp.vms_of_pools(children)
    assert vms["root"] == {"vm1", "vm2", "vm3"}
    assert vms["child"] == {"vm2", "vm3"}
    assert vms["grandchild"] == {"vm3"}


def test_a_cycle_in_the_data_ends():
    children = {"a": [Related("ResourcePool", "b"), Related("VirtualMachine", "vm1")],
                "b": [Related("ResourcePool", "a"), Related("VirtualMachine", "vm2")]}
    vms = rpp.vms_of_pools(children)
    assert {"vm1"} <= vms["a"] and {"vm2"} <= vms["b"]


# ---------------------------------------------------------------------------
# The collector, over a fake VCF Operations.
# ---------------------------------------------------------------------------

def lab():
    """Production holds vm1 (90) and vm2 (70), and its child pool Web holds vm3 (50) and vm4 (no score).
    Empty has no VM. Gone holds only a VM whose score is an hour old.

    Web: 50. Production: (90 + 70 + 50) / 3 = 70. Empty and Gone: no value.
    """
    return FakeSuiteApi(
        pools=[("rp-prod", "Production"), ("rp-web", "Web"), ("rp-empty", "Empty"), ("rp-gone", "Gone")],
        children={
            "rp-prod": [("VirtualMachine", "vm1"), ("VirtualMachine", "vm2"), ("ResourcePool", "rp-web")],
            "rp-web": [("VirtualMachine", "vm3"), ("VirtualMachine", "vm4"), ("VirtualMachine", "vm1")],
            "rp-gone": [("VirtualMachine", "vm5")],
        },
        stats={
            "vm1": {SCORE: 90.0}, "vm2": {SCORE: 70.0}, "vm3": {SCORE: 50.0}, "vm4": {}, "vm5": {SCORE: 10.0},
        },
        stale=["vm5"],
    )


def test_a_pool_publishes_the_average_of_its_vm_scores():
    result = CollectResult()
    rpp.collect_resource_pool_performance(lab(), result)
    # Web holds vm3 (50) and vm1 (90): vm4 has no score.
    assert value_of(result, "Web") == 70.0


def test_a_pool_counts_the_vms_of_its_child_pools_and_each_vm_once():
    result = CollectResult()
    rpp.collect_resource_pool_performance(lab(), result)
    # vm1 is in Production and, through the odd data, in Web too: it counts once. (90 + 70 + 50) / 3.
    assert value_of(result, "Production") == 70.0


def test_a_vm_without_a_current_score_is_left_out():
    fake = FakeSuiteApi(
        pools=[("rp", "Pool")], children={"rp": [("VirtualMachine", "a"), ("VirtualMachine", "b")]},
        stats={"a": {SCORE: 80.0}, "b": {SCORE: 0.0}}, stale=["b"])
    result = CollectResult()
    rpp.collect_resource_pool_performance(fake, result)
    assert value_of(result, "Pool") == 80.0


def test_a_pool_with_no_scored_vm_publishes_nothing_and_never_zero():
    result = CollectResult()
    rpp.collect_resource_pool_performance(lab(), result)
    assert "Empty" not in published_names(result)
    assert "Gone" not in published_names(result)


def test_a_failed_relationship_read_publishes_no_pool_value():
    fake = lab()
    fake.failing = {"rp-web"}
    result = CollectResult()
    rpp.collect_resource_pool_performance(fake, result)
    assert len(result.objects) == 0


def test_no_pool_publishes_nothing():
    result = CollectResult()
    rpp.collect_resource_pool_performance(FakeSuiteApi(), result)
    assert len(result.objects) == 0
