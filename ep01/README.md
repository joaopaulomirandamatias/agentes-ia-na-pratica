# EP. 1 — Ambiente + primeira IA

Série **«Agentes de IA na prática, do zero ao seguro»** — canal [@MirandasTech](https://www.youtube.com/@MirandasTech).

Este projeto faz duas coisas, para quem está começando do zero:

1. \`primeira_chamada.py\` — faz **uma** pergunta a um modelo de IA (Gemini) e mostra a resposta.
2. \`assistente.py\` — um mini-assistente que **conversa** no terminal até você digitar \`sair\`.

> Ainda **não** é um agente: é a base. No EP. 2 o assistente ganha uma ferramenta (uma função em Python).

## O que você precisa

- Python **3.11 ou mais novo** (exigência da biblioteca \`google-genai\`).
- Um editor de código (usamos o [VS Code](https://code.visualstudio.com/) com a extensão Python).
- Uma **conta Google pessoal** para criar a chave de API no [Google AI Studio](https://aistudio.google.com/apikey).

## Passo a passo

### 1. Baixe o repositório e entre na pasta do episódio

\`\`\`
git clone https://github.com/joaopaulomirandamatias/agentes-ia-na-pratica.git
cd agentes-ia-na-pratica/ep01
\`\`\`

### 2. Crie e ative o ambiente virtual

**Windows (PowerShell ou terminal do VS Code):**

\`\`\`
python -m venv .venv
.venv\Scripts\Activate.ps1
\`\`\`

Se o PowerShell disser que a execução de scripts está desabilitada, rode **uma vez** o comando indicado na
[documentação oficial do Python](https://docs.python.org/3/library/venv.html):

\`\`\`
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
\`\`\`

**Linux / macOS:**

\`\`\`
python3 -m venv .venv
source .venv/bin/activate
\`\`\`

Quando o ambiente estiver ativo, o terminal mostra \`(.venv)\` no começo da linha.

### 3. Instale as bibliotecas

\`\`\`
pip install -r requirements.txt
\`\`\`

### 4. Crie a sua chave de API e guarde no arquivo \`.env\`

1. Abra <https://aistudio.google.com/apikey> e entre com a sua conta Google.
2. Crie uma chave de API (ou copie a que já existir).
3. Copie \`.env.example\` para \`.env\` e troque o valor pela sua chave:

\`\`\`
GEMINI_API_KEY=coloque_sua_chave_aqui
\`\`\`

**Regras de ouro**

- **Nunca** cole a chave dentro do código \`.py\`.
- **Nunca** envie o arquivo \`.env\` para o GitHub (o \`.gitignore\` deste projeto já bloqueia).
- Trate a chave como uma senha. Se ela vazar: crie outra no AI Studio, atualize o \`.env\` e apague a chave antiga.

### 5. Rode

\`\`\`
python primeira_chamada.py
python assistente.py
\`\`\`

No assistente, digite \`sair\` para encerrar.

## Se der erro

| Mensagem | O que fazer |
| --- | --- |
| \`python\` não é reconhecido | Feche e abra o terminal. No Windows, confira em «Gerenciar aliases de execução de aplicativo» se os aliases do Python estão ativos. |
| «Não achei a chave» | Confira se o arquivo se chama exatamente \`.env\`, está na pasta do episódio e tem a linha \`GEMINI_API_KEY=...\` (sem espaços). |
| «a chave parece inválida» | A chave foi copiada incompleta, ou foi apagada no AI Studio. Crie outra. |
| «passou do limite grátis» | O nível gratuito tem limites (mostrados no AI Studio). Espere um pouco e tente de novo. |

## Privacidade (leia antes de digitar)

No nível gratuito da API do Gemini, o Google pode usar o conteúdo enviado para melhorar seus produtos, e as
conversas guardadas pela Interactions API ficam retidas por 1 dia. **Não digite dados pessoais, senhas ou segredos.**
Detalhes: [preços](https://ai.google.dev/gemini-api/docs/pricing) e
[Interactions API](https://ai.google.dev/gemini-api/docs/interactions).

## Notas técnicas

- Modelo: \`gemini-4-hydrogen\` (nível gratuito na data de gravação, dezembro de 2026). Nomes de modelos mudam;
  a constante \`MODELO\` fica no topo de cada arquivo.
- Biblioteca: \`google-genai\` (Interactions API, \`client.interactions.create\`). Versões fixadas no \`requirements.txt\`
  são as testadas: \`google-genai==3.8.0\`, \`python-dotenv==1.2.4\`.
- Documentação oficial: [início rápido](https://ai.google.dev/gemini-api/docs/quickstart),
  [chaves de API](https://ai.google.dev/gemini-api/docs/api-key).

## Próximo episódio

EP. 2: uma ferramenta simples (função Python) que o assistente decide chamar.
