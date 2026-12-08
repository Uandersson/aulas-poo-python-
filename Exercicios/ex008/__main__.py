from ex008 import *


def main():
    c1 = ContaBancaria(1, "Uanderson", 1452)
    c1.Depositar(500)
    c1.Sacar(100)
    c1._ContaBancaria__saldo = 0
    c1._ContaBancaria__nome = "Rebecca"

    print(c1)


if __name__ == "__main__":
    main()
