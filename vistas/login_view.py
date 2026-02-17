from servicios.autenticacion import validar_credenciales


def mostrar_encabezado():
    print("\n" + "=" * 55)
    print(" SISTEMA DE CONTROL DE RECICLAJE EMPRESARIAL ")
    print("=" * 55)


def login(lista_usuarios, intentos_maximos=3):
    intentos_restantes = intentos_maximos

    while intentos_restantes > 0:
        print("\n--- Vista de Login ---")
        correo_ingresado = input("Ingrese su correo: ").strip()
        password_ingresado = input("Ingrese su password: ").strip()

        usuario = validar_credenciales(
            lista_usuarios, correo_ingresado, password_ingresado
        )

        if usuario:
            print(
                f"\nBienvenido(a) {usuario['nombre']} | "
                f"Empresa: {usuario['empresa']} | Rol: {usuario['rol']}"
            )
            return usuario

        intentos_restantes -= 1
        if intentos_restantes > 0:
            print(f"Credenciales incorrectas. Intentos restantes: {intentos_restantes}")
        else:
            print("\nHas agotado los 3 intentos. El programa finalizara.")

    return None
