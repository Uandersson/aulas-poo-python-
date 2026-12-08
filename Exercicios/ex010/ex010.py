class Avaliacao:
    def __init__(self, nome, disciplina, nota):
        self.nome = nome
        self.disciplina = disciplina
        self._nota = nota  # Atributo protegido

    def exibir(self):
        print(
            f"O {self.nome} tirou a nota {self._nota} na matéria de {self.disciplina}")

    # Criando Atributo Validavél
    # @property transforma o método em um atributo de LEITURA (getter)
    # Uso: av1.nota (sem parênteses)
    @property
    def nota(self):  # getter
        # Devolve o valor guardado no atributo protegido _nota
        return self._nota

    # @nota.setter permite ALTERAR o valor com validação (setter)
    # Roda quando fazemos: av1.nota = 9
    # O nome depois do @ deve ser igual ao do getter (nota)
    @nota.setter
    def nota(self, valor):
        # Só aceita notas entre 0 e 10
        if 0 <= valor <= 10:
            self._nota = valor  # nota válida: grava em _nota
            print("Nota alterada com sucesso!")
        else:
            # nota inválida: não altera nada, apenas avisa
            print("Não é possível registrar a nota!")
