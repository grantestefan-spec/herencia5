class Figuras(object):
    def __init__(self, nombre):
        self.nombre = nombre

    def __str__(self):
        return self.nombre

    def Dibujar(self):
        print("Dibujando figura")
    
    def EstablecerColor(self):
        print("Escogiendo color")
    
    def ObtenerColor(self):
        print("Obteniendo color")