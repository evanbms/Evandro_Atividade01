import unicodedata
import re

import sys
sys.stdout.reconfigure(encoding='utf-8')

def verificar_palindromo(texto):
    """
    Verifica se uma palavra ou frase é um palíndromo.
    Retorna 'Sim' se for e 'Não' caso contrário.
    """
    # 1. Normalizar o texto: converte para minúsculas
    texto_limpo = texto.lower()
    
    # 2. Remover acentos (Ex: 'á' vira 'a')
    # Normaliza para NFD (separa letras de acentos) e filtra apenas caracteres não-acentuados
    texto_limpo = unicodedata.normalize('NFD', texto_limpo)
    texto_limpo = texto_limpo.encode('ascii', 'ignore').decode('utf-8')
    
    # 3. Remover espaços e pontuação usando Regex
    # Mantém apenas letras (a-z) e números (0-9)
    texto_limpo = re.sub(r'[^a-z0-9]', '', texto_limpo)
    
    # 4. Verificar se é igual de trás para frente
    # [::-1] é um atalho em Python para inverter uma string
    e_palindromo = (texto_limpo == texto_limpo[::-1])
    
    # 5. Retornar a resposta pedida
    if e_palindromo:
        return "Sim"
    else:
        return "Não"

# --- Bloco de Teste ---
if __name__ == "__main__":
    print("--- Verificador de Palíndromo ---")
    print("Digite uma palavra ou frase para verificar (ou 'sair' para encerrar).")
    
    while True:
        entrada = input("\nDigite o texto: ")
        
        if entrada.lower() == 'sair':
            break
            
        resultado = verificar_palindromo(entrada)
        print(f"É palíndromo? {resultado}")
        
        # Mostra como ficou o texto limpo para fins educativos
        # (Pode remover se não quiser ver essa parte)
        # print(f"(Texto processado: {entrada.lower()} -> ...)")