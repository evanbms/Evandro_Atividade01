"""
3- Calculadora de Volume
* Crie um programa que calcula o volume de uma caixa retangular. 
* Use as seguintes dimensões:

* Comprimento: 12 cm
* Largura: 14 cm
* Altura: 20 cm

*O programa deve calcular o volume e exibir o resultado em cm³.

"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

def calcular_volume():
    comprimento = 12  # cm
    largura = 14      # cm
    altura = 20       # cm
    volume = comprimento * largura * altura
    print("O volume da caixa retangular é:", volume, "cm³")
calcular_volume()
