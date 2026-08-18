from collections import defaultdict

BYPASS={"CONTRADICTION","VERIFIER_MISMATCH","MERGE_CONFLICT","FINAL_ACCEPTANCE"}

def coalesce(events):
    immediate=[e for e in events if e.get("type") in BYPASS]
    grouped=defaultdict(list)
    for e in events:
        if e.get("type") in BYPASS: continue
        grouped[(e.get("subtree_id"),e.get("type"))].append(e)
    compact=[]
    for (subtree,typ),xs in grouped.items():
        compact.append({"subtree_id":subtree,"type":typ,"count":len(xs),"latest":xs[-1]})
    return immediate+compact
