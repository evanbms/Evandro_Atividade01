"""
1 - Crie um programa que gere senhas aleatórias com letras, números e símbolos e que o usuário também escolha o tamanho da senha
para criar senhas seguras automaticamente.

"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

import random
import string

def gerar_senha():
    print("--- Gerador de Senha Aleatória ---")
    
    # 1. Recebe a quantidade de caracteres do usuário
    # Usamos int() porque o input retorna texto por padrão
    try:
        tamanho = int(input("Digite quantos caracteres a senha deve ter: "))
    except ValueError:
        print("Erro: Por favor, digite apenas números.")
        return

    # 2. Define o "banco" de caracteres possíveis
    # string.ascii_letters = todas as letras (maiúsculas e minúsculas)
    # string.digits = números de 0 a 9
    # string.punctuation = caracteres especiais (!, @, #, $, etc.)
    opcoes = string.ascii_letters + string.digits + string.punctuation

    # 3. Gera a senha
    # O comando abaixo escolhe aleatoriamente um caractere das opções
    # e repete isso "tamanho" vezes, juntando tudo no final.
    senha = "".join(random.choice(opcoes) for _ in range(tamanho))

    # 4. Mostra o resultado
    print(f"\nSua senha gerada é: {senha}")

# Executa o programa
gerar_senha()