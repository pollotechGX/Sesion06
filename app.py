from p5 import *
from classes.clases import *

cuadrado = None
cuadrado2 = None

def setup():
    global cuadrado, cuadrado2
    size(600, 600)
   # Aqui creo ambos cuadrados y les configuro bordes colores y velocidades
    cuadrado = Cuadrado(2, "#000000", 50, 50, 10, 10, "#F98127", vel_x=4, vel_y=3)
    cuadrado2 = Cuadrado(2, "#000000", 60, 60, 100, 300, "#000000", vel_x=-3, vel_y=5)

def draw():

    background(240)
    
  # aqui dibujo los cuadros y los hago rebotar en las paredes
    cuadrado.desplazar_rebotar()
    cuadrado.dibujar()
    
    
    cuadrado2.desplazar_rebotar()
    cuadrado2.dibujar()

run()