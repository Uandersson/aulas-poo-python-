from hashlib import sha256

class ContaBancaria:
    """
    Crie uma conta bancaria, e permita fazer saques e depósitos!
    """

    def __init__(self, ide:int, nome:str = None, saldo:float =0, chave:str = None):
        self.__nome = nome  # publico ( + )
        self._id = ide  # protegido ( # )
        self.__saldo = saldo  # privado ( - )
        if chave is None:
            chave = self.pede_senha()
        self.__hash = sha256(chave.encode('utf-8')).hexdigest()
        print(f"\nA conta {self._id} foi criada com sucesso. Saldo atual é de R${self.__saldo:.2f}")


    def pede_senha(self) -> str:
        from pwinput import pwinput

        while True:
            senha = str(pwinput("Digite sua senha: ")).strip()
            if len(senha) >= 6:
                break
        return senha


    def validar_senha(self, chave:str) -> bool:
        usuario = sha256(chave.encode('utf-8')).hexdigest()
        if usuario == self.__hash:
            return True
        else:
            return False


    def __str__(self):
        #print(f"Essa conta bancária {self._id} é do nosso cliente, {self.__nome} e seu saldo é de R${self.__saldo:,.2f}")
        return f"Estado da conta: {self.__dict__}\n"


    def Depositar(self, valor):
        valor = abs(valor)
        self.__saldo += valor
        print(f"Deposito de {valor:.2f} autorizado na conta {self.__nome}")


    def Sacar(self, valor:float, chave:str = None):
        valor = abs(valor)

        if chave is None:
            chave = self.pede_senha()

        if self.validar_senha(chave):
            if valor > self.__saldo:
                print(f"Saque NEGADO, de R$ {valor:.2f} na conta {self._id}: SALDO INSUFICIENTE")
            else:
                self.__saldo -= valor
                print(f"Saque de {valor:.2f} autorizado na conta {self.__nome}, restou {self.__saldo}")
        else:
            print("Senha não confere. Saque inválido... ")


    @property
    def nome(self):
        return self.__nome


    @nome.setter
    def nome(self,novonome:str):
        chave = self.pede_senha()

        if self.validar_senha(chave):
            if len(novonome) >= 5:
                self.__nome = novonome
        else:
            print("Senha não confere...")
