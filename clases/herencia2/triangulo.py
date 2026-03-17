from clases.herencia1.figura import Figuras

class Triangulo(Figuras):
    
    def __init__(self, nombre, base, altura):
        super().__init__(nombre)
        self.base = base
        self.altura = altura
    
    def __str__(self):
        return super().__str__() +" "+ "Base: " + str(self.base)+ " "+ "Altura: " + " " + str(self.altura)
    
    def Dibujar(self):
        print("Dibujando triangulo")
    
    def EstablecerColor(self):
        print("Estableciendo color")
    
    def ObtenerColor(self):
        print("Obteniendo color")