usarios = []
turno = 0

def validacionString():
    def validacionNombre(data):
        while True: 
            try: 
                if data == "" or any(char.isdigit() for char in data):
                    print("El nombre no puede estar vacio ni debe tener valores numericos")
                    data = str(input("Ingrese nuevamente el nombre: ").lower().strip())
                    continue
                elif any(u["nombre"] == data for u in usarios):
                    print("El nombre ya existe. Ingrese un nombre diferente.")
                    data = input("Ingrese nuevamente el nombre: ").lower().strip()
                    continue
                else:
                    return data
            except ValueError:
                print("Ocurrio un error en el nombre")
                data = str(input("Ingrese nuevamente el nombre: ").lower().strip())

    def validacionMotivo(data):
        while True: 
            try: 
                if data == "" or any(char.isdigit() for char in data):
                    print("El motivo no puede estar vacio ni debe tener valores numericos")
                    data = str(input("Ingrese nuevamente el motivo: ").lower().strip())
                    continue
                else:
                    return data
            except ValueError:
                print("Ocurrio un error en el motivo")
                data = str(input("Ingrese nuevamente el motivo").lower().strip())
    return validacionNombre, validacionMotivo


while True: 
    validacionNombre, validacionMotivo = validacionString()


    nombre = validacionNombre(str(input(f"{turno+1}. Ingrese el nombre del usuario: ")).lower().strip())
    if (nombre == "fin"):
        print("Finalizado el registro")
        for usario in usarios: 
            print(f"Turno: {usario["turno"]} - Nombre: {usario["nombre"]} - Motivo: {usario["motivo"]} - Servicio: {usario["servicio"]}")
        break

    motivo = validacionMotivo(str(input("Ingrese el motivo: ")).lower().strip())

    print("Servicio disponibles: \n1. Medicina General \n2. Exámen de Laboratorio \n3. Odontología")
    op = int(input("Ingrese la opción: ").strip())
    match op: 
        case 1: 
            servicio = "Medicina General"
        case 2: 
            servicio = "Exámen de Laboratorio"
        case 3: 
            servicio = "Odontología"
        case _: 
            print("Opción no encontrada")

    turno += 1

    print(f"El turno de {nombre} es {turno} con el servicio {servicio} con el motivo {motivo}")

    usarios.append({
        "turno": turno,
        "nombre": nombre,
        "motivo": motivo,
        "servicio": servicio 
    })


        

