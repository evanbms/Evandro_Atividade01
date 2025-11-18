"""
3 - Crie um programa que verifique se uma senha é forte. Uma senha forte deve ter pelo menos 8 caracteres e conter pelo menos um número.
O programa deve continuar pedindo senhas até que uma válida seja inserida ou o usuário digite 'sair'.
Obs: Certifique-se de validar a entrada para garantir que a senha atenda aos critérios especificados.
Obs: Use o try/except para tratar possíveis erros de entrada do usuário.    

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
        try:
            senha = input("Digite uma senha (ou 'sair' para encerrar): ")
            if senha.lower() == 'sair':
                print("Programa encerrado.")
                break
            if verificar_senha_forte(senha):
                print("Senha forte! Obrigado por usar o verificador de senhas.")
                break
            else:
                print("Senha fraca. Tente novamente.")
        except KeyboardInterrupt:
            print("\nInterrupção pelo usuário (Ctrl+C). Programa encerrado.")
            break
        except EOFError:
            print("\nEntrada finalizada (EOF). Programa encerrado.")
            break
        except Exception as e:
            print(f"Ocorreu um erro: {e}. Tente novamente.")

if __name__ == "__main__":
    main()  
    










