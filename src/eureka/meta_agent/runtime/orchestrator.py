from dataclasses import dataclass, field
from typing import List
from .evolution_controller import admit_evolution

@dataclass
class ControlCapsule:
    task_contract_hash: str
    ready: List[str]=field(default_factory=list)
    unresolved_cut: List[str]=field(default_factory=list)
    blocking_cut: List[str]=field(default_factory=list)
    promotion_candidates: List[str]=field(default_factory=list)
    evolution_candidates: List[str]=field(default_factory=list)
    semantic_interrupts: List[str]=field(default_factory=list)
    budget: float=0.0

def planner_awake(q,w,interrupts=False):
    if interrupts: return True
    return q < 1.5*max(1,w)

def should_promote(features, c_generic, c_macro, stable=True):
    structural=(features.get("shared_state",0)+features.get("dependency_density",0)+features.get("continuity",0))>=1.5
    return stable and structural and c_generic>c_macro

def should_evolve(telemetry, compile_cost):
    return admit_evolution(telemetry, compile_cost)
