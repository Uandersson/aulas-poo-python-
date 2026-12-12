class Diario:
    def __init__(self, senha = "aws"):
        self.__segredos = []
        self.__senha = senha

    def ler(self, senha):
        if self.__senha == senha:
            for i in self.__segredos:       
                print(f" - {i}")
        else:
            raise PermissionError("Senha inválida, acesso negado!")

    def escrever(self, i):
        self.__segredos.append(i)
    