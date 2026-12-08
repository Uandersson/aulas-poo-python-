class Termostato:
    def __init__(self, temperatura=0):
        self.__temperatura = temperatura


    @property
    def ftemperatura(self):
        return f"{self.__temperatura}ºC"


    @ftemperatura.setter
    def temperatura(self, valor):
        if valor < 16 in valor == 16 and valor > 30 in valor == 30:
            self.__temperatura = valor
            print("temperatura alterada!")
        else:
             print("Não pode alterar o valor da temperatura")
        