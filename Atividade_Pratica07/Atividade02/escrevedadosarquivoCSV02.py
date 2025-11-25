import pandas as pd

# Criando um dicionário com os dados
dados = {
    'Nome': ['Ana Silva', 'Carlos Souza', 'Beatriz Ramos'],
    'Idade': [28, 35, 22],
    'Cidade': ['São Paulo', 'Rio de Janeiro', 'Belo Horizonte']
}

# Transformando em DataFrame
df = pd.DataFrame(dados)

# Salvando em CSV
# index=False evita que o pandas crie uma coluna extra com 0, 1, 2...
df.to_csv('pessoas_pandas.csv', index=False, encoding='utf-8')

print("Arquivo gerado com Pandas!")