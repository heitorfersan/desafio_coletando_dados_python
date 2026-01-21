# Desafio — Análise de Dados
# Autor: Heitor Ferreira / Rocketseat Python
# Importar bibliotecas
import pandas as pd

# Leitura do arquivo CSV
vendas = pd.read_csv("vendas.csv")

# Visualizando as 5 primeiras linhas
print(vendas.head())

# Verificando formato geral da base (linhas)
print(vendas.info)

# Calcular a receita total
# A receita de cada venda é dada por: quantidade x preço_unitário
# Crie uma nova coluna chamada "receita" e somar o total

vendas["receita"] = vendas["quantidade"] * vendas["preco_unitario"]
receita_total = vendas["receita"].sum()
print(f"\nReceita Total: R$ {receita_total:,.2f}")

# Filtrar vendas da categoria "Eletrônicos"
print(f"\nVendas da categoria Eletrônicos:")
eletronicos = vendas[vendas["categoria"] == "Eletrônicos"]
print(eletronicos.head())

# Produto mais vendido (em quantidade)
produto_mais_vendido = vendas.groupby("produto")["quantidade"].sum().idxmax()
print(f"\nProduto mais vendido: {produto_mais_vendido} ")

# Região com maior valor de compras
regiao_maior_valor = vendas.groupby('regiao')['receita'].sum().idxmax()
print(f'\nRegião com maior valor de compras: {regiao_maior_valor}')
