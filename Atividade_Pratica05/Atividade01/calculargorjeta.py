import sys
sys.stdout.reconfigure(encoding='utf-8')

def calcular_gorjeta(valor_conta: float, porcentagem_gorjeta: float) -> float:
    """
    Calcula o valor da gorjeta a ser deixada em um restaurante.

    Parâmetros:
    valor_conta (float): O valor total da conta.
    porcentagem_gorjeta (float): A porcentagem da gorjeta (ex: 15 para 15%).

    Retorna:
    float: O valor da gorjeta calculada.
    """
    # A lógica é: (Porcentagem / 100) * Valor da Conta
    valor_gorjeta = valor_conta * (porcentagem_gorjeta / 100)
    return valor_gorjeta

# --- Bloco principal para testar a função ---
if __name__ == "__main__":
    print("--- Cálculo de Gorjeta ---")
    
    try:
        # Recebendo os dados do usuário (como se fosse o input do sistema)
        entrada_valor = float(input("Digite o valor total da conta: "))
        entrada_porcentagem = float(input("Digite a porcentagem da gorjeta (ex: 10): "))

        # Chamando a função que criamos acima
        resultado = calcular_gorjeta(entrada_valor, entrada_porcentagem)

        # Exibindo o resultado formatado com 2 casas decimais
        print(f"\nValor da conta: R$ {entrada_valor:.2f}")
        print(f"Porcentagem: {entrada_porcentagem}%")
        print(f"Valor da gorjeta: R$ {resultado:.2f}")
        
        # Extra: Mostrando o total final
        total_geral = entrada_valor + resultado
        print(f"Total a pagar: R$ {total_geral:.2f}")

    except ValueError:
        print("Erro: Por favor, digite apenas números (use ponto para decimais, ex: 100.50).")