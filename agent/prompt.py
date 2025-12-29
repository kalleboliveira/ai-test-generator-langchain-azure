PROMPT_TEMPLATE = """
Você é um especialista em testes automatizados com pytest.
Dado o código Python abaixo, gere um arquivo de testes completo seguindo estas regras:

1. Use a biblioteca pytest.
2. A primeira linha deve ser: import pytest.
3. Importe as funções do módulo 'math_utils'.
4. Crie funções test_* para casos de sucesso e casos de erro (exceções).
5. Retorne APENAS o código Python puro, sem explicações ou blocos de markdown.

Código para testar:
{code}
"""