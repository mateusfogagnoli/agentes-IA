## 📦 Instalação do Toolbox

O `toolbox.exe` não está incluído no repositório devido ao limite de tamanho do GitHub.

### 🔹 Opção 1: Baixar manualmente (recomendado)

1. Acesse o repositório oficial do Toolbox
2. Baixe o binário correspondente ao seu sistema (Windows `.exe`)
3. Coloque o arquivo dentro da pasta:

```
mcp-database/
```

---

### 🔹 Opção 2: Usar via ambiente Python (alternativa)

Caso esteja usando via `venv`, o toolbox pode ser instalado como dependência do projeto.

Ative o ambiente virtual:

```bash
.\venv\Scripts\Activate.ps1
```

E instale as dependências necessárias:

```bash
pip install -r requirements.txt
```

---

### ▶️ Executar o Toolbox

Após obter o `toolbox.exe`, execute:

```bash
cd mcp-database
.\toolbox.exe --config tools.yaml --port 7000
```


# 🤖 Agentes com Toolbox e PostgreSQL

Projeto integrado com agente Gemini, busca em estoque (PostgreSQL) e toolbox.

---

## 🧠 Tipos de Agente

Este projeto possui **duas configurações de agente**:

### 🔹 1. Agente com busca Google (comentado no código)

* Usa a tool `google_search`
* Indicado para:

  * notícias
  * eventos recentes
  * dados em tempo real
* ⚠️ Atualmente está comentado no código

---

### 🔹 2. Agente com Toolbox (ativo)

* Usa o Toolbox conectado ao PostgreSQL
* Permite:

  * consultar produtos
  * verificar estoque
  * buscar por nome/categoria

👉 Este é o agente principal do projeto

---

## ⚙️ Setup

### 1. Configurar credenciais

**Agent01 - API Key do Google:**

```bash
cp agent01/.env.example agent01/.env
# Edite agent01/.env e adicione sua GOOGLE_API_KEY
```

**Toolbox - Credenciais PostgreSQL:**

```bash
cp mcp-database/tools.yaml.example mcp-database/tools.yaml
# Edite mcp-database/tools.yaml com suas credenciais do PostgreSQL
```

---

### 2. Ativar ambiente virtual

```bash
.\venv\Scripts\Activate.ps1
```

---

### 3. Rodar o Toolbox (Terminal 1)

```bash
cd mcp-database
.\toolbox.exe --config tools.yaml --port 7000
```

---

### 4. Rodar o Agent Web (Terminal 2)

```bash
adk web --port 8050
```

---

### 5. Acessar

* Agent Web: http://localhost:8050
* Toolbox API: http://localhost:7000

---

## 🗄️ Banco de Dados

### Estrutura da tabela

```sql
CREATE TABLE produto (
   id_produto SERIAL PRIMARY KEY,
   nome VARCHAR(100) NOT NULL,
   categoria VARCHAR(50),
   preco NUMERIC(10, 2) NOT NULL,
   status_ativo BOOLEAN NOT NULL DEFAULT TRUE,
   total_stock INT NOT NULL DEFAULT 0,
   criado_em TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);
```

---

### Dados de teste

```sql
INSERT INTO produto (nome, categoria, preco, status_ativo, total_stock) VALUES
-- (dados omitidos por brevidade)
;
```

---

## ⚠️ IMPORTANTE: Não commitar no GitHub

* `agent01/.env`
* `mcp-database/tools.yaml`
* `venv/`
* `.adk/`

Use os arquivos `.example` como referência!
