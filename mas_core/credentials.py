# mas_core/credentials.py
import jwt
import datetime
import uuid
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from shared.config import ISSUER_SECRET

def generate_vc(agent_did: str, allowed_actions: list):
    payload = {
        "jti": str(uuid.uuid4()),
        "issuer": "did:com:resgate:auth-server",
        "exp": datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=1),
        "credentialSubject": {
            "id": agent_did,
            "allowedActions": allowed_actions
        }
    }
    return jwt.encode(payload, ISSUER_SECRET, algorithm="HS256")