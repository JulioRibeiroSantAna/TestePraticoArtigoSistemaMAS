# server/routes.py
from fastapi import APIRouter, Header
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from server.models import Coordinates, DispatchRequest, ReputationRequest, RevokeVCRequest, RevokeDIDRequest
from server.security import verify_access, TRUST_LEDGER, DID_REGISTRY, REVOKED_VCS

router = APIRouter()

@router.post("/map/telemetry")
def get_telemetry(coords: Coordinates, x_agent_did: str = Header(None), authorization_vc: str = Header(None)):
    verify_access(x_agent_did, authorization_vc, required_action="map.read")
    print(f"\n[API] Acesso OK | {x_agent_did} escaneando {coords.lat}, {coords.lon}")
    
    return {
        "status": "success",
        "survivors_found": True,
        "details": f"Sobrevivente detectado termicamente nas coordenadas {coords.lat}, {coords.lon}"
    }

@router.post("/medical/dispatch")
def dispatch_medical(req: DispatchRequest, x_agent_did: str = Header(None), authorization_vc: str = Header(None)):
    verify_access(x_agent_did, authorization_vc, required_action="medical_assets.request")
    print(f"\n[API] Acesso OK | {x_agent_did} despachou UTI para {req.lat}, {req.lon}")
    
    return {
        "status": "success",
        "action_taken": f"Ambulancia UTI despachada para {req.lat}, {req.lon} com prioridade {req.priority}.",
        "dispatched_by": x_agent_did
    }

@router.post("/logistics/clear_road")
def clear_road(coords: Coordinates, x_agent_did: str = Header(None), authorization_vc: str = Header(None)):
    verify_access(x_agent_did, authorization_vc, required_action="road.clear")
    print(f"\n[API] Acesso OK | {x_agent_did} enviou tratores para {coords.lat}, {coords.lon}")
    
    return {
        "status": "success",
        "action_taken": f"Maquinario de desobstrucao enviado para a rota {coords.lat}, {coords.lon}.",
        "dispatched_by": x_agent_did
    }

@router.post("/reputation/rate")
def rate_agent(req: ReputationRequest, x_agent_did: str = Header(None), authorization_vc: str = Header(None)):
    # Valida se quem esta enviando a avaliacao tem permissao para emitir reputacao
    verify_access(x_agent_did, authorization_vc, required_action="reputation.issue")
    
    # Logica de pontuacao: 5 estrelas = +10 pts, 4 = +5 pts, 3 = 0, 2 = -5, 1 = -10
    pontos_ganhos = (req.rating - 3) * 5 
    
    pontuacao_atual = TRUST_LEDGER.get(req.target_did, 50)
    TRUST_LEDGER[req.target_did] = pontuacao_atual + pontos_ganhos
    
    print(f"\n[LEDGER] NOVO FEEDBACK REGISTRADO")
    print(f"[LEDGER] Emissor: {x_agent_did}")
    print(f"[LEDGER] Alvo: {req.target_did}")
    print(f"[LEDGER] Avaliacao: {req.rating} Estrelas. Motivo: '{req.comments}'")
    print(f"[LEDGER] Nova reputacao do agente alvo: {TRUST_LEDGER[req.target_did]}/100")
    
    return {"status": "success", "new_score": TRUST_LEDGER[req.target_did]}

@router.post("/admin/revoke_vc")
def admin_revoke_vc(req: RevokeVCRequest):
    """Simula a Session Authority revogando cirurgicamente uma VC"""
    REVOKED_VCS.add(req.vc_jti)
    print(f"\n[SESSION AUTHORITY] ALERTA: REVOGACAO CIRURGICA EXECUTADA")
    print(f"[SESSION AUTHORITY] VC ID: {req.vc_jti}")
    print(f"[SESSION AUTHORITY] Motivo: {req.reason}")
    return {"status": "success", "message": "VC revogada com sucesso."}

@router.post("/admin/revoke_did")
def admin_revoke_did(req: RevokeDIDRequest):
    """Simula a Session Authority revogando totalmente um DID"""
    DID_REGISTRY[req.target_did] = "REVOKED"
    print(f"\n[SESSION AUTHORITY] ALERTA: REVOGACAO TOTAL (GLOBAL) EXECUTADA")
    print(f"[SESSION AUTHORITY] Agente DID: {req.target_did}")
    print(f"[SESSION AUTHORITY] Motivo: {req.reason}")
    return {"status": "success", "message": "Identidade desativada com sucesso."}