"""
3 -  Crie um programa que leia um arquivo  informado pelo usuário, percorrendo cada linha do arquivo e a exibe na tela,
caso o arquivo não seja encontrado, mostre uma mensagem de erro.

"""

import pandas as pd
import csv

# --- PASSO 1: CRIANDO O ARQUIVO (Apenas para garantir que ele exista para o teste) ---
dados_iniciais = [
    ['Nome', 'Idade', 'Cidade'],
    ['Alice', 30, 'Belo Horizonte'],
    ['Bruno', 25, 'São Paulo'],
    ['Carla', 40, 'Rio de Janeiro']
]
with open('pessoas.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerows(dados_iniciais)
# -------------------------------------------------------------------------------------

# --- PASSO 2: CÓDIGO DA SOLUÇÃO (Leitura e Exibição) ---
print("--- Lendo com Pandas ---")

# Lê o arquivo CSV
tabela = pd.read_csv('pessoas.csv')

# Exibe na tela
print(tabela)
# --------------------------------------------------

