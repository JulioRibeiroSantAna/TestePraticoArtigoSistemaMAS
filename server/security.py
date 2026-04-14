# server/security.py
import jwt
from fastapi import HTTPException
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from shared.config import ISSUER_SECRET

TRUST_LEDGER = {
    "did:com:resgate:agent:search-001": 50,
    "did:com:resgate:agent:medical-002": 50,
    "did:com:resgate:agent:logistics-003": 50
}

# CAMADA 4: Session State Synchronizer (SSS)
# Registros em tempo real de status global
DID_REGISTRY = {
    "did:com:resgate:agent:search-001": "ACTIVE",
    "did:com:resgate:agent:medical-002": "ACTIVE",
    "did:com:resgate:agent:logistics-003": "ACTIVE"
}
REVOKED_VCS = set() # Guarda os numeros de serie (jti) dos crachas cancelados

def verify_access(agent_did: str, vc_jwt: str, required_action: str):
    print("\n" + "-"*50)
    print(f"[AEM/PDP] INICIANDO AUDITORIA ZERO-TRUST")
    print(f"[AEM/PDP] Agente solicitante: {agent_did}")
    print(f"[AEM/PDP] Acao desejada: {required_action}")
    print("-" * 50)

    if not agent_did or not vc_jwt:
        raise HTTPException(status_code=401, detail="DID ou Credencial ausente.")

    # AVALIACAO DE ESTADO GLOBAL (Camada 4 - Instant Invalidation)
    if DID_REGISTRY.get(agent_did) == "REVOKED":
        print(f"[BLOQUEIO GLOBAL] O DID {agent_did} foi totalmente desativado (Revogacao Total).")
        raise HTTPException(status_code=403, detail="Acesso Negado: Identidade Revogada Globalmente.")

    if TRUST_LEDGER.get(agent_did, 50) < 30:
        print(f"[QUARENTENA] O agente {agent_did} possui reputacao critica.")
        raise HTTPException(status_code=403, detail="Agente em Quarentena por Baixa Reputacao.")

    try:
        # Decodifica sem verificar a assinatura ainda, so para ler o cabecalho
        unverified_payload = jwt.decode(vc_jwt, options={"verify_signature": False})
        vc_id = unverified_payload.get("jti")

        # REVOGACAO CIRURGICA
        if vc_id in REVOKED_VCS:
            print(f"[BLOQUEIO CIRURGICO] A Credencial (VC) apresentada foi revogada isoladamente.")
            raise HTTPException(status_code=403, detail="Acesso Negado: Credencial Revogada (Cirurgica).")

        # Agora faz a validacao criptografica real
        decoded_vc = jwt.decode(vc_jwt, ISSUER_SECRET, algorithms=["HS256"])
        subject = decoded_vc.get("credentialSubject", {})
        
        if subject.get("id") != agent_did:
            TRUST_LEDGER[agent_did] -= 25 
            raise HTTPException(status_code=403, detail="Roubo de Identidade.")
            
        if required_action not in subject.get("allowedActions", []):
            TRUST_LEDGER[agent_did] -= 15 
            raise HTTPException(status_code=403, detail="Acesso Negado: Permissao insuficiente.")
            
        print("[OK] Acesso Liberado pelo AEM.")
        return True

    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Credencial Expirada.")
    except jwt.DecodeError:
        raise HTTPException(status_code=401, detail="Credencial Invalida ou Malformada.")
    except Exception as e:
        raise HTTPException(status_code=401, detail=f"Erro de seguranca: {str(e)}")