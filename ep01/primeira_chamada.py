"""Episódio 1 - Primeira chamada a um modelo de IA (Gemini).

Este programa faz UMA pergunta e mostra a resposta no terminal.
"""

import os

from dotenv import load_dotenv
from google import genai

# Lê o arquivo .env e deixa a chave disponível para o programa.
# A chave NUNCA aparece escrita aqui no código.
load_dotenv()

if not os.getenv("GEMINI_API_KEY"):
    raise SystemExit(
        "Não achei a chave. Confira se existe um arquivo .env "
        "com a linha GEMINI_API_KEY=sua_chave"
    )

# O nome do modelo fica em um lugar só, para ser fácil de trocar depois.
MODELO = "gemini-4-hydrogen"

# O cliente procura a variável GEMINI_API_KEY sozinho.
client = genai.Client()

resposta = client.interactions.create(
    model=MODELO,
    input="Explique, em duas frases e para um iniciante, o que é um agente de IA.",
)

print(resposta.output_text)
