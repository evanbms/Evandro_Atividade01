"""
4- Calculadora de Consumo de Combustível
Desenvolva um programa que calcula o consumo médio de combustível de um veículo. Use os seguintes dados:

* Distância percorrida: 300 km
* Combustível gasto: 25 litros
O programa deve calcular o consumo médio (km/l) e exibir todos os dados da viagem, incluindo o resultado final arredondado para duas casas decimais.

"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

def calcular_consumo_combustivel():
    distancia_percorrida = 300  # km
    combustivel_gasto = 25       # litros
    consumo_medio = distancia_percorrida / combustivel_gasto

    print("Distância Percorrida:", distancia_percorrida, "km")
    print("Combustível Gasto:", combustivel_gasto, "litros")
    print("Consumo Médio (km/l):", round(consumo_medio, 2))

calcular_consumo_combustivel()
