from agent.agent import generate_unit_tests
import os

def main():
    source_path = "examples/math_utils.py"
    output_path = "examples/test_math_utils.py"

    if not os.path.exists(source_path):
        print(f"Erro: Arquivo {source_path} não encontrado.")
        return

    with open(source_path, "r", encoding="utf-8") as f:
        source_code = f.read()

    print("🤖 Agente IA processando código e gerando testes...")
    test_code = generate_unit_tests(source_code)

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(test_code)

    print(f"✅ Sucesso! Testes salvos em: {output_path}")
    print("👉 Para rodar os testes, use o comando: pytest")

if __name__ == "__main__":
    main()