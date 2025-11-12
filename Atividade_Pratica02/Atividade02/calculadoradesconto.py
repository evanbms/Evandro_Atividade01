"""
2- Calculadora de Desconto
Desenvolva um programa que calcula o desconto em uma loja. Use as seguintes informações:

* Nome do produto: "Camiseta"
* Preço original: R$ 50.00
* Porcentagem de desconto: 20%
O programa deve calcular o valor do desconto e o preço final, exibindo todos os detalhes.

"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

def calcular_desconto():
    nome_produto = "Camiseta"
    preco_original = 50.00  # R$
    porcentagem_desconto = 20  # %

    valor_desconto = (porcentagem_desconto / 100) * preco_original
    preco_final = preco_original - valor_desconto

    print("Produto:", nome_produto)
    print("Preço Original: R$", round(preco_original, 2))
    print("Porcentagem de Desconto:", porcentagem_desconto, "%")
    print("Valor do Desconto: R$", round(valor_desconto, 2))
    print("Preço Final: R$", round(preco_final, 2))

calcular_desconto()