"""
3- Conversor de Temperatura
Crie um programa que converta temperaturas entre Celsius, Fahrenheit e Kelvin.
O usuário deve informar a temperatura, a unidade de origem e a unidade para qual deseja converter.
O programa deve suportar as seguintes conversões:
*Celsius para Fahrenheit: F = (C * 9/5) + 32
*Celsius para Kelvin: K = C + 273.15
*Fahrenheit para Celsius: C = (F - 32) * 5/9
*Fahrenheit para Kelvin: K = (F - 32) * 5/9 + 273.15
*Kelvin para Celsius: C = K - 273.15
*Kelvin para Fahrenheit: F = (K - 273.15) * 9/5 + 32

Obs: Certifique-se de validar a entrada para garantir que a temperatura seja um número válido.

"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

def converter_temperatura():
    temperatura = float(input("Digite a temperatura a ser convertida: "))
    unidade_origem = input("Digite a unidade de origem (C, F, K): ").upper()
    unidade_destino = input("Digite a unidade de destino (C, F, K): ").upper()

    if unidade_origem == unidade_destino:
        print("A unidade de origem e destino são iguais. A temperatura permanece:", temperatura, unidade_destino)
        return

    if unidade_origem == "C":
        if unidade_destino == "F":
            resultado = (temperatura * 9/5) + 32
        elif unidade_destino == "K":
            resultado = temperatura + 273.15
        else:
            print("Unidade de destino inválida.")
            return
    elif unidade_origem == "F":
        if unidade_destino == "C":
            resultado = (temperatura - 32) * 5/9
        elif unidade_destino == "K":
            resultado = (temperatura - 32) * 5/9 + 273.15
        else:
            print("Unidade de destino inválida.")
            return
    elif unidade_origem == "K":
        if unidade_destino == "C":
            resultado = temperatura - 273.15
        elif unidade_destino == "F":
            resultado = (temperatura - 273.15) * 9/5 + 32
        else:
            print("Unidade de destino inválida.")
            return
    else:
        print("Unidade de origem inválida.")
        return

    print(f"A temperatura convertida é: {resultado} {unidade_destino}")

converter_temperatura()



