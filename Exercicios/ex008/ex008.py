class ContaBancaria:
    """
    Crie uma conta bancaria, e permita fazer saques e depósitos!
    """

    def __init__(self, ide, nome, saldo=0):
        self.__nome = nome  # publico ( + )
        self._id = ide  # protegido ( # )
        self.__saldo = saldo  # privado ( - )
        print(
            f"\nA conta {self._id} foi criada com sucesso. Saldo atual é de {self.__saldo:.2f}")

    def __str__(self):
        # print(f"Essa conta bancária {self.id} é do nosso cliente, {self.nome} e seu saldo é de R${self.saldo:,.2f}")
        return f"Estado da conta: {self.__dict__}\n"

    def Depositar(self, valor):
        valor = abs(valor)
        self.__saldo += valor
        print(f"Deposito de {valor:.2f} autorizado na conta {self.__nome}")

    def Sacar(self, valor):
        valor = abs(valor)
        if valor > self.__saldo:
            print(
                f"Saque NEGADO, de R$ {valor:.2f} na conta {self._id}: SALDO INSUFICIENTE")
        else:
            self.__saldo -= valor
            print(f"Saque de {valor:.2f} autorizado na conta {self.__nome}")
