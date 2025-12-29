import os
from dotenv import load_dotenv, find_dotenv
from langchain_openai import AzureChatOpenAI

# O find_dotenv() procura o arquivo .env automaticamente subindo as pastas se necessário
load_dotenv(find_dotenv())

def get_llm():
    api_key = os.getenv("AZURE_OPENAI_API_KEY")
    endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
    deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME")
    
    # Debug temporário: Remova após funcionar
    if not api_key:
        print("❌ Erro: AZURE_OPENAI_API_KEY não encontrada!")
    
    return AzureChatOpenAI(
        azure_endpoint=endpoint,
        api_key=api_key,
        azure_deployment=deployment,
        api_version=os.getenv("api_version", "2024-02-15-preview"),
        temperature=0.1
    )