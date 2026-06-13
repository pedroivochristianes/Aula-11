import pandas as pd 

#from pathlib import Path # biblioteca para manipulação de arquivos 

df = pd.read_csv("ClassicDisco.csv") # código para ler o arquivo 

pd.options.display.min_rows = 10 # o minimo de linhas que o meu vscode vai imprimir
pd.options.display.max_rows = 10 # o máximo de linhas que o meu vscode vai imprimir


df["Artist"].to_csv("df.csv", index = False) # cria um arquivo csv e tira o indice (index = False) e o novo arquivo gerado tem apenas a coluna artista df["Artist"]

df[["Artist", "Track"]].to_csv("df2.csv", index = False) # quando for selecionar mais de uma coluna tem que ter 2 colchetes 

#pd.options.display.max_columns = 50 # o máximo de colunas que o meu vscode vai imprimir

#print(df.to_string()) # força a imprimir todas as linhas 

#print(df["Artist"]) # para imprimir apenas a coluna artist 

#print(df[["Artist", "Track"]]) # quando seleciona mais de uma coluna tem que deixar 2 colchetes

""" arquivo = Path("df5.csv") # verifica se o arquivo df5.csv existe existe, caso exista, exibe uma mensagem, caso não exista cria ele. 
if arquivo.exists():
    print("O arquivo df5.csv já existe. ")
else:
    df[["Artist", "Track", "Popularity"]].to_csv("df5.csv", index = False)    
     """ 


#df["Artist Populares"] = df["Artist"].where(df["Popularity"] > 50) # cria uma coluna nova obedecendo essa condicinal. 
df.drop("Artist", axis=1, inplace=True) # retira a coluna especificada do DataFrame
df.drop(0, inplace=True) # remove a linha 0 do DataFrame - o inplace = True é para que isso realmente aconteça 

print(df) #