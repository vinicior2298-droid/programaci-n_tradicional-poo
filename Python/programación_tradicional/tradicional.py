def registrar_mascota (): 
    nombre = input ("Ingrese el nombre de su mascota:")
    especie = input ("Ingrese la especie a la que corresponde su mascota:")
    edad = int (input("Ingrese la edad de su mascota en números:"))
    color = input ("Ingrese el color de la mascota:")
    dueño = input ("Ingrese el nombre del dueño de la mascota:") 
    return nombre, especie, edad, color, dueño

def mostrar_mascota(nombre, especie, edad, color, dueño): 
    print ("\n-----Información de la mascota-----")
    print (f"Nombre = {nombre}")
    print (f"Especie = {especie}")
    print (f"Edad = {edad}")
    print (f"Color = {color}")
    print (f"Dueño = {dueño}")

nombre, especie, edad, color, dueño = registrar_mascota()
mostrar_mascota(nombre, especie, edad, color, dueño)