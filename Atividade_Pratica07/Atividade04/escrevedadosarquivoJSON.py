"""
4 - Crie um programa que leia e escreva arquivos no formato , que salve em um dicionário com nome, idade e cidade em um arquivo JSON
e depois leia o mesmo arquivo exibindo os dados, caso o arquivo não existir ou ocorrer erro ao salvar, mostre uma mensagem de falha.

"""

import json

# --- ETAPA 1: DEFININDO OS DADOS ---
# Em Python, usamos um dicionário para representar a estrutura do JSON
dados_pessoa = {
    "nome": "Fernanda Oliveira",
    "idade": 29,
    "cidade": "Belo Horizonte",
    "estado": "MG",
    "pais": "Brasil"
    
}

nome_do_arquivo = "dados_pessoa.json"

# --- ETAPA 2: ESCREVENDO NO ARQUIVO (Salvar) ---
# 'w' = write (escrever)
# ensure_ascii=False = permite acentos (ex: 'São Paulo' não vira códigos estranhos)
# indent=4 = formata o texto para ficar bonitinho (com recuo), fácil de ler
with open(nome_do_arquivo, 'w', encoding='utf-8') as arquivo:
    json.dump(dados_pessoa, arquivo, ensure_ascii=False, indent=4)

print(f"Arquivo '{nome_do_arquivo}' foi gravado com sucesso!")


# --- ETAPA 3: LENDO O ARQUIVO (Carregar) ---
# 'r' = read (ler)
print("\n--- Lendo o arquivo JSON do disco ---")

with open(nome_do_arquivo, 'r', encoding='utf-8') as arquivo:
    conteudo_lido = json.load(arquivo)

# Exibindo o resultado
print(f"Nome: {conteudo_lido['nome']}")
print(f"Idade: {conteudo_lido['idade']}")
print(f"Cidade: {conteudo_lido['cidade']}")

# Mostrando o dicionário completo recuperado
print("\nDicionário completo:", conteudo_lido)
# --------------------------------------------------

