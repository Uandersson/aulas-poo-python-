class Termostato:
    def __init__(self, temperatura=0):
        self.__temperatura = temperatura


    @property
    def ftemperatura(self):
        print(f"{self.__temperatura}ºC")


    @ftemperatura.setter
    def temperatura(self, valor):
        if not (valor * 2).is_integer():
            print, self.__temperatura
            raise ValueError(f"A temperatura de {valor}ºC é inválida.")
        elif valor < 16:
            self.__temperatura = 16
        elif valor > 30:
            self.__temperatura = 30
        else:
            self.__temperatura = valor


    
            
