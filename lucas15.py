class Gato:
    contador=0
    
    def __init__(self, nome):
        self.nome = nome
    
    @classmethod
    def criar(cls):
        cls.contador += 1
        nome = f'Gato_{cls.contador}'
        return cls(nome)

r1 = Gato.criar()
r2 = Gato.criar()
r3 = Gato.criar()
r4 = Gato.criar()
r5 = Gato.criar()

print(r1.nome)
print(r2.nome)
print(r3.nome)
print(r4.nome)
print(r5.nome)
print("Total de robôs:", Gato.contador)