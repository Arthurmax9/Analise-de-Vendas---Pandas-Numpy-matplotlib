import pandas as pd
import numpy as np 
from numpy import random
import matplotlib.pyplot as plt
vendas = random.randint(10,100, size= 100)
precos = random.randint(10,100, size= 100)

df_loja = pd.DataFrame ({
    'vendas' : vendas,
    'preços' : precos
    
   } )
    
df_loja['receita'] = df_loja['vendas'] * df_loja['preços']

print(f' minha receita total é R$ {df_loja['receita'].sum():.0f}')
print(f'preço medio de vendas é R$ {df_loja['vendas'].mean():.2f}')
print(f' total de vendas é {df_loja['vendas'].sum():.0f} jogos')
plt.figure(figsize=(10, 6))
plt.scatter(df_loja['vendas'], df_loja['preços'], label = 'relação entre vendas e precos',
c='red', marker = 'o')

plt.title = ('Analise de vendas vs Preços' )
plt.xlabel = ('Quantidade de itens vendidos :')
plt.ylabel = ('Preço do jogo R$ ')
plt.legend()
plt.show()

