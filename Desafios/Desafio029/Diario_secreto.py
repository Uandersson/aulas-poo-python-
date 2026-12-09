class Diario:
    def __init__(self, senha):
        self.__segredos = []
        self.__senha = senha

    def ler(self):
        print(f"{self.__senha}")

    def escrever(self, msg):
        for msg in self.__segredos:
            self.__segredos.append(msg)
            return msg