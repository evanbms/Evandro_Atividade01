"""
Crie um programa que calcule a quantos dias um individuo está vivo de acordo com a data do dia.
Obs: faça um try e except para garantir que a data foi digitada corretamente.

"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from datetime import datetime
def calcular_dias_vivo(data_nascimento: str) -> int:
    """
    Calcula a quantidade de dias que um indivíduo está vivo com base na data de nascimento fornecida.

    Parâmetros:
    data_nascimento (str): A data de nascimento no formato 'DD/MM/AAAA'.

    Retorna:
    int: A quantidade de dias vividos.
    """
    try:
        # Converte a string de data para um objeto datetime
        nascimento = datetime.strptime(data_nascimento, '%d/%m/%Y')
        
        # Obtém a data atual
        hoje = datetime.now()
        
        # Calcula a diferença em dias
        dias_vivo = (hoje - nascimento).days
        
        return dias_vivo
    except ValueError:
        print("Erro: Data inválida. Por favor, use o formato DD/MM/AAAA.")
        return -1
# --- Bloco principal para testar a função ---
if __name__ == "__main__":
    print("--- Cálculo de Dias Vividos ---")
    entrada_data = input("Digite sua data de nascimento (DD/MM/AAAA): ")
    dias_vividos = calcular_dias_vivo(entrada_data)
    if dias_vividos != -1:
        print(f"Você está vivo há {dias_vividos} dias.")


        


