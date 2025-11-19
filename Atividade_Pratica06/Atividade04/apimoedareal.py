"""
4 - Crie um programa que realize consultas em relação ao Real (BRL) usando uma API, mostre valor atual, máxima, mínima
e data/hora da última atualização, caso a moeda não existir ou houver erro na requisição, retorne uma mensagem de erro.

"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

import requests

def consultar_cambio():
    print("--- Consulta de Câmbio (em BRL) ---")
    moeda = input("Digite a sigla da moeda (ex: USD, EUR, BTC): ").upper()
    
    # Montamos a URL para converter a moeda escolhida para Real (BRL)
    url = f"https://economia.awesomeapi.com.br/last/{moeda}-BRL"
    
    try:
        response = requests.get(url)
        
        if response.status_code == 200:
            # A API retorna um JSON assim: {"USDBRL": {"bid": "...", "high": "..."}}
            # Como a chave "USDBRL" muda dependendo da moeda, usamos .values()
            # para pegar os dados sem precisar saber o nome exato da chave.
            dados = list(response.json().values())[0]
            
            # Extraindo as informações
            nome_moeda = dados['name']
            valor_atual = float(dados['bid'])
            maxima = float(dados['high'])
            minima = float(dados['low'])
            data = dados['create_date']
            
            # Exibindo formatado
            print(f"\n--- Cotação: {nome_moeda} ---")
            print(f"Valor Atual:      R$ {valor_atual:.2f}")
            print(f"Máxima do dia:    R$ {maxima:.2f}")
            print(f"Mínima do dia:    R$ {minima:.2f}")
            print(f"Data atualização: {data}")
            
        elif response.status_code == 404:
            print(f"\nErro: A moeda '{moeda}' não foi encontrada ou não existe par com Real.")
            
        else:
            print(f"\nErro na requisição. Código de status: {response.status_code}")
            
    except requests.exceptions.RequestException as e:
        # Captura erros de conexão (sem internet, DNS, etc)
        print(f"\nErro de conexão: {e}")

# Executa o programa
consultar_cambio()
consultar_cambio()
consultar_cambio()
