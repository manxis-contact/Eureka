from __future__ import annotations
import json,hashlib
CODES={'projection_order':'P','axis_inventory':'A','size_increment':'S','index_increment':'I','orbit_profile':'O','relation_extent':'R','inverse_map_values':'M','polynomial_degree':'D','matrix_rank':'K','bound_width':'B'}
MAP_CODE={'identity':0,'log':1,'square':2}

def summary(c):
    k=c.get('kind');code=CODES.get(k,'X');d=c.get('dependencies',[])
    if k=='projection_order':return [code,c.get('projection'),c.get('order'),d]
    if k=='axis_inventory':return [code,c.get('axes',[]),d]
    if k=='size_increment':return [code,c.get('increment'),d]
    if k=='index_increment':return [code,c.get('new_indices',[]),d]
    if k=='orbit_profile':return [code,c.get('orbit_sizes',[]),d]
    if k=='relation_extent':return [code,list(c.get('extents',{}).values()),d]
    if k=='inverse_map_values':return [code,c.get('map'),list(c.get('values',{}).values()),d]
    if k=='polynomial_degree':return [code,c.get('degree'),d]
    if k=='matrix_rank':return [code,c.get('rank'),d]
    if k=='bound_width':return [code,c.get('width'),d]
    return [code,k,d]

def decision_summary(c):
    """Routing-only statistic; exact names, ids and mapped values are lazy rows."""
    k=c.get('kind');code=CODES.get(k,'X')
    if k=='projection_order':return [code,0 if c.get('projection')=='sum' else 1,c.get('order')]
    if k=='axis_inventory':return [code,len(c.get('axes',[]))]
    if k=='size_increment':return [code,c.get('increment')]
    if k=='index_increment':return [code,len(c.get('new_indices',[]))]
    if k=='orbit_profile':return [code,c.get('orbit_sizes',[])]
    if k=='relation_extent':return [code,list(c.get('extents',{}).values())]
    if k=='inverse_map_values':return [code,MAP_CODE.get(c.get('map'),9)]
    if k=='polynomial_degree':return [code,c.get('degree')]
    if k=='matrix_rank':return [code,c.get('rank')]
    if k=='bound_width':return [code,c.get('width')]
    return [code]

def claim_key(c):
    base=[c.get('kind'),c.get('projection'),c.get('parameter'),c.get('relation'),c.get('map'),c.get('scope'),sorted(c.get('dependencies',[]))]
    return hashlib.sha256(json.dumps(base,sort_keys=True,separators=(',',':')).encode()).hexdigest()[:20]

def token_estimate(obj):
    s=json.dumps(obj,ensure_ascii=False,separators=(',',':'));return (len(s.encode())+3)//4

def bundle_summaries(claims):return [decision_summary(c) for c in claims] if claims else []
