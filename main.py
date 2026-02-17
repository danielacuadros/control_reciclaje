from datos.materiales import crear_recolecciones_vacias
from datos.usuarios import usuarios
from servicios.calculos import calcular_promedio_global, calcular_promedios_por_material
from vistas.login_view import login, mostrar_encabezado
from vistas.recoleccion_view import capturar_recolecciones
from vistas.reporte_view import mostrar_reporte_final


def main():
    mostrar_encabezado()

    usuario_logueado = login(usuarios)
    if usuario_logueado is None:
        return

    recolecciones = crear_recolecciones_vacias()
    recolecciones = capturar_recolecciones(recolecciones)

    promedios_material = calcular_promedios_por_material(recolecciones)
    promedio_global = calcular_promedio_global(recolecciones)

    mostrar_reporte_final(promedios_material, promedio_global)


if __name__ == "__main__":
    main()
