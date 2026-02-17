def validar_credenciales(lista_usuarios, correo, password):
    for usuario in lista_usuarios:
        if usuario["correo"] == correo and usuario["password"] == password:
            return usuario
    return None
