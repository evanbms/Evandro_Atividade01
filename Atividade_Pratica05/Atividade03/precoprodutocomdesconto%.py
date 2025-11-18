"""
3 - Crie um programa que serve para calcular o preço final de um produto após aplicar um desconto percentual.
a - Cálculo de desconto: Calcula o valor do desconto baseado em uma porcentagem.
b - Preço final: Determina o novo preço após o desconto.
c - Formatação: Arredonda o resultado para 2 casas decimais (centavos).
d - Interação com usuário: Pede os valores necessários e mostra o resultado formatado.

"""
import sys
sys.stdout.reconfigure(encoding='utf-8')
def calcular_preco_com_desconto(preco_original: float, percentual_desconto: float) -> float:
    """
    Calcula o preço final de um produto após aplicar um desconto percentual.

    Parâmetros:
    preco_original (float): O preço original do produto.
    percentual_desconto (float): A porcentagem de desconto a ser aplicada (ex: 20 para 20%).

    Retorna:
    float: O preço final após o desconto, arredondado para 2 casas decimais.
    """
    # Calcula o valor do desconto
    valor_desconto = preco_original * (percentual_desconto / 100)
    
    # Calcula o preço final após o desconto
    preco_final = preco_original - valor_desconto
    
    # Arredonda para 2 casas decimais
    preco_final = round(preco_final, 2)
    
    return preco_final
# --- Bloco principal para testar a função ---
if __name__ == "__main__":
    print("--- Cálculo de Preço com Desconto ---")
    try:
        # Recebendo os dados do usuário
        entrada_preco = float(input("Digite o preço original do produto: R$ "))
        entrada_desconto = float(input("Digite a porcentagem de desconto (ex: 15 para 15%): "))

        # Chamando a função que criamos acima
        resultado = calcular_preco_com_desconto(entrada_preco, entrada_desconto)

        # Exibindo o resultado formatado com 2 casas decimais
        print(f"\nPreço original: R$ {entrada_preco:.2f}")
        print(f"Desconto: {entrada_desconto}%")
        print(f"Preço final com desconto: R$ {resultado:.2f}")

    except ValueError:
        print("Erro: Por favor, digite apenas números (use ponto para decimais, ex: 100.50).")

    
