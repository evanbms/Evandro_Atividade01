"""
1- Conversor de Moeda
Crie um programa que converte um valor em reais para dólares e euros. Use os seguintes dados:

* Valor em reais: R$ 100.00
* Taxa do dólar: R$ 5.20
* Taxa do euro: R$ 6.15
O programa deve calcular e exibir os valores convertidos, arredondando para duas casas decimais.

"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

def conversor_moeda():
    valor_reais = 100.00  # R$
    taxa_dolar = 5.20     # R$ por dólar
    taxa_euro = 6.15      # R$ por euro

    valor_dolar = valor_reais / taxa_dolar
    valor_euro = valor_reais / taxa_euro

    print("Valor em Reais: R$", round(valor_reais, 2))
    print("Valor em Dólares: $", round(valor_dolar, 2))
    print("Valor em Euros: €", round(valor_euro, 2))

conversor_moeda()
