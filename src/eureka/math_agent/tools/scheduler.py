from __future__ import annotations

def route_state(delta_count:int,unresolved_burden:float,retrieval_available:bool=True,failure_streak:int=0,verification_ready:bool=False):
    """Structure-based cost router: use progress/cost signals, not theorem identity or evaluator score."""
    burden=max(0.0,float(unresolved_burden));stale=max(0,int(failure_streak))
    if verification_ready:return {'action':'promote_claim','score':2.0/(1.0+0.25*stale),'reason':'credit_can_change'}
    if delta_count>0:return {'action':'fetch_dependencies','score':(1.0+min(delta_count,8)/8)/(1.0+0.2*stale),'reason':'new_connected_state'}
    if retrieval_available and stale<2:return {'action':'research_batch','score':(0.5+burden)/(1.0+0.5*stale),'reason':'unresolved_facets'}
    return {'action':'restart_or_escape','score':burden/(1.0+stale),'reason':'stale_branch'}
