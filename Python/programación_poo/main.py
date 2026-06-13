# Main.py crea los objetos y llama a los métodos para mostrar la información y los mét
from mascota import Mascota 

# Primero se crea dos objetos de la clase mascota 
mascota_1 = Mascota ("Totti", "Perro", 12, "Blanco", "Richard")
mascota_2 = Mascota ("Misifu", "Gato", 5, "Café", "Carlos")

# Como segundo paso se muestra la información y se ejecutan los métodos 
mascota_1.mostrar_información()
mascota_1.hacer_sonido()

mascota_2.mostrar_información()
mascota_2.hacer_sonido()