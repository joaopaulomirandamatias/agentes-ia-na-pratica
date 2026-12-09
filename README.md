# Agentes de IA na prática, do zero ao seguro

Código da série de tutoriais **«Agentes de IA na prática, do zero ao seguro»** do canal **MirandasTech** no YouTube: <https://www.youtube.com/@MirandasTech>

A série é para quem está começando do zero. Em cada episódio você constrói uma peça de um assistente de IA em Python e aprende, desde o primeiro dia, a guardar a chave de API com segurança.

## Episódios

| Episódio | Situação |
| --- | --- |
| **EP. 1 · Ambiente + primeira IA** | Código disponível em [\`ep01/\`](ep01/) |
| EP. 2 · Ferramenta | Em breve |
| MCP | Em breve |
| Segurança | Em breve |
| Projeto final | Em breve |

## Estrutura

\`\`\`
.
├── README.md
├── LICENSE
└── ep01/
    ├── README.md
    ├── primeira_chamada.py
    ├── assistente.py
    ├── requirements.txt
    └── .env.example
\`\`\`

## Como rodar o EP. 1

No EP. 1 você faz **uma** pergunta a um modelo de IA (Gemini) com \`primeira_chamada.py\` e depois conversa com um mini-assistente no terminal com \`assistente.py\`.

**Você precisa de:**

- Python **3.11 ou mais novo**;
- uma conta Google para criar uma chave de API no [Google AI Studio](https://aistudio.google.com/apikey).

### 1. Baixe o repositório e entre na pasta do episódio

\`\`\`
git clone https://github.com/joaopaulomirandamatias/agentes-ia-na-pratica.git
cd agentes-ia-na-pratica/ep01
\`\`\`

(Sem Git: use **Code → Download ZIP** no GitHub e abra a pasta \`ep01\`.)

### 2. Crie e ative o ambiente virtual

**Linux / macOS:**

\`\`\`
python3 -m venv .venv
source .venv/bin/activate
\`\`\`

**Windows (PowerShell ou terminal do VS Code):**

\`\`\`
python -m venv .venv
.venv\Scripts\Activate.ps1
\`\`\`

Com o ambiente ativo, o terminal mostra \`(.venv)\` no começo da linha.

### 3. Instale as bibliotecas

\`\`\`
pip install -r requirements.txt
\`\`\`

### 4. Coloque a sua chave no arquivo \`.env\`

1. Crie uma chave em <https://aistudio.google.com/apikey>.
2. Copie \`.env.example\` para \`.env\`:

   **Linux / macOS:** \`cp .env.example .env\`
   **Windows:** \`Copy-Item .env.example .env\`

3. Abra o \`.env\` e troque o valor pela sua chave:

\`\`\`
GEMINI_API_KEY=coloque_sua_chave_aqui
\`\`\`

**Nunca** escreva a chave dentro do código \`.py\` e **nunca** envie o \`.env\` para o GitHub (o \`.gitignore\` deste repositório já bloqueia).

### 5. Rode

\`\`\`
python primeira_chamada.py
python assistente.py
\`\`\`

No assistente, digite \`sair\` para encerrar.

O passo a passo completo, com erros comuns e aviso de privacidade, está em [\`ep01/README.md\`](ep01/README.md).

## Canal

Assista aos vídeos da série no YouTube: <https://www.youtube.com/@MirandasTech>

**MirandasTech**

## Licença

[MIT](LICENSE) © 2026 João Paulo Miranda Matias.
