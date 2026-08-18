from __future__ import annotations
from .capsule_guard import audit_all
from .fact_graph import FactGraph
from .incremental_engine import IncrementalMiner
from .claim_ir import claim_key,token_estimate,bundle_summaries,decision_summary
from .retrieval_policy import initial_plan,followup_gaps,facet_coverage,FACETS
from .problem_key import search_subject
from .source_intake import extraction_contract
from .budget import policy
from .scheduler import route_state

def _scope(c):return c.get('scope','*')
def _rank(c):return (-len(c.get('dependencies',[])),token_estimate(decision_summary(c)),c.get('kind',''),str(sorted(c.get('dependencies',[]))))
def _select_diverse(claims,cap):
    """Structure-based fair queue: cover scopes first, then kinds, then cheapest rows."""
    rows=sorted(claims,key=lambda c:(_scope(c),)+_rank(c));picked=[];used=set();seen_scope=set();seen_kind=set()
    for i,c in enumerate(rows):
        if _scope(c) not in seen_scope and len(picked)<cap:picked.append(c);used.add(i);seen_scope.add(_scope(c));seen_kind.add(c.get('kind'))
    for i,c in enumerate(rows):
        if i in used:continue
        if c.get('kind') not in seen_kind and len(picked)<cap:picked.append(c);used.add(i);seen_kind.add(c.get('kind'))
    for i,c in enumerate(rows):
        if i not in used and len(picked)<cap:picked.append(c);used.add(i)
    return picked

class DiscoverySession:
    def __init__(self,problem):
        self.problem=problem;self.fg=FactGraph();self.miner=IncrementalMiner();self.pending={};self.flushes=0;self.capsule_ids=set();self.last_rows={};self.failure_streak=0
    def add_capsules(self,capsules,defer_model=True):
        audit=audit_all(capsules) if capsules else {'pass':True,'items':[]}
        if not audit['pass']:return {'pass':False,'audit':audit,'added':0,'delta':[]}
        added=0
        for c in capsules:
            if c['id'] in self.capsule_ids:continue
            self.fg.add_capsule(c);self.capsule_ids.add(c['id']);added+=1
        upd=self.miner.update(list(self.fg.facts.values()))
        for item in upd['delta']:self.pending[item['key']]=item
        return {'pass':True,'audit':audit,'added':added,'pending_delta_count':len(self.pending),'deferred':defer_model,'recompute_count':upd['recompute_count'],'rule_evaluations':upd['rule_evaluations']}
    def record_failure(self,kind='model_attempt'):
        self.failure_streak+=1;self.fg.failures[len(self.fg.failures)]={'kind':kind}
    def flush_model_delta(self):
        self.flushes+=1;items=list(self.pending.values());claims=[x['claim'] for x in items];cap=policy()['max_model_visible_claims_per_flush'];selected=_select_diverse(claims,cap)
        selected_keys={claim_key(c) for c in selected}
        for k in list(self.pending):
            if k in selected_keys:self.pending.pop(k,None)
        self.last_rows={f'{self.flushes}:{i}':c for i,c in enumerate(selected)};vis=bundle_summaries(selected) if selected else []
        facts=list(self.fg.facts.values());burden=max(0,len(FACETS)-len(facet_coverage(facts)));control=route_state(len(selected),burden,bool(followup_gaps(facts,search_subject(self.problem))),self.failure_streak,False)
        return {'frontier_delta_ir':vis,'frontier_delta_estimated_tokens':token_estimate(vis),'delta_count':len(selected),'remaining_delta_count':len(self.pending),'visible_count':len(selected),'flush_index':self.flushes,'should_infer':bool(selected),'next_packet_available':bool(self.pending),'unresolved_facet_burden':burden,'control':control,'row_handle_rule':'<flush>:<row>; exact claim/dependencies external'}
    def resolve_rows(self,handles):return [self.last_rows[h] for h in handles if h in self.last_rows]
    def snapshot(self):
        facts=list(self.fg.facts.values());return {'facts':facts,'results':self.miner.full_results(),'retrieval_plan':initial_plan(self.problem) if not facts else followup_gaps(facts,search_subject(self.problem)),'source_intake':extraction_contract(facts),'facet_coverage':sorted(facet_coverage(facts))}
