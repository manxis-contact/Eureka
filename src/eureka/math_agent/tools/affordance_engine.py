from __future__ import annotations
from collections import defaultdict
from .generic_primitives import project_series,size_increment,index_increment,action_orbits,interval_relation_extent,invert_map,polynomial_degree,exact_matrix_rank,bound_width

GENERIC_TYPES={'object','action','expansion','family','representation','relation','map','bound','equivalence','counterexample','polynomial','matrix','decomposition','recurrence','operator','spectrum','inequality'}
RULE_META={
 'projection':({'action','expansion'},set()),
 'axes':({'family'},set()),
 'representation':({'representation'},set()),
 'relation_extent':({'relation','family'},set()),
 'inverse_map':({'map'},{'relation_extent'}),
 'polynomial':({'polynomial'},set()),
 'matrix':({'matrix'},set()),
 'bound':({'bound'},set()),
}

def _by_type(facts):
    d=defaultdict(list)
    for f in facts:
        if f.get('type') in GENERIC_TYPES:d[f.get('type')].append(f)
    return d

def _scope(f):
    p=f.get('payload',{});return p.get('scope') or f.get('domain') or '*'
def _shared(a,b):
    sa,sb=_scope(a),_scope(b);return sa=='*' or sb=='*' or sa==sb

def mine_rules(facts:list[dict],prior_claims:list[dict]|None=None,active_rules:set[str]|None=None)->dict[str,list[dict]]:
    """Evaluate only requested textbook-scale rules. Rule choice is by changed input type, never target score."""
    by=_by_type(facts);prior_claims=prior_claims or [];active=set(RULE_META) if active_rules is None else set(active_rules);res={k:[] for k in active}
    def emit(rule,c):res.setdefault(rule,[]).append(c)

    if 'projection' in active:
        for act in by['action']:
            ap=act.get('payload',{});param=ap.get('parameter');op=ap.get('op')
            if op not in {'negation','identity'}:continue
            for ex in by['expansion']:
                ep=ex.get('payload',{})
                if not _shared(act,ex) or not param or ep.get('parameter')!=param:continue
                branches=ep.get('branches')
                if not isinstance(branches,list) or len(branches)<2 or not all(isinstance(x,list) for x in branches):continue
                for mode in ('sum','difference') if len(branches)==2 else ('sum',):
                    pr=project_series(branches,mode)
                    emit('projection',{'kind':'projection_order','projection':mode,'parameter':param,'order':pr['order'],'branch_labels':ep.get('branch_labels',[]),'dependencies':[act['id'],ex['id']],'derivation_mode':'PROGRAMMATIC_EXACT','scope':_scope(ex)})

    if 'axes' in active:
        groups=defaultdict(lambda:{'axes':[],'deps':[]})
        for fam in by['family']:
            p=fam.get('payload',{})
            if p.get('parameter') and any(bool(p.get(k)) for k in ('unbounded','dense','exhaustive','nested')):
                g=groups[_scope(fam)];g['axes'].append(p['parameter']);g['deps'].append(fam['id'])
        for scope,g in sorted(groups.items()):emit('axes',{'kind':'axis_inventory','axes':sorted(set(g['axes'])),'dependencies':sorted(g['deps']),'derivation_mode':'PROGRAMMATIC_EXACT','scope':scope})

    if 'representation' in active:
        for rep in by['representation']:
            p=rep.get('payload',{});dep=[rep['id']]
            if p.get('size_formula'):
                try:emit('representation',{'kind':'size_increment','parameter':p.get('parameter'),'increment':size_increment(p['size_formula']),'dependencies':dep,'derivation_mode':'PROGRAMMATIC_EXACT','scope':_scope(rep)})
                except ValueError:pass
            if p.get('index_rule'):
                try:
                    new=sorted(index_increment(p['index_rule']))
                    emit('representation',{'kind':'index_increment','parameter':p.get('parameter'),'new_indices':new,'dependencies':dep,'derivation_mode':'PROGRAMMATIC_EXACT','scope':_scope(rep)})
                    if p.get('index_action'):
                        orbs=[sorted(o) for o in action_orbits(set(new),p['index_action'])]
                        emit('representation',{'kind':'orbit_profile','parameter':p.get('parameter'),'orbit_sizes':[len(o) for o in orbs],'orbits':orbs,'dependencies':dep,'derivation_mode':'PROGRAMMATIC_EXACT','scope':_scope(rep)})
                except ValueError:pass

    if 'relation_extent' in active:
        for rel in by['relation']:
            rp=rel.get('payload',{});rop=rp.get('op')
            if rop not in {'difference','sum'}:continue
            for fam in by['family']:
                fp=fam.get('payload',{});region=fp.get('region',{})
                if not _shared(rel,fam) or region.get('kind')!='symmetric_interval':continue
                if not isinstance(region.get('base_radius'),(int,float)) or not isinstance(region.get('new_radius'),(int,float)):continue
                try:ext=interval_relation_extent(float(region['base_radius']),float(region['new_radius']),rop)
                except ValueError:continue
                emit('relation_extent',{'kind':'relation_extent','relation':rop,'extents':ext,'dependencies':[rel['id'],fam['id']],'derivation_mode':'PROGRAMMATIC_EXACT','scope':_scope(fam)})

    if 'inverse_map' in active:
        ext=[c for c in prior_claims if c.get('kind')=='relation_extent']
        for mp in by['map']:
            p=mp.get('payload',{});kind=p.get('op')
            if not kind:continue
            for c in ext:
                if not (_scope(mp)=='*' or c.get('scope')=='*' or _scope(mp)==c.get('scope')):continue
                try:vals={name:invert_map(kind,float(v)) for name,v in c['extents'].items()}
                except ValueError:continue
                emit('inverse_map',{'kind':'inverse_map_values','map':kind,'values':vals,'dependencies':c['dependencies']+[mp['id']],'derivation_mode':'PROGRAMMATIC_EXACT','scope':c.get('scope','*')})

    if 'polynomial' in active:
        for f in by['polynomial']:
            coeff=f.get('payload',{}).get('coefficients')
            if isinstance(coeff,list):emit('polynomial',{'kind':'polynomial_degree','degree':polynomial_degree(coeff),'dependencies':[f['id']],'derivation_mode':'PROGRAMMATIC_EXACT','scope':_scope(f)})
    if 'matrix' in active:
        for f in by['matrix']:
            rows=f.get('payload',{}).get('rows')
            if isinstance(rows,list):
                try:r=exact_matrix_rank(rows)
                except (ValueError,ZeroDivisionError):continue
                emit('matrix',{'kind':'matrix_rank','rank':r,'dependencies':[f['id']],'derivation_mode':'PROGRAMMATIC_EXACT','scope':_scope(f)})
    if 'bound' in active:
        for f in by['bound']:
            p=f.get('payload',{});lo,hi=p.get('lower'),p.get('upper')
            if isinstance(lo,(int,float)) and isinstance(hi,(int,float)):
                try:w=bound_width(lo,hi)
                except ValueError:continue
                emit('bound',{'kind':'bound_width','quantity':p.get('quantity'),'width':w,'dependencies':[f['id']],'derivation_mode':'PROGRAMMATIC_EXACT','scope':_scope(f)})
    return res

def mine_once(facts:list[dict],prior_claims:list[dict]|None=None)->list[dict]:
    z=mine_rules(facts,prior_claims,None);return [c for rows in z.values() for c in rows]
