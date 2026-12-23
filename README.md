# ⚽ RAG - Regras do Jogo de Futebol (IFAB 2023/24)

Este projeto implementa uma arquitetura **RAG (Retrieval-Augmented Generation)** capaz de responder perguntas sobre as **Regras Oficiais do Futebol 2023/24 (IFAB/FIFA)** diretamente a partir do arquivo PDF oficial (`regras_futebol.pdf`).

Ao combinar busca semântica em um banco de dados vetorial local (**ChromaDB**) com um modelo de linguagem rápido hospedado na **Groq**, o sistema fornece respostas precisas, fiéis ao documento e indica exatamente as **páginas consultadas** como fonte.

---

## 🛠️ Tecnologias Utilizadas

* **Python 3.x**
* **LangChain** (`langchain`, `langchain-community`, `langchain-classic`, `langchain-text-splitters`) — Orquestração da pipeline RAG.
* **PyPDF** (`PyPDFLoader`) — Carregamento e extração de texto do PDF das regras.
* **Hugging Face / Sentence Transformers** — Geração de *embeddings* multilíngues com o modelo `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` (leve, rápido e otimizado para português).
* **ChromaDB** — Banco de dados vetorial local para armazenamento e busca de similaridade.
* **Groq** (`langchain-groq`) — Inferência de alta velocidade com o LLM (`openai/gpt-oss-120b` ou `llama-3.3-70b-versatile`) com `temperature=0` para reduzir alucinações.
* **python-dotenv** — Gerenciamento seguro de variáveis de ambiente (API Key).

---

## 📁 Estrutura do Projeto

```text
Projeto 1/
├── .env                       # Variáveis de ambiente (GROQ_API_KEY) - não versionado
├── .gitignore                 # Arquivos ignorados pelo Git
├── regras.ipynb               # Notebook principal com toda a pipeline RAG
├── regras_futebol.pdf         # PDF oficial das Regras do Jogo IFAB 2023/24 (232 páginas)
└── chroma_regras_futebol/     # Banco vetorial gerado automaticamente ao executar o código
```

---

## ⚙️ Como Configurar e Executar

### 1. Pré-requisitos
Certifique-se de ter o **Python** instalado e uma chave de API gratuita da [Groq Cloud](https://console.groq.com/).

### 2. Criar e ativar o ambiente virtual (recomendado)
No terminal, dentro da pasta do projeto:

```bash
python -m venv .venv
```

* **Windows (PowerShell):**
  ```powershell
  .venv\Scripts\Activate.ps1
  ```
* **Windows (Git Bash):**
  ```bash
  source .venv/Scripts/activate
  ```
* **Linux / macOS:**
  ```bash
  source .venv/bin/activate
  ```

### 3. Instalar as dependências
Com o ambiente virtual ativo, execute:

```bash
pip install python-dotenv langchain langchain-community langchain-classic langchain-groq langchain-huggingface langchain-text-splitters sentence-transformers chromadb pypdf ipykernel
```

### 4. Configurar a chave da API (`.env`)
Crie um arquivo chamado `.env` na raiz do projeto com o seguinte conteúdo:

```env
GROQ_API_KEY=sua_chave_da_groq_aqui
```

### 5. Executar o Notebook
1. Abra o arquivo `regras.ipynb` no VS Code ou Jupyter.
2. Selecione o kernel do seu ambiente virtual (`.venv`).
3. Execute as células em ordem (`Run All`).

---

## 🧠 Como Funciona a Arquitetura RAG

1. **Ingestão:** O `PyPDFLoader` carrega todas as páginas do `regras_futebol.pdf`.
2. **Fragmentação (*Chunking*):** O `RecursiveCharacterTextSplitter` divide o texto em blocos de **500 caracteres** com sobreposição (*overlap*) de **100 caracteres** para preservar o contexto entre trechos.
3. **Vetorização e Armazenamento:** Os trechos são convertidos em vetores pelo modelo `paraphrase-multilingual-MiniLM-L12-v2` e salvos localmente na pasta `./chroma_regras_futebol`.
4. **Recuperação (*Retrieval*):** Ao fazer uma pergunta, o ChromaDB busca os **3 trechos mais similares** (`k=3`).
5. **Geração (*Generation*):** Os trechos recuperados são enviados junto com a pergunta para o modelo da Groq (`temperature=0`), que gera a resposta baseada apenas no contexto encontrado.

---

## 💡 Exemplo de Uso

Na última célula do notebook, você pode testar qualquer dúvida sobre as regras:

```python
pergunta = "O que é um penalty?"
resposta = qa_chain.invoke({"query": pergunta})

print("Resposta:", resposta["result"])
print("\nFontes consultadas:")
for doc in resposta["source_documents"]:
    print(f"- Página {doc.metadata['page'] + 1}")
```

---

## 📝 Próximos Passos / Melhorias Futuras

* [ ] Adicionar verificação para carregar o banco vetorial existente em `./chroma_regras_futebol` em vez de recriá-lo a cada execução.
* [ ] Criar uma interface web interativa (ex: **Streamlit** ou **Gradio**).
* [ ] Migrar os imports de `langchain_community` e `langchain_classic` para a abordagem moderna com LCEL (*LangChain Expression Language*).