"""
4 - Criar um código que serve para analisar números digitados pelo usuário, classificando-os como pares ou ímpares e 
contabilizando quantos de cada tipo foram inseridos.

"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

def analisar_numeros():
    contador_pares = 0
    contador_impares = 0

    while True:
        entrada = input("Digite um número inteiro (ou 'sair' para encerrar): ")
        if entrada.lower() == 'sair':
            break
        try:
            numero = int(entrada)
            if numero % 2 == 0:
                contador_pares += 1
                print(f"O número {numero} é par.")
            else:
                contador_impares += 1
                print(f"O número {numero} é ímpar.")
        except ValueError:
            print("Entrada inválida. Por favor, digite um número inteiro.")

    print(f"Total de números pares: {contador_pares}")
    print(f"Total de números ímpares: {contador_impares}")

analisar_numeros()




