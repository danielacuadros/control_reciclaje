def calcular_promedio(lista_valores):
    if not lista_valores:
        return 0
    return sum(lista_valores) / len(lista_valores)


def calcular_promedios_por_material(recolecciones):
    promedios = {}
    for material, lista_mediciones in recolecciones.items():
        promedios[material] = calcular_promedio(lista_mediciones)
    return promedios


def calcular_promedio_global(recolecciones):
    todos_los_valores = []
    for lista_mediciones in recolecciones.values():
        todos_los_valores.extend(lista_mediciones)
    return calcular_promedio(todos_los_valores)
