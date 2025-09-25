from abc import ABC, abstractmethod

class Funcionario(ABC):
    def __init__(self, nome, salario):
        self.__nome = nome         
        self.__salario = salario    
    
    def get_nome(self):
        return self.__nome
    
    def set_nome(self, nome):
        self.__nome = nome

    def get_salario(self):
        return self.__salario
    
    def set_salario(self, salario):
        self.__salario = salario

    @abstractmethod
    def calcular_bonus(self):
        pass

class Gerente(Funcionario):
    def calcular_bonus(self):
        return self.get_salario() * 0.20

class Desenvolvedor(Funcionario):
    def calcular_bonus(self):
        return self.get_salario() * 0.10

class Estagiario(Funcionario):
    def calcular_bonus(self):
        return 500.0

def exibir_bonus(funcionarios):
    for f in funcionarios:
        print(f"Funcionário: {f.get_nome()} | Bônus: R$ {f.calcular_bonus():.2f}")

if __name__ == "__main__":
    f1 = Gerente("José", 10000)
    f2 = Desenvolvedor("Laura", 6000)
    f3 = Estagiario("Jonas", 2000)

    lista = [f1, f2, f3]
    exibir_bonus(lista)
