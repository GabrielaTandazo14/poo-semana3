(sin clases ni objetos).
"""

# Función que solicita por teclado los datos de la mascota
# y los devuelve como valores independientes.
def registrar_mascota():
    print("Ingrese los datos de la mascota:")
    nombre = input("Nombre: ")
    especie = input("Especie: ")
    edad = int(input("Edad: "))
    return nombre, especie, edad

# Función que muestra la información de la mascota de forma organizada.
def mostrar_informacion(nombre, especie, edad):
    print("\n=== Información de la mascota ===")
    print(f"Nombre  : {nombre}")
    print(f"Especie : {especie}")
    print(f"Edad    : {edad} año(s)")
    print("---------------------------------")

# Función principal: coordina el flujo del programa.
def main():
    nombre, especie, edad = registrar_mascota()
    mostrar_informacion(nombre, especie, edad)

# Punto de entrada del programa
if __name__ == "__main__":
    main()
