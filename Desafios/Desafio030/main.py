from Senha import *

def main():
    c = Credencial()
    c.senha = str(input("Digite sua senha: "))
    print(c.senha)

    c.validar('true')
    print(c.validar)

if __name__ == "__main__":
    main()