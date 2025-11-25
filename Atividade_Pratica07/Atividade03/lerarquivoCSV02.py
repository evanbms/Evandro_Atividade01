import csv

# --- CÓDIGO DA SOLUÇÃO ---
print("--- Lendo com biblioteca CSV padrão ---")

# Abre o arquivo em modo de leitura ('r')
with open('pessoas.csv', mode='r', encoding='utf-8') as arquivo:
    
    # Cria o objeto leitor
    leitor = csv.reader(arquivo)
    
    # Percorre cada linha do arquivo e imprime
    for linha in leitor:
        # A variável 'linha' será uma lista, ex: ['Alice', '30', 'BH']
        print(linha)
# --------------------------------------------------

