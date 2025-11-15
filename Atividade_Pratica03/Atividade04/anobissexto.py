"""
4- Verificador de Ano Bissexto

Faça um programa que determine se um ano inserido pelo usuário é bissexto ou não.
Um ano é bissexto se for divisível por 4, exceto anos centenários (divisíveis por 100) que não são divisíveis por 400.
Obs: Certifique-se de validar a entrada para garantir que o ano seja um número inteiro positivo.

""" 
import sys
sys.stdout.reconfigure(encoding='utf-8')

def verificar_ano_bissexto():
    ano = int(input("Digite um ano: "))

    if ano <= 0:
        print("Ano inválido. Por favor, insira um ano válido.") 
    else:
        if (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0):
            print(f"O ano {ano} é bissexto.")
        else:
            print(f"O ano {ano} não é bissexto.")

verificar_ano_bissexto()
