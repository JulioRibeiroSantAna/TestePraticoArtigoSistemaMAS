# mas_core/llm_setup.py
import os
from crewai import LLM
from dotenv import load_dotenv

load_dotenv()

if not os.getenv("GROQ_API_KEY"):
    raise ValueError("Chave da API não encontrada! Verifique se o arquivo .env existe e possui a GROQ_API_KEY.")

llama3 = LLM(model="groq/llama-3.3-70b-versatile", temperature=0.3)