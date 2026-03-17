from clases.herencia2.circulo import Circulo
from clases.herencia2.rectangulo import Rectangulo
from clases.herencia2.triangulo import Triangulo

def main():

    circulo = Circulo("Circulo", 0.5)
    circulo.Dibujar()
    circulo.EstablecerColor()
    circulo.ObtenerColor()
    
    rectangulo = Rectangulo("Rectangulo" , "5,3" , "8,9")
    rectangulo.Dibujar()
    rectangulo.ObtenerColor()
    rectangulo.EstablecerColor()
    
    triangulo = Triangulo("Triangulo", 5 , 8)
    triangulo.Dibujar()
    triangulo.ObtenerColor()
    triangulo.EstablecerColor()
    
    print(circulo)

    print(rectangulo)

    print(triangulo)

if __name__ == '__main__':
    main()