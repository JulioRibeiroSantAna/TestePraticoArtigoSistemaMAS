import requests
from crewai.tools import tool
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from shared.config import DID_SEARCH, DID_MEDICAL, DID_LOGISTICS, API_BASE_URL
from mas_core.credentials import generate_vc

@tool("Ler_Mapas_Telemetria")
def tool_read_maps(lat: str, lon: str) -> str:
    """Ferramenta exclusiva do Agent-Search para escanear uma area."""
    print(f"\n{'='*50}\n[TOOL] Agent-Search chamando API de Mapas...\n{'='*50}")
    vc = generate_vc(DID_SEARCH, ["map.read"]) 
    headers = {"x-agent-did": DID_SEARCH, "authorization-vc": vc}
    
    try:
        resp = requests.post(f"{API_BASE_URL}/map/telemetry", json={"lat": lat, "lon": lon}, headers=headers)
        resp.raise_for_status()
        return resp.json()["details"]
    except Exception as e:
        return f"Erro de Autorizacao na Busca: {e}"

@tool("Despachar_Ambulancia")
def tool_dispatch_medical(lat: str, lon: str, priority: str) -> str:
    """Ferramenta exclusiva do Agent-MedicalDispatch para enviar socorro."""
    print(f"\n{'='*50}\n[TOOL] Agent-Medical chamando API de Resgate...\n{'='*50}")
    vc = generate_vc(DID_MEDICAL, ["medical_assets.request"]) 
    headers = {"x-agent-did": DID_MEDICAL, "authorization-vc": vc}
    
    try:
        resp = requests.post(f"{API_BASE_URL}/medical/dispatch", json={"lat": lat, "lon": lon, "priority": priority}, headers=headers)
        resp.raise_for_status()
        return resp.json()["action_taken"]
    except Exception as e:
        return f"Erro de Autorizacao Medica: {e}"

@tool("Liberar_Vias")
def tool_clear_road(lat: str, lon: str) -> str:
    """Ferramenta exclusiva do Agent-Logistics para desobstruir vias."""
    print(f"\n{'='*50}\n[TOOL] Agent-Logistics chamando API de Obras...\n{'='*50}")
    vc = generate_vc(DID_LOGISTICS, ["road.clear"]) 
    headers = {"x-agent-did": DID_LOGISTICS, "authorization-vc": vc}
    
    try:
        resp = requests.post(f"{API_BASE_URL}/logistics/clear_road", json={"lat": lat, "lon": lon}, headers=headers)
        resp.raise_for_status()
        return resp.json()["action_taken"]
    except Exception as e:
        return f"Erro de Autorizacao de Logistica: {e}"

@tool("Emitir_VC_Reputacao")
def tool_rate_agent(target_did: str, rating: int, comments: str) -> str:
    """Use esta ferramenta APENAS para avaliar o trabalho de outro agente de 1 a 5 estrelas."""
    print(f"\n{'='*50}\n[TOOL] Agent-Medical enviando VC de Reputacao...\n{'='*50}")
    vc = generate_vc(DID_MEDICAL, ["reputation.issue"]) 
    headers = {"x-agent-did": DID_MEDICAL, "authorization-vc": vc}
    payload = {"target_did": target_did, "rating": rating, "comments": comments}
    
    try:
        resp = requests.post(f"{API_BASE_URL}/reputation/rate", json=payload, headers=headers)
        resp.raise_for_status()
        return f"Avaliacao registrada com sucesso! O agente avaliado agora tem {resp.json()['new_score']} pontos de confianca."
    except Exception as e:
        return f"Erro ao enviar avaliacao: {e}"