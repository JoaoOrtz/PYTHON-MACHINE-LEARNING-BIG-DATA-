libros = {}

def menu():
    print("--------------------- Menu de libreria ---------------------")
    print("1. Registrar un Libro")
    print("2. Consultar Libro")
    print("3. Eliminar libro")
    print("4. Consultar todos los libros")
    print("5. Cantidad de total de libros")
    print("6. Precio promedio")
    print("7. Libro mas caro y mas barato")
    print("8. Salir")

def registrarLibro():
    print("--------------------- Registrar libro ---------------------")
    while True:
        # Validar titulo
        while True:
            titulo = input("\nIngrese un título (o escriba 'salir' para volver al menú): ").strip()
            if titulo.lower() == "salir":
                print("Volviendo al menú principal...\n")
                return
            if titulo == "":
                print("El título no puede estar vacío. Intente nuevamente.")
            else:
                break

        # Validar autor
        while True:
            autor = input("Ingrese un autor: ").strip()
            if autor == "":
                print("El autor no puede estar vacío. Intente nuevamente.")
            else:
                break

        # Validar año
        while True:
            try:
                anoPublicacion = int(input("Ingrese el año de publicación: "))
                if anoPublicacion <= 0:
                    print("El numero no puede ser negativo, debe ser positivo") 
                else:
                    break
            except ValueError:
                print("Debe ingresar un número válido. Intente nuevamente.")

        # Validar precio numérico
        while True:
            try:
                precio = float(input("Ingrese el precio: "))
                if precio <= 0: 
                    print("Ingrese un precio positivo")
                else: 
                    break
            except ValueError: 
                print("Debe ingresar un número válido. Intente nuevamente.")

        id_libro = len(libros) + 1
        libros[id_libro] = {
            "titulo": titulo,
            "autor": autor,
            "año": anoPublicacion,
            "precio": precio
        }

        print(f"Libro '{titulo}' registrado con ID {id_libro}.\n")

def consultarLibro():
    print("--------------------- Buscar un libro ---------------------")
    if not libros:
        print(" No hay libros registrados.\n")
        return
    try:
        buscar = input("Ingrese el titulo del libro a consultar: ")
        if buscar in libros:
            libro = libros[buscar]
            print(f"\nLibro encontrado:\n - Título: {libro['titulo']}\n - Autor: {libro['autor']}\n - Año: {libro['año']}\n - Precio: ${libro['precio']}")
            print("Volviendo al menú principal...\n")
        else:
            print(f"ID no encontrado {buscar}.\n")
            print("Volviendo al menú principal...\n")
    except ValueError:
        print(" Ingrese un número válido.\n")

def eliminarLibro():
    mostrarLibros()
    print("--------------------- Eliminar un libro ---------------------")
    if not libros:
        print(" No hay libros registrados.\n")
        return
    try: 
        id_buscar = int(input("Ingrese el ID del libro a consultar: "))
        if id_buscar in libros: 
            libro = libros[id_buscar]
            print(f"El libro {libro["titulo"]} se elimino correctamente\n")
            libros.pop(id_buscar)
        else:
            print(f"ID no encontrado {id_buscar}.\n")
            print("Volviendo al menú principal...\n")

    except ValueError:
        print(" Ingrese un número válido.\n")

def mostrarLibros():
    print("--------------------- Mostrar libros ---------------------")
    if not libros:
        print("\nNo hay libros registrados aún.\n")
        return

    print("\n=== LISTA DE LIBROS REGISTRADOS ===")
    for id_libro, datos in libros.items():
        print(f"\nID: {id_libro}")
        print(f"    Título: {datos['titulo']}")
        print(f"    Autor: {datos['autor']}")
        print(f"    Año de publicación: {datos['año']}")
        print(f"    Precio: ${datos['precio']}")
    print("\n===================================")

def cantidadTotalLibros():
    print("--------------------- Cantidad de libros ---------------------")
    print(f"Cantidad total de los libros registrados son: {len(libros)}\n")

def promedioPrecio():
    if not libros:
        print("\nNo hay libros registrados para calcular el promedio.\n")
        return

    # Sumar todos los precios
    suma_precios = sum(libro["precio"] for libro in libros.values())
    promedio = suma_precios / len(libros)

    print(f"\nEl precio promedio de los libros es: ${promedio:.2f}\n")

def libroMasCaroYBarato():
    if not libros:
        print("\n⚠️ No hay libros registrados para comparar precios.\n")
        return

    # Encontrar libro más caro y más barato
    libro_mas_caro = max(libros.items(), key=lambda x: x[1]["precio"])
    libro_mas_barato = min(libros.items(), key=lambda x: x[1]["precio"])

    print("\n=== 💸 LIBROS MÁS CARO Y MÁS BARATO ===")
    print(f"\nLibro más caro:")
    print(f"   ID: {libro_mas_caro[0]}")
    print(f"   Título: {libro_mas_caro[1]['titulo']}")
    print(f"   Autor: {libro_mas_caro[1]['autor']}")
    print(f"   Precio: ${libro_mas_caro[1]['precio']:.2f}")

    print(f"\nLibro más barato:")
    print(f"   ID: {libro_mas_barato[0]}")
    print(f"   Título: {libro_mas_barato[1]['titulo']}")
    print(f"   Autor: {libro_mas_barato[1]['autor']}")
    print(f"   Precio: ${libro_mas_barato[1]['precio']:.2f}")

    print("\n========================================\n")

while True:
    menu()
    try:
        op = int(input("Seleccione una opción: "))
        match op:
            case 1:
                registrarLibro()
            case 2:
                consultarLibro()
            case 3:
                eliminarLibro()
            case 4: 
                mostrarLibros()
            case 5:
                cantidadTotalLibros()
            case 6:
                promedioPrecio()
            case 7:
                libroMasCaroYBarato()
            case 8:
                break
            case _:
                print("Opción no válida. Intente de nuevo.")
    except ValueError:
        print("Debe ingresar un número válido.")
            
        


