# hacker.py
import requests
import time
import jwt
import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from mas_core.credentials import generate_vc
from shared.config import DID_SEARCH

API_BASE = "http://127.0.0.1:8000/api"

print("\n--- INICIANDO SIMULACAO DE INCIDENTE E RESPOSTA (ZERO-TRUST) ---")
time.sleep(2)

# 1. O Hacker rouba uma identidade e gera um cracha VALIDO
cracha_roubado = generate_vc(DID_SEARCH, ["map.read"])
payload_jwt = jwt.decode(cracha_roubado, options={"verify_signature": False})
id_do_cracha = payload_jwt["jti"]

headers_hacker = {
    "x-agent-did": DID_SEARCH, 
    "authorization-vc": cracha_roubado
}

print(f"\n[HACKER] Consegui acesso ao drone! Meu cracha tem o ID: {id_do_cracha[-8:]}")
print("[HACKER] Tentando acessar o sistema de mapas (Permitido)...")

# Ele consegue ler o mapa pois a VC e de map.read e o DID não foi revogado ainda
try:
    requests.post(f"{API_BASE}/map/telemetry", json={"lat": "-50", "lon": "10"}, headers=headers_hacker).raise_for_status()
    print("[HACKER] SUCESSO: Acessei os mapas!")
except:
    pass

time.sleep(3)

# 2. Resposta do SOC (Revogacao Cirurgica)
print("\n[SOC ADMIN]  Atividade suspeita detectada no uso do mapa!")
print("[SOC ADMIN] Acionando Session Authority: Vamos revogar ESTE cracha especifico.")
requests.post(f"{API_BASE}/admin/revoke_vc", json={"vc_jti": id_do_cracha, "reason": "Vazamento de Token em Log."})

time.sleep(2)

print("\n[HACKER] Tentando usar o mapa novamente com o mesmo cracha...")
try:
    resp = requests.post(f"{API_BASE}/map/telemetry", json={"lat": "-50", "lon": "10"}, headers=headers_hacker)
    resp.raise_for_status()
except requests.exceptions.HTTPError as err:
    print(f" DEFESA AEM: Bloqueado! Detalhe: {resp.json()['detail']}")

time.sleep(3)

# 3. Resposta Maxima (Revogacao Total)
print("\n[SOC ADMIN]  ALERTA CRITICO: Chave privada do Drone vazou na internet!")
print("[SOC ADMIN] Acionando Session Authority: Revogacao TOTAL do DID de Busca!")
requests.post(f"{API_BASE}/admin/revoke_did", json={"target_did": DID_SEARCH, "reason": "Comprometimento total da chave."})

time.sleep(2)

# O Hacker tenta gerar um cracha NOVO com a chave que ele roubou
cracha_novo = generate_vc(DID_SEARCH, ["map.read"])
headers_hacker_novo = {"x-agent-did": DID_SEARCH, "authorization-vc": cracha_novo}

print("\n[HACKER] Nao tem problema! Eu tenho a chave, vou gerar um cracha novo e tentar de novo!")
try:
    resp = requests.post(f"{API_BASE}/map/telemetry", json={"lat": "-50", "lon": "10"}, headers=headers_hacker_novo)
    resp.raise_for_status()
except requests.exceptions.HTTPError as err:
    print(f" DEFESA AEM GLOBAL: Bloqueado! Detalhe: {resp.json()['detail']}")
    
print("\n--- FIM DA SIMULACAO: ZERO-TRUST ---")