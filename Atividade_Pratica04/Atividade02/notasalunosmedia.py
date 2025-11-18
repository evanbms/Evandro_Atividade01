"""
2 - Criar um código que registre as notas de alunos e calcular a média da turma.

"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

def calcular_media_turma():
    num_alunos = int(input("Digite o número de alunos na turma: "))
    if num_alunos <= 0:
        print("Número inválido de alunos. Por favor, insira um número positivo.")
        return

    soma_notas = 0.0

    for i in range(num_alunos):
        nota = float(input(f"Digite a nota do aluno {i + 1}: "))
        soma_notas += nota

    media = soma_notas / num_alunos
    print(f"A média da turma é: {media:.2f}")

calcular_media_turma()
