class Avaliacao:
    def __init__(self, nome, disciplina, nota):
        self.nome = nome
        self.disciplina = disciplina
        self._nota = nota #Atributo protegido 

    def exibir(self):
          print(f"O {self.nome} tirou a nota {self._nota} na matéria de {self.disciplina}")

    #Métodos Acessores
    def get_nota(self):
        return self._nota

    def set_nota(self, valor):
        if 0 <= valor <= 10:
            self._nota = valor
            print("Nota alterada com sucesso!")
        else: 
            print("Não é possível registrar a nota!")

            