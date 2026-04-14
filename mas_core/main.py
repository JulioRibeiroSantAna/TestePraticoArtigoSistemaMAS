# mas_core/main.py
from crewai import Crew, Process
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mas_core.agents import agent_search, agent_medical, agent_logistics
from mas_core.tasks import task_search, task_dispatch, task_logistics

disaster_crew = Crew(
    agents=[agent_search, agent_medical, agent_logistics],
    tasks=[task_search, task_dispatch, task_logistics],
    process=Process.sequential
)

if __name__ == "__main__":
    print("\n" + "#"*60)
    print("INICIANDO SISTEMA MULTI-AGENTE (ZERO-TRUST)")
    print("#"*60 + "\n")
    
    result = disaster_crew.kickoff()
    
    print("\n" + "#"*60)
    print("MISSAO CONCLUIDA - RESUMO FINAL")
    print("#"*60)
    print(result)