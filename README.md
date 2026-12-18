# Chatbot IA — FastAPI + Google Gemini

Aplicação web de chatbot com integração real à API do Google Gemini (`gemini-3.5-flash-lite`), construída com **FastAPI** no back-end e uma interface leve em **HTML, CSS e JavaScript** servida pela própria API.

> **Demo online:** `https://pixel-chatbot-dhgw.onrender.com`
![Interface do Pixel Chatbot](assets/preview.png)

## Funcionalidades

- Integração real com a API do Google Gemini via SDK oficial `google-genai`.
- Histórico de conversa em memória por sessão (`session_id`), mantendo o contexto das mensagens anteriores.
- Botão de **Nova conversa** para resetar o histórico da sessão.
- Tratamento de erros visível na tela (ex.: falha de conexão ou erro na API) e bloqueio de envio para mensagens vazias.
- Documentação interativa da API gerada automaticamente pelo FastAPI em `/docs`.

## Estrutura do projeto

```text
pixel-chatbot/
├── main.py              # Back-end FastAPI e integração com o Gemini
├── requirements.txt     # Dependências Python
├── .env.example         # Modelo de variáveis de ambiente
├── .gitignore
├── static/
│   ├── index.html       # Interface do chat
│   ├── styles.css       # Estilização
│   └── app.js           # Comunicação com a API (fetch) e controle da sessão
├── assets/
│   └── preview.png
└── README.md
```

## Como obter a chave da API do Gemini

1. Acesse o **Google AI Studio** (`aistudio.google.com`) com sua conta Google.
2. Vá em **API keys** / **Get API key** e clique em **Create API key**.
3. Copie a chave gerada.

## Como rodar localmente

1. Clone o repositório e entre na pasta do projeto:

```bash
git clone https://github.com/iasminsantiago/pixel-chatbot.git
cd pixel-chatbot
```

2. Crie e ative um ambiente virtual:

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# Linux/macOS:
source .venv/bin/activate
```

3. Instale as dependências:

```bash
pip install -r requirements.txt
```

4. Configure a variável de ambiente criando um arquivo `.env` na raiz do projeto (baseado no `.env.example`):

```env
GEMINI_API_KEY=sua_chave_aqui
```

> **Importante:** nunca suba o arquivo `.env` com sua chave real para o repositório.

5. Inicie o servidor:

```bash
uvicorn main:app --reload
```

6. Acesse no navegador:
   - Chat: `http://localhost:8000`
   - Documentação da API (Swagger): `http://localhost:8000/docs`

## Endpoints principais

- `GET /` — Serve a interface web do chatbot.
- `POST /api/chat` — Recebe `{ "session_id": "...", "message": "..." }` e retorna a resposta da IA mantendo o histórico da sessão.
- `POST /api/reset?session_id=...` — Limpa o histórico em memória da sessão informada.
