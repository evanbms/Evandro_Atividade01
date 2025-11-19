"""
2 -   Crie um programa que  acesse a API  para buscar um usuário fictício aleatório. exibindo o nome, e-mail e país desse usuário,
caso houver erro na conexão, mostre uma mensagem de falha.

"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

import requests
def buscar_usuario_aleatorio():
    """
    Busca um usuário aleatório na API Random User e exibe seu nome, e-mail e país.
    Em caso de erro na conexão, exibe uma mensagem de falha.
    """
    url = "https://randomuser.me/api/"

    try:
        resposta = requests.get(url)
        resposta.raise_for_status()  # Levanta um erro para códigos de status HTTP ruins

        dados = resposta.json()
        usuario = dados['results'][0]

        nome = f"{usuario['name']['first']} {usuario['name']['last']}"
        email = usuario['email']
        pais = usuario['location']['country']

        print("--- Usuário Aleatório ---")
        print(f"Nome: {nome}")
        print(f"E-mail: {email}")
        print(f"País: {pais}")

    except requests.RequestException:
        print("Erro: Falha na conexão com a API. Por favor, tente novamente mais tarde.")

# Executa o programa
buscar_usuario_aleatorio()
buscar_usuario_aleatorio()
buscar_usuario_aleatorio()
buscar_usuario_aleatorio()
buscar_usuario_aleatorio()
buscar_usuario_aleatorio()  