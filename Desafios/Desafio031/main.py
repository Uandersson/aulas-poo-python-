from Conta import *


def main():
    cc = ContaBancaria(111, "uanderson", 15_000.000, "bolaaa")

    print("Vou tentar sacar")
    cc.Sacar(1000)

    print("Vou mudar o nome")
    cc.nome = "Mairaaa"

    print(cc)


if __name__ == "__main__":
    main()
