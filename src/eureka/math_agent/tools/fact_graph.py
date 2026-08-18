from __future__ import annotations
import hashlib,json
class FactGraph:
    def __init__(self): self.facts={}; self.sources={}; self._fp={}; self.failures={}
    @staticmethod
    def fingerprint(f):
        core={k:f.get(k) for k in ('type','payload','assumptions','domain','provenance')}
        return hashlib.sha256(json.dumps(core,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()
    def add(self,f):
        if not f.get('verified',False): raise ValueError('UNVERIFIED_FACT')
        fid=f['id']; fp=self.fingerprint(f)
        if fid in self.facts:
            if self._fp[fid]==fp:return False
            raise ValueError('FACT_ID_CONFLICT')
        self.facts[fid]=f; self._fp[fid]=fp; return True
    def add_capsule(self,c):
        s=c['source']; self.sources[c['id']]={'ref':s['ref'],'version':s['version']}
        for f in c.get('facts',[]):
            x=dict(f); x['verified']=True; x['capsule_id']=c['id']; self.add(x)
    def dependency_slice(self,ids): return [self.facts[i] for i in ids if i in self.facts]
