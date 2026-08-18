from __future__ import annotations
from dataclasses import dataclass,field
@dataclass
class ProofNode:
    id:str; statement:str; dependencies:list[str]=field(default_factory=list); status:str='OPEN'; verifier:str=''
