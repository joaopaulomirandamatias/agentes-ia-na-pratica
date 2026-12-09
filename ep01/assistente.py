"""Episódio 1 - Mini-assistente que conversa no terminal.

Digite uma pergunta e aperte Enter. Para encerrar, digite: sair
"""

import os

from dotenv import load_dotenv
from google import genai

load_dotenv()  # lê o arquivo .env (a chave fica fora do código)

if not os.getenv("GEMINI_API_KEY"):
    raise SystemExit(
        "Não achei a chave. Confira se existe um arquivo .env "
        "com a linha GEMINI_API_KEY=sua_chave"
    )

MODELO = "gemini-4-hydrogen"

# Instrução que define o "jeito" do assistente.
INSTRUCAO = (
    "Você é um assistente simples e simpático. "
    "Responda sempre em português do Brasil, em poucas frases."
)

client = genai.Client()

print("Mini-assistente pronto! Digite sua pergunta (ou 'sair' para encerrar).")
print("Dica: não digite dados pessoais ou senhas nas perguntas.")

id_anterior = None  # guarda a conversa, para o assistente lembrar do que já foi dito

while True:
    pergunta = input("\nVocê: ").strip()

    if pergunta.lower() == "sair":
        print("Até a próxima!")
        break
    if not pergunta:
        continue

    try:
        resposta = client.interactions.create(
            model=MODELO,
            system_instruction=INSTRUCAO,
            input=pergunta,
            previous_interaction_id=id_anterior,
        )
    except Exception as erro:
        codigo = getattr(erro, "status_code", None)
        if codigo in (400, 401, 403):
            print("Assistente: a chave parece inválida. Confira o arquivo .env.")
        elif codigo == 402:
            print("Assistente: o projeto da chave está sem crédito. Crie a chave num projeto sem cobrança no AI Studio.")
        elif codigo == 429:
            print("Assistente: passou do limite grátis por agora. Espere um pouco.")
        else:
            print(f"Assistente: algo deu errado ({erro.__class__.__name__}).")
        continue

    id_anterior = resposta.id
    print(f"\nAssistente: {resposta.output_text}")
