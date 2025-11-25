"""
2 - Crie um programa que cria um arquivo  com nome, idade e cidade de algumas pessoas, que este programa escreva os dados em formato
tabular e salva no arquivo escolhido pelo usuário, caso ocorra um erro ao salvar, mostre uma mensagem de falha. 

"""

import csv

# 1. Definindo os dados que vamos escrever
# Uma lista onde cada item é uma lista com [Nome, Idade, Cidade]
dados_pessoas = [
    ['Ana Silva', 28, 'São Paulo'],
    ['Carlos Souza', 35, 'Rio de Janeiro'],
    ['Beatriz Ramos', 22, 'Belo Horizonte'],
    ['João Pedro', 40, 'Curitiba']
]

# Nome do arquivo que será criado
nome_arquivo = 'pessoas.csv'

# 2. Criando e escrevendo no arquivo
# mode='w' significa 'write' (escrever)
# newline='' é importante no Windows para não pular linhas extras
# encoding='utf-8' garante que acentos funcionem corretamente
with open(nome_arquivo, mode='w', newline='', encoding='utf-8') as arquivo:
    escritor = csv.writer(arquivo)
    
    # Escrevendo o cabeçalho (exigido na imagem: Nome, Idade, Cidade)
    escritor.writerow(['Nome', 'Idade', 'Cidade'])
    
    # Escrevendo as linhas de dados
    escritor.writerows(dados_pessoas)

print(f"O arquivo '{nome_arquivo}' foi criado com sucesso!")

# --- (Opcional) Lendo o arquivo para conferir se deu certo ---
print("\n--- Conteúdo do arquivo criado: ---")
with open(nome_arquivo, mode='r', encoding='utf-8') as f:
    print(f.read())