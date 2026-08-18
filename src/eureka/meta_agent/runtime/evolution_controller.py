LAYERS=["E0_RUNTIME","E1_PROMPT_OPERATOR","E2_MEMORY_SKILL","E3_TOOL_INTERFACE","E4_STATE_VERIFIER","E5_TOPOLOGY","E6_MODEL_TRAINING"]
IMMUTABLE={"task_contract","root_acceptance","source_policy","evaluation_contract","provenance_policy"}

def admit_evolution(telemetry, expected_compile_cost, margin=1.20):
    horizon=max(0,telemetry.get("remaining_horizon",0))
    per_step=max(0.0,telemetry.get("avoidable_cost_per_step",0.0))
    stable=telemetry.get("stable_failure_windows",0)>=2 or telemetry.get("hard_incompatibility",False)
    verifiable=bool(telemetry.get("success_metric"))
    return stable and verifiable and horizon*per_step > margin*expected_compile_cost

def lowest_sufficient_layer(diagnosis, allowed=None):
    allowed=set(allowed or LAYERS)
    mapping={
      "RUNTIME":"E0_RUNTIME","PROMPT_OPERATOR":"E1_PROMPT_OPERATOR","MEMORY_SKILL":"E2_MEMORY_SKILL",
      "TOOL_INTERFACE":"E3_TOOL_INTERFACE","STATE_REPRESENTATION":"E4_STATE_VERIFIER","VERIFIER":"E4_STATE_VERIFIER",
      "TOPOLOGY":"E5_TOPOLOGY","MODEL_CAPABILITY":"E6_MODEL_TRAINING"
    }
    start=mapping.get(diagnosis,"E1_PROMPT_OPERATOR")
    i=LAYERS.index(start)
    for layer in LAYERS[i:]:
        if layer in allowed: return layer
    return None

def mutation_is_constitutional(delta):
    touched=set(delta.get("touches",[]))
    return not touched.isdisjoint(IMMUTABLE)
