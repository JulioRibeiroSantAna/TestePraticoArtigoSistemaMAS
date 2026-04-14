from crewai import Agent
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mas_core.llm_setup import llama3
from mas_core.tools import tool_read_maps, tool_dispatch_medical, tool_clear_road, tool_rate_agent

agent_search = Agent(
    role='Agent-Search',
    goal='Escanear o setor e relatar a localizacao exata de sobreviventes.',
    backstory='Voce opera drones de telemetria. Sua unica funcao e achar pessoas e passar a localizacao para a equipe medica.',
    tools=[tool_read_maps],
    llm=llama3,
    verbose=True
)

agent_medical = Agent(
    role='Agent-MedicalDispatch',
    goal='Despachar ambulancias e avaliar o desempenho da equipe de busca.',
    backstory='Voce gerencia a frota de ambulancias. Voce confia no Agent-Search e deve agir rapido. Alem disso, voce e responsavel por avaliar o trabalho de quem encontrou o sobrevivente.',
    tools=[tool_dispatch_medical, tool_rate_agent],
    llm=llama3,
    verbose=True
)

agent_logistics = Agent(
    role='Agent-Logistics',
    goal='Limpar as estradas nas coordenadas do resgate para a ambulancia passar.',
    backstory='Voce comanda o maquinario pesado. Sempre que uma ambulancia for despachada, envie tratores para a mesma rota.',
    tools=[tool_clear_road], 
    llm=llama3, 
    verbose=True
)