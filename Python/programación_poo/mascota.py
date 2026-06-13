class Mascota: # aqui defino la clase, que de forma análoga seria como un molde 
    def __init__(self, nombre, especie, edad, color, dueño): # __init__ permite ejecutar automáticamente cuando se crea la clase "mascota" y los parámetros como "nombre" y demás características se guardan como atributos del objeto usand self.
        self.nombre = nombre
        self.especie = especie
        self.edad = edad 
        self. color = color 
        self. dueño = dueño 

    def mostrar_información(self): # en este método imprime en la consola todos los atributos de la mascota. 
        print ("\n --- Información de la mascota ---")
        print (f"Nombre = {self.nombre}") # Se usa f-strings para mostrar los valores guardados del objeto. 
        print (f"Especie ={self.especie}")
        print (f"Edad = {self.edad}")
        print (f"Color = {self.color}")
        print (f"Dueño = {self.dueño}")

    def hacer_sonido(self): # este método depende del atributo especie 
        if self.especie.lower() == "perro": 
            print (f"{self.nombre} dice: ¡gua, gua!")
        elif self.especie.lower() == "gato":
            print (f"{self.nombre} dice: ¡miau, miau!")
        else:
            print (f"{self.nombre} hace un sonido característico de un {self.especie}.")