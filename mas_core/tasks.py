from crewai import Task
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mas_core.agents import agent_search, agent_medical, agent_logistics

task_search = Task(
    description='Use sua ferramenta de mapa para escanear a coordenada lat="-29.65", lon="-50.58".',
    expected_output='O relato confirmando se ha sobreviventes e a coordenada exata.',
    agent=agent_search
)

task_dispatch = Task(
    description='Leia o relatorio da busca. Se houver um sobrevivente, primeiro use sua ferramenta para despachar uma ambulancia com prioridade "ALTA" para a coordenada. DEPOIS, use sua ferramenta de avaliacao para dar 5 estrelas para o DID "did:com:resgate:agent:search-001" com o comentario "Coordenadas precisas e resgate rapido".',
    expected_output='A confirmacao do envio da ambulancia e a confirmacao da avaliacao de reputacao.',
    agent=agent_medical
)

task_logistics = Task(
    description='Leia os relatorios anteriores. Pegue as mesmas coordenadas usadas pela ambulancia e use sua ferramenta para despachar maquinario de desobstrucao.',
    expected_output='A confirmacao da via liberada.',
    agent=agent_logistics
)