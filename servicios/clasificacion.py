def clasificar_material(promedio_material):
    if promedio_material < 8:
        return "Bajo"
    if promedio_material <= 15:
        return "Estable"
    return "Alto"


def clasificar_global(promedio_global):
    if promedio_global < 10:
        return "Alerta"
    if promedio_global < 15:
        return "Operacion normal"
    return "Jornada sobresaliente"
