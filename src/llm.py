import os
from decimal import Decimal

import pandas as pd
import json
from dotenv import load_dotenv
from openrouter import OpenRouter

from src.metrics import (
    ticket_medio,
    taxa_cancelamento,
    pedidos_concluidos,
    receita_por_mes,
    produtos_vendidos,
    total_pedidos,
    receita_total,
    clientes_unicos,
    desempenho_por_produto
)

DEFAULT_MODE = "openrouter/free"

def build_data_context(df: pd.DataFrame) -> dict[str, object]:
    receita_mensal = receita_por_mes(df).to_dict(orient="records")
    return{
        "pedidos_concluidos": len(pedidos_concluidos(df)),
        "receita_total": float(receita_total(df)),
        "total_pedidos": total_pedidos(df),
        "produtos_vendidos": produtos_vendidos(df),
        "clientes_unicos": clientes_unicos(df),
        "ticket_medio": float(ticket_medio(df)),
        "taxa_cancelamento": taxa_cancelamento(df),
        "receita_mensal": receita_mensal,
        "desempenho_por_produto": desempenho_por_produto(df),
    }

def build_prompt(question: str, data_context: dict[str, object]) -> str:
    data = json.dumps(data_context, ensure_ascii=False, default=_json_default)
    return f"""You are a sales data assistant. Answer in Brazilian Portuguese,
    clearly and without inventing data. Use only the calculated data below.
    Always respond by providing the provided data.
    If it is not enough to answer, say that you do not know based on the provided data.
    Respond directly, but never give vague answers. 
    
    Question: {question}
    Calculated data: {data}"""


def ask_openrouter(question: str, df: pd.DataFrame) -> str:
    _ = load_dotenv()
    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        return "Defina OPENROUTER_API_KEY para conversar com o chat"
    try:
        with OpenRouter(api_key=api_key) as client:
            response = client.chat.send(
                model=os.getenv("OPENROUTER_MODEL", DEFAULT_MODE),
                messages=[
                    {
                        "role": "user",
                        "content": build_prompt(question, build_data_context(df)),
                    }
                ],
            )
            content = response.choices[0].message.content
            if isinstance(content, str):
                return content
            return "O modelo não retornou uma resposta válida. Tente Novamente :("
    except Exception as exc:
        print("Erro:", exc)
        return "Não foi possível conectar ao OpenRouter. Tente Novamente :("


def _json_default(value: object) -> object:
    if isinstance(value, Decimal):
        return str(value)
    elif isinstance(value, pd.DataFrame):
        return value.to_dict(orient="records")
    raise TypeError(f"Unsupported type: {type(value).__name__}")