from __future__ import annotations
from .retrieval_policy import initial_plan,followup_gaps
from .problem_key import search_subject
class RetrievalTransducer:
    def __init__(self,problem):self.problem=problem;self.internal_queries=0;self.stages=0
    def bootstrap(self):
        q=initial_plan(self.problem);self.internal_queries+=len(q);self.stages+=1;return q
    def advance(self,facts):
        q=followup_gaps(facts,search_subject(self.problem));self.internal_queries+=len(q);self.stages+=bool(q);return q
    def receipt(self):return {'outer_model_roundtrips_target':1,'internal_search_stages':self.stages,'internal_query_count':self.internal_queries,
                               'rule':'follow-up vocabulary may use only verified names exposed by prior retrieval'}
