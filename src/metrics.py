from decimal import Decimal
import pandas as pd

# Funções que retornam as métricas do banco de dados

def pedidos_concluidos(df: pd.DataFrame) -> pd.DataFrame:
    return df[df['status'] == 'concluido'].copy()

def receita_total(df: pd.DataFrame) -> Decimal:
    validos = pedidos_concluidos(df)
    return Decimal(validos['receita'].sum()).quantize(Decimal("0.01"))

def total_pedidos(df: pd.DataFrame) -> int:
    return pedidos_concluidos(df)['pedido_id'].nunique()

def produtos_vendidos(df: pd.DataFrame) -> int:
    return int(pedidos_concluidos(df)['quantidade'].sum())

def clientes_unicos(df: pd.DataFrame) -> int:
    return pedidos_concluidos(df)['cliente_id'].nunique()

def ticket_medio(df: pd.DataFrame) -> Decimal:
    pedidos = total_pedidos(df)
    if pedidos == 0:
        return Decimal(0)
    return Decimal(receita_total(df) / pedidos).quantize(Decimal("0.01"))

def taxa_cancelamento(df: pd.DataFrame) -> float:
    total = df['pedido_id'].nunique()
    cancelados = df.loc[df['status'] == 'cancelado', 'pedido_id'].nunique()
    return round((cancelados / total * 100), 2) if total else 0.0

def receita_por_mes(df: pd.DataFrame) -> pd.DataFrame:
    validos = pedidos_concluidos(df)
    return validos.groupby('mes', as_index=False)[['receita']].sum().sort_values(by='mes')

def desempenho_por_produto(df: pd.DataFrame) -> pd.DataFrame:
    validos = pedidos_concluidos(df)
    return validos.groupby('produto', as_index=False)[['receita', 'quantidade']].sum().round({'receita': 2}).sort_values(by='quantidade', ascending=False)


if __name__ == '__main__':
    df = pd.read_csv('../data_processed/data_processed.csv', sep=';', decimal=',')
    print("5 primeiras linhas:\n", df.head())
    print("Pedidos concluídos: \n", pedidos_concluidos(df))
    print("Total de pedidos:", total_pedidos(df))
    print("Produtos vendidos:", produtos_vendidos(df))
    print("Clientes únicos:", clientes_unicos(df))
    print("Ticket médio:\n", ticket_medio(df))
    print("Taxa de cancelamento:\n", taxa_cancelamento(df))
    print("Receita total:\n",receita_total(df))
    print("Receita por mês:\n", receita_por_mes(df))
    print("Desempenho por produto:\n", desempenho_por_produto(df))



