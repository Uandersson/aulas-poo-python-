class Diario:
    def __init__(self, senha = "aws"):
        self.__segredos = []
        self.__senha = senha.strip()

    def ler(self, senha = None):
        if self.__senha == senha:
            for i in self.__segredos:       
                print(f" - {i}")
        else:
            raise PermissionError("Senha inválida, acesso negado! ")

    def escrever(self, msg):
        if isinstance(msg, str) and len(msg) > 0:
            self.__segredos.append(msg.strip())

    @property
    def senha(self):
        raise PermissionError("Ninguém tem permissão para ver a senha! ")
    