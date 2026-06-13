import pandas as pd

dados = {
"cargos": ["assistente", "axiliar", "gerente"],
"salarios": [2500, 1800, 7500]
}

dados_bi = pd.DataFrame(dados)

dados_bi.to_csv("dados_bi.csv", index=False) # cria um arquivo csv e tira o indice 

print(dados_bi)