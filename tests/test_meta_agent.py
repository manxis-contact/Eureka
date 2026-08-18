from eureka.meta_agent.runtime.event_coalescer import coalesce
from eureka.meta_agent.runtime.evolution_controller import admit_evolution, lowest_sufficient_layer, mutation_is_constitutional
from eureka.meta_agent.runtime.hotspot import HotspotFeatures, should_promote


def test_event_coalescing():
    events = [
        {"subtree_id": "s1", "type": "WORKER_DONE", "value": 1},
        {"subtree_id": "s1", "type": "WORKER_DONE", "value": 2},
        {"subtree_id": "s1", "type": "CONTRADICTION", "value": 3},
    ]
    out = coalesce(events)
    assert out[0]["type"] == "CONTRADICTION"
    grouped = [x for x in out if x.get("type") == "WORKER_DONE"]
    assert grouped[0]["count"] == 2


def test_promotion_and_evolution():
    f = HotspotFeatures(
        nodes=10, state_sharing=.8, dependency_density=.7, operator_recurrence=.7,
        verifier_recurrence=.7, continuity_need=.8, horizon=.9,
        repeated_plan_cost=30, repeated_context_cost=25, coordination_cost=20,
        expected_rebase_cost=10, lazy_compile_cost=30, local_runtime_cost=20,
    )
    assert should_promote(f)
    telemetry = {"remaining_horizon": 20, "avoidable_cost_per_step": 3.0, "stable_failure_windows": 2, "success_metric": "verified_cost"}
    assert admit_evolution(telemetry, expected_compile_cost=20)
    assert lowest_sufficient_layer("MEMORY_SKILL") == "E2_MEMORY_SKILL"
    assert mutation_is_constitutional({"touches": ["task_contract"]})
    assert not mutation_is_constitutional({"touches": ["memory_policy"]})
