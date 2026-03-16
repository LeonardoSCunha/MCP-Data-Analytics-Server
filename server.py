from mcp.server.fastmcp import FastMCP
from tools.list_tables import list_tables
from tools.analyze_sales import analyze_sales
from tools.query_database import query_database

DB_PATH = "data/analytics.db"

mcp = FastMCP("Data Analytics Server")

@mcp.tool()
def tool_list_tables() -> list[str]:
    """Lista todas as tabelas disponíveis no banco de dados."""
    return list_tables(DB_PATH)

@mcp.tool()
def tool_query_database(sql: str) -> list[dict]:
    """Executa uma query SQL de leitura e retorna os resultados."""
    return query_database(DB_PATH, sql)

@mcp.tool()
def tool_analyze_sales() -> dict:
    """Retorna análise agregada da tabela de vendas (total, contagem, média)."""
    return analyze_sales(DB_PATH)

if __name__ == "__main__":
    mcp.run()
