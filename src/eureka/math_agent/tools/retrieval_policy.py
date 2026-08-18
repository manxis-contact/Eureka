from __future__ import annotations
from .problem_key import search_subject

BASE_INTENTS=(
 ('frontier','strongest unconditional theorem assumptions method sharpness'),
 ('structure','equivalent forms symmetry finite/limit explicit structure bounds counterexamples'),
)
# Broad, task-general information facets. Types may satisfy more than one facet.
FACETS={
 'formulation':{'equivalence'},
 'structure':{'object','operator','spectrum','decomposition'},
 'transform':{'action','map'},
 'scale':{'expansion','family','recurrence'},
 'explicit':{'representation','matrix','polynomial'},
 'constraint':{'relation','bound','inequality','counterexample'},
}
FACET_LABEL={
 'formulation':'equivalence', 'structure':'objects/operators', 'transform':'symmetry/maps',
 'scale':'local/limit families', 'explicit':'finite/explicit forms', 'constraint':'bounds/falsifiers',
}
SATURATION_FACETS=4

def initial_plan(problem):
    s=search_subject(problem)
    return [{'intent':i,'query':f'{s} :: {q}','primary_only':True} for i,q in BASE_INTENTS]

def _objects(facts):
    out=[]
    for f in facts:
        if f.get('type')=='object' and f.get('payload',{}).get('name'):out.append(f['payload']['name'])
    return list(dict.fromkeys(out))[:2]

def facet_coverage(facts):
    types={f.get('type') for f in facts}
    return {name for name,members in FACETS.items() if types & members}

def followup_gaps(facts,fallback_subject=None):
    names=_objects(facts)
    anchors=names or ([fallback_subject] if fallback_subject else [])
    if not anchors:return []
    covered=facet_coverage(facts)
    # Stop is count-based, not a benchmark-shaped conjunction of required types.
    if len(covered)>=SATURATION_FACETS:return []
    missing=[FACET_LABEL[k] for k in FACETS if k not in covered]
    q=f"{'; '.join(anchors)} :: primary theorem/definitions; missing "+', '.join(missing[:4])
    return [{'intent':'object_facets','query':q,'primary_only':True}]
