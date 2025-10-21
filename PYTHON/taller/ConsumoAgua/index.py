def validar_consumo(valor):
    """Valida que el valor sea numérico y mayor que 0."""
    try:
        valor = float(valor)
        if valor > 0:
            return valor
        else:
            print("⚠️ El valor debe ser mayor que cero.")
            return None
    except ValueError:
        print("⚠️ Debe ingresar un valor numérico.")
        return None


def main():
    print(" SISTEMA DE SEGUIMIENTO DE CONSUMO DE AGUA EN EL HOGAR ")
    print("Ingrese el consumo diario en litros. Escriba -1 para finalizar.\n")

    consumos = []
    dia = 1

    # Registro de consumos diarios
    while True:
        entrada = input(f"Ingrese el consumo del día {dia}: ")
        if entrada.strip() == "-1":
            break

        consumo = validar_consumo(entrada)
        if consumo is not None:
            consumos.append(consumo)
            dia += 1

    # Validar que haya registros
    if len(consumos) == 0:
        print("\nNo se registraron consumos.")
        return

    # Calcular estadísticas
    total_dias = len(consumos)
    promedio = sum(consumos) / total_dias
    mayor_consumo = max(consumos)
    menor_consumo = min(consumos)
    dia_mayor = consumos.index(mayor_consumo) + 1
    dia_menor = consumos.index(menor_consumo) + 1
    consumos_ordenados = sorted(consumos)

    # Mostrar resultados
    print("\n INFORME ESTADÍSTICO ")
    print(f"Total de días registrados: {total_dias}")
    print(f"Promedio de consumo: {promedio:.2f} litros")
    print(f"Día con mayor consumo: Día {dia_mayor} ({mayor_consumo} litros)")
    print(f"Día con menor consumo: Día {dia_menor} ({menor_consumo} litros)")
    print("\nListado de consumos en orden ascendente:")
    for i, valor in enumerate(consumos_ordenados, start=1):
        print(f"{i}. {valor} litros")

main()