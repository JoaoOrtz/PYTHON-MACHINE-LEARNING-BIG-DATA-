import random

# Datos iniciales
datosBancarios = [
    
]

# ========================= VALIDACIONES =========================
def validacionString(mensaje):
    while True:
        try:
            if mensaje == "" or any(char.isdigit() for char in mensaje):
                print("El valor ingresado es incorrecto")
                mensaje = str(input("Ingrese nuevamente el nombre: ").lower().strip())
                continue
            else:
                return mensaje
        except ValueError:
            print("Ocurrió un error en un valor")
            mensaje = str(input("Ingrese nuevamente el nombre: ").lower().strip())


def validacionInt(mensaje):
    while True:
        try:
            if mensaje <= 0:
                print("El número debe ser mayor a 0")
                mensaje = int(input("Ingrese un valor válido: "))
                continue
            else:
                return mensaje
        except ValueError:
            print("El valor es incorrecto")
            mensaje = int(input("Ingrese un valor válido: "))


def validacionFloat(mensaje):
    while True:
        try:
            if mensaje < 100000:
                print("El valor debe ser mayor o igual a 100000")
                mensaje = float(input("Ingrese un valor válido: "))
            else:
                return mensaje
        except ValueError:
            print("El valor es incorrecto")
            mensaje = float(input("Ingrese un valor válido: "))

def registrarCliente():
    while True:
        nombre = validacionString(str(input("Ingrese el nombre del cliente (para salir escriba 'salir'): ").lower().strip()))
        if nombre == "salir":
            break

        # Contar cuántas cuentas tiene este cliente
        cuentasCliente = [c for c in datosBancarios if c["nombre"] == nombre]
        if len(cuentasCliente) >= 3:
            print("El cliente ya tiene el máximo de 3 cuentas.")
            continue
        documento = validacionInt(input("Ingrese el numero de identificacion:").strip())
        numeroCuenta = random.randint(10000, 99999999)
        saldoInicial = validacionFloat(float(input("Ingrese un valor inicial (mínimo 100000): ").strip()))

        datosBancarios.append({
            "nombre": nombre,
            "documento": documento,
            "numeroCuenta": numeroCuenta,
            "saldoInicial": saldoInicial,
            "totalDepositado": 0,
            "totalRetirado": 0
        })

        print(f"Cliente '{nombre}' registrado con éxito. Nº cuenta: {numeroCuenta}\n")

        continuar = input("¿Desea registrar otro cliente? (s/n): ").lower()
        if continuar != "s":
            break


def consultarSaldo():
    if not datosBancarios:
        print("No hay clientes registrados.")
        return

    try:
        buscarDocumento = int(input("Ingrese el numero de identificacion: ").strip())
        buscarNumeroCuenta = int(input("Ingrese el número de cuenta: ").strip())
        for cliente in datosBancarios:
            if cliente["documento"] == buscarDocumento and cliente["numeroCuenta"] == buscarNumeroCuenta:
                print(f"El saldo del cliente '{cliente['nombre']}' es de {cliente['saldoInicial']}$")
                break
        else:
            print("No se encontró un cliente con ese número de cuenta.")
    except ValueError:
        print("Debe ingresar un número de cuenta válido.")


def depositar():
    try:
        buscarDocumento = int(input("Ingrese el numero de identificacion: ").strip())
        buscarNumeroCuenta = int(input("Ingrese el número de cuenta: ").strip())
        for cliente in datosBancarios:
            if cliente["documento"] == buscarDocumento and cliente["numeroCuenta"] == buscarNumeroCuenta:
                monto = float(input("Ingrese el monto a depositar: ").strip())
                if monto <= 0:
                    print("El monto debe ser mayor a cero.")
                    return
                cliente["saldoInicial"] += monto
                cliente["totalDepositado"] += monto
                print(f"Depósito exitoso. Nuevo saldo: {cliente['saldoInicial']}$")
                break
        else:
            print("No se encontró un cliente con ese número de cuenta.")
    except ValueError:
        print("El valor ingresado no es válido.")


def retirar():
    try:
        buscarDocumento = int(input("Ingrese el numero de identificacion: ").strip())
        buscarNumeroCuenta = int(input("Ingrese el número de cuenta: ").strip())
        for cliente in datosBancarios:
            if cliente["documento"] == buscarDocumento and cliente["numeroCuenta"] == buscarNumeroCuenta:
                monto = float(input("Ingrese el monto a retirar (múltiplo de 10000): ").strip())
                if monto <= 0 or monto % 10000 != 0:
                    print("El monto debe ser mayor a cero y múltiplo de 10000.")
                    return
                if monto > cliente["saldoInicial"]:
                    print("Fondos insuficientes. No se puede realizar el retiro.")
                    return
                cliente["saldoInicial"] -= monto
                cliente["totalRetirado"] += monto
                print(f"Retiro exitoso. Nuevo saldo: {cliente['saldoInicial']}$")
                break
        else:
            print("No se encontró un cliente con ese número de cuenta.")
    except ValueError:
        print("El valor ingresado no es válido.")


def mostrarClientes():
    if not datosBancarios:
        print("No hay clientes registrados.")
        return

    print("Listado de clientes con su saldo actual:\n")
    for cliente in datosBancarios:
        print(f"Cliente: {cliente['nombre']} - Nº Cuenta: {cliente['numeroCuenta']} - Saldo: {cliente['saldoInicial']}$")


def generarReporte():
    try:
        buscarDocumento = int(input("Ingrese el numero de identificacion: ").strip())
        buscarNumeroCuenta = int(input("Ingrese el número de cuenta: ").strip())
        for cliente in datosBancarios:
            if cliente["documento"] == buscarDocumento and cliente["numeroCuenta"] == buscarNumeroCuenta:
                print("\n----- REPORTE DEL CLIENTE -----")
                print(f"Nombre: {cliente['nombre']}")
                print(f"Nº Cuenta: {cliente['numeroCuenta']}")
                print(f"Total depositado: {cliente['totalDepositado']}$")
                print(f"Total retirado: {cliente['totalRetirado']}$")
                print(f"Saldo actual: {cliente['saldoInicial']}$")
                break
        else:
            print("No se encontró un cliente con ese número de cuenta.")
    except ValueError:
        print("Debe ingresar un número válido.")


# ========================= MENÚ PRINCIPAL =========================
def menu():
    while True:
        print(
        """
------------ MENÚ ------------
1. Registrar cliente 
2. Consultar saldo 
3. Depositar
4. Retirar
5. Mostrar todos los clientes con saldo activo
6. Generar un reporte
7. Salir 
        """
        )
        try:
            op = validacionInt(int(input("Ingrese una de las opciones: ")))
            match op:
                case 1:
                    registrarCliente()
                case 2:
                    consultarSaldo()
                case 3:
                    depositar()
                case 4:
                    retirar()
                case 5:
                    mostrarClientes()
                case 6:
                    generarReporte()
                case 7:
                    print("Saliendo del sistema...")
                    break
                case _:
                    print("Opción inválida. Intente de nuevo.")
        except ValueError:
            print("Debe ingresar un número válido (1-7). Intente de nuevo.")


menu()
