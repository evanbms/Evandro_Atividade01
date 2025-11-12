"""
4- Calculadora de Preço Total
* Desenvolva um programa que calcula o preço total de uma compra. 
* Use as seguintes informações:

* Nome do produto: "Cadeira Infantil"
* Preço unitário: R$ 12.40
* Quantidade: 3

* O programa deve calcular o preço total e exibir todas as informações, incluindo o resultado final.

"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

def calcular_preco_total():
    nome_produto = "Cadeira Infantil"
    preco_unitario = 12.40  # R$
    quantidade = 3

    preco_total = preco_unitario * quantidade

    print("Produto:", nome_produto)
    print("Preço Unitário: R$", preco_unitario)
    print("Quantidade:", quantidade)
    print("Preço Total: R$", preco_total)

calcular_preco_total()
