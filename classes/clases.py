from p5 import *

class Borde:
    
    def __init__(self, grosor, color):
        self.grosor = grosor
        self.color = color

    def __str__(self):
        return f"Borde(grosor={self.grosor}, color='{self.color}')"

class Dimension:

    def __init__(self, width, height):
        self.width = width
        self.height = height

    def __str__(self):
        return f"Dimension(width={self.width}, height={self.height})"

class Posicion:

    def __init__(self, coord_x, coord_y):
        self.coord_x = coord_x
        self.coord_y = coord_y

    def __str__(self):
        return f"Posicion(x={self.coord_x}, y={self.coord_y})"

class Cuadrado:

    def __init__(self, borde_grosor, borde_color, width, height, x, y, relleno, vel_x=3, vel_y=3):
        self.borde = Borde(borde_grosor, borde_color)
        self.dimension = Dimension(width, height)
        self.posicion = Posicion(x, y)
        self.color_relleno = relleno
        self.vel_x = vel_x
        self.vel_y = vel_y

    def dibujar(self):

        stroke_weight(self.borde.grosor)
        stroke(self.borde.color)
        fill(self.color_relleno)
        rect(self.posicion.coord_x, self.posicion.coord_y, self.dimension.width, self.dimension.height)
    
    def desplazar_rebotar(self):

        self.posicion.coord_x += self.vel_x
        self.posicion.coord_y += self.vel_y


        if self.posicion.coord_x <= 0 or self.posicion.coord_x + self.dimension.width >= 600:
            self.vel_x *= -1  


        if self.posicion.coord_y <= 0 or self.posicion.coord_y + self.dimension.height >= 600:
            self.vel_y *= -1  

    def __str__(self):

        return (f"Cuadrado -> {self.posicion} | {self.dimension} | "
                f"{self.borde} | Relleno='{self.color_relleno}' | Velocidad=({self.vel_x}, {self.vel_y})")


if __name__ == "__main__":
    c = Cuadrado(2, "#000000", 50, 50, 10, 20, "#FFFFFF", 4, -4)
    print(c)