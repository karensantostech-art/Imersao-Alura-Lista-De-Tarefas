import os
import pandas as pd

# 1. Extração dos dados do arquivo sales.csv

df = pd.read_csv("../data/sales.csv")

print("=" * 35)
print("Diagnóstico Inicial".center(35))
print("=" * 35)
print(df.head())
# print(df.columns)
print(df.shape)
print(df.dtypes)
print("=" * 35)

# 2. Transformação dos dados

# Formatação das datas
df["data"] = pd.to_datetime(df["data"], errors="coerce")

# Formatação mês/ano
df["mes"] = df["data"].dt.to_period("M").astype(str)

# Padronização dos textos, removendo espaços extras e deixando todos minúsculos
colunas_texto = df.select_dtypes(str).columns
for col in colunas_texto:
    df[col] = df[col].str.strip()

for col in ['status', 'canal']:
    if col in df.columns:
        df[col] = df[col].str.lower()


# Remoção de linhas duplicadas
df = df.drop_duplicates()

# Criação da coluna receita que guardará o produto dos valores contidos nas colunas quantidade e preco_unitario
df["receita"] = df["quantidade"] * df["preco_unitario"]

# 3. Carregamento dos dados

os.makedirs("../data_processed", exist_ok=True)

df.to_csv("../data_processed/data_processed.csv", index=False, decimal=",", sep=";")
print("\n[Sucesso] O dado limpo foi salvo no arquivo 'data_processed/data_processed.csv'")