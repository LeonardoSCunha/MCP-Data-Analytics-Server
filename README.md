# MCP Data Analytics Server

Servidor MCP (Model Context Protocol) que expõe ferramentas de análise de dados para o Claude.

## Requisitos

- Python 3.12+
- [uv](https://astral.sh/uv)

## Instalação

```bash
git clone https://github.com/seu-usuario/MCP-Data-Analytics-Server.git
cd MCP-Data-Analytics-Server
uv sync
```

## Ferramentas disponíveis

| Tool | Descrição |
|------|-----------|
| `tool_list_tables` | Lista todas as tabelas do banco de dados |
| `tool_query_database` | Executa uma query SQL de leitura |
| `tool_analyze_sales` | Retorna total, contagem e média da tabela de vendas |

## Conectar ao Claude Desktop

Adicione em `~/.config/claude/claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "data-analytics": {
      "command": "uv",
      "args": ["run", "python3", "server.py"],
      "cwd": "/caminho/para/MCP-Data-Analytics-Server"
    }
  }
}
```

Reinicie o Claude Desktop. As tools estarão disponíveis automaticamente.

## Estrutura

```
MCP-Data-Analytics-Server/
├── server.py
├── data/
│   └── analytics.db
└── tools/
    ├── list_tables.py
    ├── query_database.py
    └── analyze_sales.py
```
