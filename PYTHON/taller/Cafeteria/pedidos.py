ventas = []
numeroPedido = 0

def validacion():
    def validacionNombre(data):
        while True: 
            try: 
                if data == "" or any(char.isdigit() for char in data):
                    print("El nombre no puede estar vacio ni debe tener valores numericos")
                    data = str(input("Ingrese nuevamente el nombre del cliente: ").lower().strip())
                    continue
                else:
                    return data
            except ValueError:
                print("Ocurrio un error en el nombre")
                data = str(input("Ingrese nuevamente el nombre del cliente: ").lower().strip())

    def validacionOpcion(data):
        while True: 
            try: 
                if data == "" or not data.isdigit():
                    print("No puede estar vacia la opcion o no puede tener letras")
                    data = input("Ingrese nuevamente la opcion: ")
                    continue

                data = int(data)
                if data < 1 or data > 5: 
                    print("Ingrese una opción válida (1 a 5).")
                    data = input("Ingrese nuevamente la opcion: ")
                    continue
                else: 
                    return data
            except ValueError: 
                print("Ocurrio un error en la opcion")
                data = input("Ingrese nuevamente la opcion: ")

    def validacionCantidad(data): 
        while True: 
            try: 
                if data == "" or not data.isdigit():
                    print("No puede estar vacia la cantidad o no puede tener letras")
                    data = input("Ingrese nuevamente la cantidad: ")
                    continue

                data= int(data)
                if data <= 0: 
                    print("La cantidad no puede ser un numero negativo")
                    data = input("Ingrese nuevamente la cantidad: ")
                    continue
                else: 
                    return data
            except ValueError: 
                print("Ocurrio un error en la cantidad")
                data = input("Ingrese nuevamente la cantidad: ")


    return validacionNombre, validacionOpcion, validacionCantidad

def registroVentas():
    global numeroPedido
    validacionNombre, validacionOpcion, validacionCantidad = validacion()
    productos_pedido = []
    total = 0

    nombre = validacionNombre(str(input("Ingrese el nombre del cliente: ")).lower().strip())

    while True:
        print("1. Papitas $3500" \
        "\n2. Helado $1500" \
        "\n3. Agua $2300" \
        "\n4. Empanada $3400" \
        "\n5. Salir")
        op = validacionOpcion(input("Ingrese la opcion: ").strip())
        match op: 
            case 1: 
                producto = "Papitas"
                valor = 3500
            case 2: 
                producto = "Helado"
                valor = 1500
            case 3: 
                producto = "Agua"
                valor = 2300
            case 4: 
                producto = "Empanada"
                valor = 3400
            case 5: 
                break
            
        cantidad = validacionCantidad(input(f"Ingrese una cantidad del producto {producto}: ").strip())

        subtotal = valor * cantidad
        total += subtotal
        productos_pedido.append((producto, cantidad, valor, subtotal))
        print(f"{cantidad} {producto}(s) agregadas. Subtotal actual: ${total}")

    numeroPedido += 1
    print("\n=== RESUMEN DEL PEDIDO ===")
    print(f"Pedido N°: {numeroPedido}")
    print(f"Cliente: {nombre.capitalize()}")
    print("Productos:")

    for producto, cantidad, valor, subtotal in productos_pedido:
        print(f" - {producto}: {cantidad} x ${valor} = ${subtotal}")

    print(f"Total a pagar: ${total}")
    print("===========================\n")

    while True:
        confirmar = input("¿Desea CONFIRMAR el pedido (s/n)? ").lower().strip()
        if confirmar == "s":
            ventas.append({
                "numeroPedido": numeroPedido,
                "cliente": nombre,
                "productos": productos_pedido,
                "total": total
            })
            print(f"Pedido #{numeroPedido} guardado exitosamente.\n")
            break
        elif confirmar == "n":
            print(f"Pedido #{numeroPedido} cancelado. No se guardó.\n")
            break
        else:
            print("Opción inválida. Ingrese 's' para confirmar o 'n' para cancelar.")

def consultarPedido():
    if not ventas:
        print("No hay pedidos registrados")
        return
    
    try: 
        numeroPedido = int(input("Ingrese el numero del pedido: ").strip())
        for pedidos in ventas:
            if pedidos["numeroPedido"] == numeroPedido:
                print("\n=== PEDIDO ENCONTRADO ===")
                print(f"Pedido N°: {pedidos['numeroPedido']}")
                print(f"Cliente: {pedidos['cliente'].capitalize()}")
                print("Productos:")
                for producto, cantidad, valor, subtotal in pedidos["productos"]:
                    print(f" - {producto}: {cantidad} x ${valor} = ${subtotal}")
                print(f"Total pagado: ${pedidos['total']}")
                print("==========================\n")
                break
        else:
            print(f"No se encontró un pedido con el numero {numeroPedido}")
    except ValueError:
        print("Ocurrio un error")

def mostrarPedidos():
    if not ventas:
        print("No hay pedidos registrados")
        return
    
    print("\n=== LISTA DE TODOS LOS PEDIDOS ===")
    for pedido in ventas:
        print(f"\nPedido N°: {pedido['numeroPedido']}")
        print(f"Cliente: {pedido['cliente'].capitalize()}")
        print("Productos:")
        for producto, cantidad, valor, subtotal in pedido["productos"]:
            print(f" - {producto}: {cantidad} x ${valor} = ${subtotal}")
        print(f"Total pagado: ${pedido['total']}")
        print("-----------------------------")
    print("=== FIN DE LA LISTA ===\n")

def generarReporte():
    if not ventas:
        print("No hay pedidos registrados para generar el reporte.")
        return

    total_pedidos = len(ventas)
    total_recaudado = sum(p["total"] for p in ventas)
    promedio_por_pedido = total_recaudado / total_pedidos
    pedido_mayor = max(ventas, key=lambda p: p["total"])

    print("\n=== REPORTE DEL DÍA ===")
    print(f"Total de pedidos: {total_pedidos}")
    print(f"Total recaudado: ${total_recaudado}")
    print(f"Promedio por pedido: ${promedio_por_pedido:.2f}")
    print("\nPedido con el valor más alto:")
    print(f"   Pedido N°: {pedido_mayor['numeroPedido']}")
    print(f"   Cliente: {pedido_mayor['cliente'].capitalize()}")
    print(f"   Total: ${pedido_mayor['total']}")
    print("==========================\n")


def menu(): 
    _,validacionOpcion, _ = validacion()
    while True: 
        print(" ----------------- Menu de cafeteria -----------------" \
        "\n1. Registrar una venta" \
        "\n2. Consultar pedido" \
        "\n3. Ver todos lo pedidos" \
        "\n4. Generar reporte" \
        "\n5. Salir")
        op = validacionOpcion(input("Ingrese una opcion: "))
        match op: 
            case 1: 
                registroVentas()
            case 2: 
                consultarPedido()
            case 3: 
                mostrarPedidos()
            case 4:
                generarReporte()
            case 5: 
                print("Feliz dia")
                break

menu()
