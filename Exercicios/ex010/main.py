from ex010 import *

def main():
    av1 = Avaliacao("Pedro", "História", 8.5)
    av1.valor_nota = 6
    av1.exibir()
    print(av1.__dict__)
if __name__ == "__main__":
    main()