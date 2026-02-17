def pedir_numero_positivo(mensaje):
    while True:
        entrada = input(mensaje).strip()
        try:
            valor = float(entrada)
            if valor > 0:
                return valor
            print("Error: debe ingresar un numero positivo mayor a 0.")
        except ValueError:
            print("Error: entrada no valida. Ingrese un numero.")


def capturar_recolecciones(recolecciones):
    print("\n--- Vista de Captura de Recolecciones ---")
    print("Registre 20 mediciones (kg) para cada material.")

    for material in recolecciones:
        print(f"\nMaterial: {material}")
        for indice in range(1, 21):
            mensaje = f"Ingrese medicion {indice}/20 en kg para {material}: "
            valor_kg = pedir_numero_positivo(mensaje)
            recolecciones[material].append(valor_kg)

    return recolecciones
