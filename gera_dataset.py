import random
from datetime import datetime, timedelta
from pathlib import Path
import pandas as pd
import names

pasta_datasets = Path(__file__).parent / "datasets"
pasta_datasets.mkdir(parents=True, exist_ok=True)

LOJAS = [
    {"estado": "SP", "cidade": "São Paulo",
     "vendedores":["Ana Oliveira", "Lucas Pereira"]},
     {"estado": "MG", "cidade": "Belo Horizonte",
     "vendedores":["Carlos Silva ", "Fernanda Costa"]},
     {"estado": "RJ", "cidade": "Rio de Janeiro",
     "vendedores":["Juliana Almeida", "Pedro Souza"]},
     {"estado": "RS", "cidade": "Porto Alegre",
     "vendedores":["Mariana Gomes", "Roberto Ferreira"]},
     {"estado": "SC", "cidade": "Florianópolis",
     "vendedores":["Gabriela Santos", "Tiago Lima"]}
]


PRODUTOS = [
    {"nome": "Smarthphone Samsung Galaxy", "id": 0, "preco":2500},
    {"nome": "Notebook Dell Insprion", "id": 1, "preco":4500},
    {"nome": "Tablet Apple Ipade", "id": 2, "preco":3000},
    {"nome": "Smartwatch", "id": 3, "preco":1200},
    {"nome": "Fone de Ouvido Sony", "id": 4, "preco":600},
]

FORMA_PGTO = [
    {"Cartão de crédrito", "boleto", "pix","dinheiro"}
]

GENERO_CLIENTE = ["male","famele"]

compras = []

for _ in range(2000):
    loja = random.choice(LOJAS)
    vendedor = random.choice(["vendedores"])
    produto = random.choice(PRODUTOS)
    hora_compra = datetime.now() -timedelta(
        days=random.randint(1,365),
        hours=random.randint(-5,5), #pq?
        minutes=random.randint(-30,30)
    )
    genero_cliente = random.choice(GENERO_CLIENTE)
    nome_cliente = names.get_full_name(genero_cliente)
    forma_pgto = random.choice(FORMA_PGTO)

    compras.append ({
        "data": hora_compra,
        "id_compra": 0,
        "loja":loja["cidade"],
        "vendedor": vendedor,
        "produto": produto["nome"],
        "cliente_nome": nome_cliente,
        "cliente_genero": genero_cliente.replace("female","feminino").replace("male", "masculino"),
        "forma_pagamento": forma_pgto
    })

df_compras = pd.DataFrame(compras).set_index("data").sort_index()
df_compras["id_compra"] = [i for i in range(len(df_compras))]

df_lojas = pd.DataFrame(LOJAS)
df_produtos = pd.DataFrame(PRODUTOS)

print(df_lojas)
print(df_produtos)
print(df_compras)

#EXPORTANDO DATAFREMES

df_compras.to_csv(pasta_datasets / "compras.csv", decimal=", ", sep=";")
df_lojas.to_csv(pasta_datasets / "lojas.csv", decimal=", ", sep=";")
df_produtos.to_csv(pasta_datasets / "produtos.csv", decimal=", ", sep=";")

#TEM QUE INSTALAR A BIBLIOTECA openpyxl PARA EXPORTAR EM XLSX
df_compras.to_excel(pasta_datasets / "compras.xlsx")
df_lojas.to_excel(pasta_datasets / "lojas.xlsx")
df_produtos.to_excel(pasta_datasets / "produtos.xlsx")