from servicios.clasificacion import clasificar_global, clasificar_material


def mostrar_reporte_final(promedios_material, promedio_global):
    print("\n--- Vista de Reporte Final ---")
    print("\nPromedio por material y su clasificacion:")

    for material, promedio in promedios_material.items():
        clasificacion = clasificar_material(promedio)
        print(f"- {material}: {promedio:.2f} kg -> {clasificacion}")

    clasificacion_global = clasificar_global(promedio_global)

    print("\nPromedio global:")
    print(f"- {promedio_global:.2f} kg")
    print("Clasificacion global:")
    print(f"- {clasificacion_global}")
