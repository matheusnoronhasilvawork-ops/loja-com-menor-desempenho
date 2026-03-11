import pandas as pd
import matplotlib.pyplot as plt

# URLs
url1 = "https://raw.githubusercontent.com/alura-es-cursos/challenge1-data-science/refs/heads/main/base-de-dados-challenge-1/loja_1.csv"
url2 = "https://raw.githubusercontent.com/alura-es-cursos/challenge1-data-science/refs/heads/main/base-de-dados-challenge-1/loja_2.csv"
url3 = "https://raw.githubusercontent.com/alura-es-cursos/challenge1-data-science/refs/heads/main/base-de-dados-challenge-1/loja_3.csv"
url4 = "https://raw.githubusercontent.com/alura-es-cursos/challenge1-data-science/refs/heads/main/base-de-dados-challenge-1/loja_4.csv"

# Ler dados
loja1 = pd.read_csv(url1)
loja2 = pd.read_csv(url2)
loja3 = pd.read_csv(url3)
loja4 = pd.read_csv(url4)

# Agrupar lojas
lojas = {
    "Loja 1": loja1,
    "Loja 2": loja2,
    "Loja 3": loja3,
    "Loja 4": loja4
}

# ---------------------------
# MÉTRICAS
# ---------------------------

faturamento = {}
avaliacoes = {}
frete_medio = {}

for nome, dados in lojas.items():
    faturamento[nome] = dados["Preço"].sum()
    avaliacoes[nome] = dados["Avaliação da compra"].mean()
    frete_medio[nome] = dados["Frete"].mean()

print("\nFaturamento por loja:")
print(faturamento)

print("\nAvaliação média por loja:")
print(avaliacoes)

print("\nFrete médio por loja:")
print(frete_medio)

# ---------------------------
# CATEGORIAS MAIS POPULARES
# ---------------------------

print("\nCategorias mais populares:\n")

for nome, dados in lojas.items():
    categoria = dados["Categoria do Produto"].value_counts().idxmax()
    quantidade = dados["Categoria do Produto"].value_counts().max()

    print(f"{nome}: {categoria} ({quantidade} vendas)")

# ---------------------------
# PRODUTOS MAIS E MENOS VENDIDOS
# ---------------------------

print("\nProdutos mais e menos vendidos:\n")

for nome, dados in lojas.items():

    mais_vendido = dados["Produto"].value_counts().idxmax()
    menos_vendido = dados["Produto"].value_counts().idxmin()

    print(f"{nome}")
    print(f"Mais vendido: {mais_vendido}")
    print(f"Menos vendido: {menos_vendido}\n")

# ---------------------------
# GRÁFICO 1 - FATURAMENTO
# ---------------------------

plt.figure()

plt.bar(faturamento.keys(), faturamento.values())

plt.title("Faturamento por Loja")
plt.xlabel("Lojas")
plt.ylabel("Faturamento")

plt.savefig("grafico_faturamento.png")  # salva o gráfico
plt.show()


# ---------------------------
# GRÁFICO 2 - AVALIAÇÕES
# ---------------------------

plt.figure()

plt.bar(avaliacoes.keys(), avaliacoes.values())

plt.title("Avaliação Média por Loja")
plt.xlabel("Lojas")
plt.ylabel("Avaliação")

plt.savefig("grafico_avaliacoes.png")  # salva o gráfico
plt.show()


# ---------------------------
# GRÁFICO 3 - CATEGORIAS
# ---------------------------

categorias = loja1["Categoria do Produto"].value_counts()

plt.figure()

plt.pie(
    categorias.values,
    labels=categorias.index,
    autopct='%1.1f%%'
)

plt.title("Distribuição de Categorias - Loja 1")

plt.savefig("grafico_categorias.png")  # salva o gráfico
plt.show()

# ---------------------------
# ANÁLISE FINAL
# ---------------------------

print("\nResumo da análise:\n")

pior_faturamento = min(faturamento, key=faturamento.get)
pior_avaliacao = min(avaliacoes, key=avaliacoes.get)
maior_frete = max(frete_medio, key=frete_medio.get)

print("Loja com menor faturamento:", pior_faturamento)
print("Loja com pior avaliação:", pior_avaliacao)
print("Loja com frete mais caro:", maior_frete)

print("\nRecomendação:")

print(
    f"A loja com menor desempenho geral é {pior_faturamento}. "
    "Portanto, recomenda-se que o Sr. João considere vender essa loja "
    "para investir em um novo negócio."
)