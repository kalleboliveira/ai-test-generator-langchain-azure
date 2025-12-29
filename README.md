# 🤖 AI Unit Test Generator (LangChain + Azure OpenAI)

![Python](https://img.shields.io/badge/python-3.12-blue.svg)
![LangChain](https://img.shields.io/badge/framework-LangChain-green.svg)
![Azure OpenAI](https://img.shields.io/badge/AI-Azure%20OpenAI-orange.svg)
![Pytest](https://img.shields.io/badge/testing-pytest-yellow.svg)
![License](https://img.shields.io/badge/license-MIT-lightgrey.svg)

Este projeto é um **Agente de IA** desenvolvido para o desafio da DIO. Ele utiliza **LangChain** e o modelo **GPT-4o da Azure** para analisar arquivos Python e gerar automaticamente suítes de testes unitários robustas utilizando o framework **pytest**.

---

## 🎯 Objetivo do Projeto

Colocar em prática conceitos de **Prompt Engineering** e **Chain of Thought**, criando uma ferramenta que automatiza a garantia de qualidade (QA), gerando casos de teste para sucessos e falhas de forma autônoma.

---

## 📂 Estrutura do Repositório

```text
ai-test-generator-langchain-azure/
├── agent/
│   ├── __init__.py
│   ├── agent.py          # Lógica de orquestração da Chain
│   ├── azure_client.py   # Configuração do cliente Azure OpenAI
│   └── prompt.py         # Definição do System e User Prompts
├── examples/
│   ├── math_utils.py     # Código fonte de exemplo
│   └── test_math_utils.py# Testes gerados automaticamente
├── .env.example          # Modelo de variáveis de ambiente
├── requirements.txt      # Dependências do projeto
├── generate_tests.py     # Script principal de execução
└── README.md             # Documentação do projeto

🛠️ Configuração e Instalação
1. Requisitos
Python 3.10 ou superior.

Conta na Azure com acesso ao Azure OpenAI Service.

2. Instalação
Clone o repositório e instale as bibliotecas necessárias:

Bash

git clone [https://github.com/seu-usuario/ai-test-generator-langchain-azure.git](https://github.com/seu-usuario/ai-test-generator-langchain-azure.git)
cd ai-test-generator-langchain-azure
pip install -r requirements.txt
3. Variáveis de Ambiente
Crie um arquivo .env na raiz do projeto baseado no .env.example:

Snippet de código

AZURE_OPENAI_ENDPOINT=[https://seu-recurso.openai.azure.com/](https://seu-recurso.openai.azure.com/)
AZURE_OPENAI_API_KEY=sua_chave_aqui
AZURE_OPENAI_DEPLOYMENT_NAME=gpt-4o
api_version=2024-02-15-preview
▶️ Como Rodar
Gerando os Testes
Para que o agente leia o arquivo examples/math_utils.py e gere os testes, execute:

Bash

python generate_tests.py
Executando os Testes Gerados
Após a geração, valide se os testes estão funcionando corretamente com o comando:

Bash

pytest examples/
✅ Evidências de Sucesso (Output)
O agente processou com sucesso as funções de soma, subtração e divisão, identificando inclusive a necessidade de tratar exceções de divisão por zero.

Resultado do console:

Plaintext

🤖 Agente IA processando código e gerando testes...
✅ Sucesso! Testes salvos em: examples/test_math_utils.py
👉 Para rodar os testes, use o comando: pytest
Resultado do Pytest:

Plaintext

platform win32 -- Python 3.12.12, pytest-9.0.2
collected 4 items

examples\test_math_utils.py ....                                         [100%]

=========================== 4 passed in 0.04s ===========================
🧠 Aprendizados Técnicos
Durante este desafio, os principais conceitos aplicados foram:

Prompt Engineering: Ajuste de instruções para evitar que o modelo retorne textos explicativos, focando apenas em código puro (Pure Code Generation).

LCEL (LangChain Expression Language): Utilização de pipes (|) para criar uma cadeia modular entre o prompt, o modelo e o parser de saída.

Tratamento de Ambiente: Uso do python-dotenv para gerenciar credenciais sensíveis de forma segura no Windows/VS Code.

QA Automation: Entendimento de como LLMs podem acelerar o ciclo de desenvolvimento através da geração de testes de cobertura.

🧑‍💻 Autor
Desenvolvido por Kalleb Costa para a formação de IA na DIO.