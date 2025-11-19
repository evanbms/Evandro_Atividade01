"""
3 - Crie um programa que consulte informações de um  na API , retorne logradouro, bairro, cidade e estado do CEP digitado, 
caso o CEP não existir ou houver erro na requisição, mostre uma mensagem de falha.

"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

import requests

def consultar_cep(cep):
    """
    Consulta informações de um CEP na API ViaCEP.

    Parâmetros:
    cep (str): O CEP a ser consultado.

    Retorna:
    dict: Um dicionário com as informações do CEP ou None em caso de erro.
    """
    url = f"https://viacep.com.br/ws/{cep}/json/"

    try:
        resposta = requests.get(url)
        resposta.raise_for_status()  # Levanta um erro para códigos de status HTTP ruins

        dados = resposta.json()

        if "erro" in dados:
            print("Erro: CEP não encontrado.")
            return None

        return {
            "logradouro": dados.get("logradouro", ""),
            "bairro": dados.get("bairro", ""),
            "cidade": dados.get("localidade", ""),
            "estado": dados.get("uf", "")
        }

    except requests.RequestException:
        print("Erro: Falha na conexão com a API. Por favor, tente novamente mais tarde.")
        return None

# Exemplo de uso
if __name__ == "__main__":
    print("--- Consulta de CEP ---")
    cep_input = input("Digite o CEP (somente números): ")

    info_cep = consultar_cep(cep_input)
    if info_cep:
        print(f"Logradouro: {info_cep['logradouro']}")
        print(f"Bairro: {info_cep['bairro']}")
        print(f"Cidade: {info_cep['cidade']}")
        print(f"Estado: {info_cep['estado']}")
        print(f"CEP: {cep_input}")

        