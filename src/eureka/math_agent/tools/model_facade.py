from __future__ import annotations
MODEL_ACTIONS={
 'research_batch':{'args':['research_session_id'],'returns':'compact frontier delta + unresolved gaps + retrieval receipt'},
 'fetch_dependencies':{'args':['fact_or_claim_ids'],'returns':'minimal verified dependency details + provenance handles'},
 'promote_claim':{'args':['claim_id','claim_level'],'returns':'verification receipt; formal/exact tools only when decision-relevant'},
}
def catalog():return MODEL_ACTIONS
