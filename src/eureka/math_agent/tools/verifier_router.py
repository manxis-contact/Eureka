from __future__ import annotations
def route(claim,verified_dependency_ids:set[str],scheduler_impact=True):
    deps=set(claim.get('dependencies',[]));level=claim.get('claim_level','STRUCTURE')
    if not deps<=verified_dependency_ids:return {'pass':False,'action':'BLOCK_UNVERIFIED_DEPENDENCY','model_call':False}
    if not scheduler_impact:return {'pass':True,'action':'DEFER_NO_DECISION_IMPACT','model_call':False}
    if level=='STRUCTURE' and claim.get('derivation_mode')=='PROGRAMMATIC_EXACT':return {'pass':True,'action':'PROGRAMMATIC_PROVENANCE_AUDIT','model_call':False}
    if level=='STRUCTURE':return {'pass':False,'action':'HOSTILE_REPLAY','model_call':True}
    if level=='THEOREM':return {'pass':False,'action':'INDEPENDENT_REPLAY','model_call':True}
    if level in {'RECORD','CONJECTURE_RESOLUTION'}:return {'pass':False,'action':'INDEPENDENT_PLUS_FORMAL_EXACT','model_call':True}
    return {'pass':False,'action':'UNKNOWN_LEVEL','model_call':True}
