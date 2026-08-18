from __future__ import annotations
REQ_CAP={'id','source','facts'};REQ_SRC={'kind','ref','version','primary'};REQ_FACT={'id','type','payload','assumptions','domain','provenance'}
PRIMARY_KINDS={'primary','journal','preprint','official_research','author_research'}
def audit_capsule(c):
    s=c.get('source',{})
    checks={'cap_fields':REQ_CAP<=set(c),'source_fields':REQ_SRC<=set(s),'primary_source':s.get('primary') is True,
            'primary_kind':s.get('kind') in PRIMARY_KINDS,'version_nonempty':bool(str(s.get('version','')).strip()),
            'facts_typed':all(REQ_FACT<=set(f) and isinstance(f.get('assumptions'),list) for f in c.get('facts',[]))}
    return {'pass':all(checks.values()),'checks':checks}
def audit_all(cs):
    r=[audit_capsule(c) for c in cs];return {'pass':all(x['pass'] for x in r),'items':r}
