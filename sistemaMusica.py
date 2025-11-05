class Nodo:
    def __init__(self, tipo, nombre):
        self.tipo = tipo      
        self.nombre = nombre
        self.hijos = []       

    def agregar_hijo(self, hijo):
        self.hijos.append(hijo)

    def __str__(self):
        return f"{self.tipo}: {self.nombre}"


class Cancion:
    def __init__(self, nombre, letra):
        self.nombre = nombre
        self.letra = letra

    def __str__(self):
        return f"Canción: {self.nombre}"


# ===============================
# FUNCIONES DEL SISTEMA
# ===============================

def mostrar_arbol(nodo, nivel=0):
    print("  " * nivel + str(nodo))
    for hijo in nodo.hijos:
        if isinstance(hijo, Cancion):
            print("  " * (nivel + 1) + f"- {hijo.nombre}")
        else:
            mostrar_arbol(hijo, nivel + 1)


def buscar_genero(raiz, nombre_genero):
    for genero in raiz.hijos:
        if genero.nombre.lower() == nombre_genero.lower():
            return genero
    return None


def buscar_artista(raiz, nombre_artista):
    for genero in raiz.hijos:
        for artista in genero.hijos:
            if artista.nombre.lower() == nombre_artista.lower():
                return artista
    return None


def buscar_cancion(raiz, nombre_cancion):
    for genero in raiz.hijos:
        for artista in genero.hijos:
            for cancion in artista.hijos:
                if cancion.nombre.lower() == nombre_cancion.lower():
                    return cancion
    return None


# ===============================
# MENÚ PRINCIPAL
# ===============================

def menu():
    raiz = Nodo("Raíz", "Biblioteca de Música")

    while True:
        print("\n*** SISTEMA DE MÚSICA ***")
        print("1. Mostrar árbol completo")
        print("2. Agregar género")
        print("3. Agregar artista")
        print("4. Agregar canción")
        print("5. Buscar canciones por género")
        print("6. Buscar canciones por artista")
        print("7. Mostrar letra de una canción")
        print("8. Editar letra de una canción")
        print("9. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            mostrar_arbol(raiz)

        elif opcion == "2":
            nombre = input("Ingrese el nombre del género: ")
            genero = Nodo("Género", nombre)
            raiz.agregar_hijo(genero)
            print(f"Género '{nombre}' agregado correctamente.")

        elif opcion == "3":
            nombre_genero = input("Ingrese el nombre del género donde agregar el artista: ")
            genero = buscar_genero(raiz, nombre_genero)
            if genero:
                nombre_artista = input("Ingrese el nombre del artista: ")
                artista = Nodo("Artista", nombre_artista)
                genero.agregar_hijo(artista)
                print(f"Artista '{nombre_artista}' agregado al género '{nombre_genero}'.")
            else:
                print("Género no encontrado.")

        elif opcion == "4":
            nombre_artista = input("Ingrese el nombre del artista donde agregar la canción: ")
            artista = buscar_artista(raiz, nombre_artista)
            if artista:
                nombre_cancion = input("Ingrese el nombre de la canción: ")
                letra = input("Ingrese la letra de la canción: ")
                cancion = Cancion(nombre_cancion, letra)
                artista.agregar_hijo(cancion)
                print(f"Canción '{nombre_cancion}' agregada al artista '{nombre_artista}'.")
            else:
                print("Artista no encontrado.")

        elif opcion == "5":
            nombre_genero = input("Ingrese el nombre del género: ")
            genero = buscar_genero(raiz, nombre_genero)
            if genero:
                print(f"\nCanciones del género '{nombre_genero}':")
                for artista in genero.hijos:
                    for cancion in artista.hijos:
                        print(f"- {cancion.nombre} (Artista: {artista.nombre})")
            else:
                print("Género no encontrado.")

        elif opcion == "6":
            nombre_artista = input("Ingrese el nombre del artista: ")
            artista = buscar_artista(raiz, nombre_artista)
            if artista:
                print(f"\nCanciones del artista '{nombre_artista}':")
                for cancion in artista.hijos:
                    print(f"- {cancion.nombre}")
            else:
                print("Artista no encontrado.")

        elif opcion == "7":
            nombre_cancion = input("Ingrese el nombre de la canción: ")
            cancion = buscar_cancion(raiz, nombre_cancion)
            if cancion:
                print(f"\nLetra de '{cancion.nombre}':\n{cancion.letra}")
            else:
                print("Canción no encontrada.")

        elif opcion == "8":
            nombre_cancion = input("Ingrese el nombre de la canción a editar: ")
            cancion = buscar_cancion(raiz, nombre_cancion)
            if cancion:
                nueva_letra = input("Ingrese la nueva letra: ")
                cancion.letra = nueva_letra
                print("Letra actualizada correctamente.")
            else:
                print("Canción no encontrada.")

        elif opcion == "9":
            print("Saliendo del sistema... ¡Hasta luego!")
            break

        else:
            print("Opción inválida. Intente de nuevo.")


if __name__ == "__main__":
    menu()
