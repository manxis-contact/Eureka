from dataclasses import dataclass

@dataclass(frozen=True)
class HotspotFeatures:
    nodes: int
    state_sharing: float
    dependency_density: float
    operator_recurrence: float
    verifier_recurrence: float
    continuity_need: float
    horizon: float
    repeated_plan_cost: float
    repeated_context_cost: float
    coordination_cost: float
    expected_rebase_cost: float
    lazy_compile_cost: float
    local_runtime_cost: float


def should_promote(f: HotspotFeatures, margin: float = 0.0) -> bool:
    """Uses orchestration costs only; no semantic/task-name features."""
    if f.nodes < 6:
        return False
    generic = (f.repeated_plan_cost + f.repeated_context_cost +
               f.coordination_cost + f.expected_rebase_cost)
    macro = f.lazy_compile_cost + f.local_runtime_cost
    structural_support = (
        f.state_sharing + f.dependency_density + f.operator_recurrence +
        f.verifier_recurrence + f.continuity_need + f.horizon
    ) / 6.0
    return structural_support >= 0.40 and generic > macro * (1.0 + margin)
