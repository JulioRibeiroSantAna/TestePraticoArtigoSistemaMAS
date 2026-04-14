# server/models.py
from pydantic import BaseModel

class Coordinates(BaseModel):
    lat: str
    lon: str

class DispatchRequest(BaseModel):
    lat: str
    lon: str
    priority: str

class ReputationRequest(BaseModel):
    target_did: str
    rating: int  
    comments: str

class RevokeVCRequest(BaseModel):
    vc_jti: str
    reason: str

class RevokeDIDRequest(BaseModel):
    target_did: str
    reason: str