from turtle import *   # Importa todas las funciones del módulo turtle (dibujos)
import colorsys        # Importa funciones para trabajar con colores (HSV a RGB)

bgcolor('black')       # Cambia el color de fondo a negro
pensize(5)             # Define el grosor de la línea del lápiz
tracer(40)             # Acelera el dibujo (actualiza cada 40 movimientos)

h = 1                  # Variable para controlar el color en formato HSV

# Bucle principal que se repite 300 veces
for i in range(300):
    
    # Convierte el color de HSV a RGB
    # h = tono (color), 1 = saturación, 1 = brillo
    c = colorsys.hsv_to_rgb(h, 1, 1)
    
    pencolor(c)        # Aplica el color actual al lápiz
    
    h += 0.009         # Incrementa el tono para cambiar el color gradualmente
    
    right(220)         # Gira la tortuga 220 grados a la derecha
    
    # Dibuja un círculo con radio negativo (invierte dirección)
    circle(-i * 0.8, 80)
    
    # Dibuja un círculo con radio positivo
    circle(i * 0.8, 80)
    
    # Dibuja otro círculo con diferente ángulo (más abierto)
    circle(i * 0.8, 90)

done()                 # Finaliza el dibujo (mantiene la ventana abierta)