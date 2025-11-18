"""
3 - Crie um programa que verifique se uma senha é forte. Uma senha forte deve ter pelo menos 8 caracteres e conter pelo menos um número.
O programa deve continuar pedindo senhas até que uma válida seja inserida ou o usuário digite 'sair'.

"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

def verificar_senha_forte(senha):
    if len(senha) < 8:
        return False
    if not any(char.isdigit() for char in senha):
        return False
    return True
def main():
    while True:
        senha = input("Digite uma senha (ou 'sair' para encerrar): ")
        if senha.lower() == 'sair':
            print("Programa encerrado.")
            break
        if verificar_senha_forte(senha):
            print("Senha forte! Obrigado por usar o verificador de senhas.")
            break
        else:
            print("Senha fraca. Tente novamente.")

if __name__ == "__main__":
    main()  
    

