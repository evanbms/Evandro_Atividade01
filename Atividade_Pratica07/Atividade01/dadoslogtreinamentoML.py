"""
1 -  Crie um programa que lê um arquivo CSV de  com a biblioteca , calcule e exiba a  e o  da coluna tempo_execucao, caso e o arquivo
não exista ou houver erro na leitura, mostre uma mensagem de erro. 

"""


import pandas as pd
import numpy as np
import os

# --- PARTE 1: CRIAR UM ARQUIVO DE EXEMPLO (Simulação) ---
# Vou criar um CSV falso para que o código funcione imediatamente.
dados_exemplo = {
    'id_modelo': ['Modelo_A', 'Modelo_B', 'Modelo_C', 'Modelo_D', 'Modelo_E'],
    'tempo_execucao_segundos': [120.5, 118.2, 340.0, 121.4, 119.8] 
    # Note que 340.0 é um outlier que vai afetar o desvio padrão
}

nome_arquivo = 'logs_treinamento.csv'
df_simulado = pd.DataFrame(dados_exemplo)
df_simulado.to_csv(nome_arquivo, index=False)

print(f"Arquivo '{nome_arquivo}' criado para teste.\n")


# --- PARTE 2: SOLUÇÃO DO PROBLEMA ---

def analisar_logs(caminho_do_arquivo):
    try:
        # 1. Ler o arquivo
        # Assumindo que é um CSV. Se for Excel, use pd.read_excel
        df = pd.read_csv(caminho_do_arquivo)
        
        # Nome da coluna que contém o tempo (ajuste conforme seu arquivo real)
        coluna_alvo = 'tempo_execucao_segundos'
        
        if coluna_alvo in df.columns:
            # 2. Calcular a Média
            media = df[coluna_alvo].mean()
            
            # 3. Calcular o Desvio Padrão
            desvio_padrao = df[coluna_alvo].std()
            
            # Exibindo resultados
            print("--- Resultados da Análise ---")
            print(f"Média de tempo de execução: {media:.2f} segundos")
            print(f"Desvio Padrão de tempo de execução: {desvio_padrao:.2f} segundos")
            
        else:
            print(f"Erro: A coluna '{coluna_alvo}' não foi encontrada no arquivo.")
            
    except FileNotFoundError:
        print(f"Erro: O arquivo '{caminho_do_arquivo}' não foi encontrado.")
    except Exception as e:
        print(f"Ocorreu um erro inesperado: {e}")

# Executando a função
analisar_logs(nome_arquivo)