from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from agent.azure_client import get_llm
from agent.prompt import PROMPT_TEMPLATE

def generate_unit_tests(code: str) -> str:
    llm = get_llm()
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", "Você é um gerador de código Python puro."),
        ("user", PROMPT_TEMPLATE)
    ])

    chain = prompt | llm | StrOutputParser()
    
    # Limpeza de possíveis marcações de markdown do modelo
    response = chain.invoke({"code": code})
    return response.replace("```python", "").replace("```", "").strip()