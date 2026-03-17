def configuracion_electronica(Z):
    orbitales = [
        ("1s", 2), ("2s", 2), ("2p", 6),
        ("3s", 2), ("3p", 6),
        ("4s", 2), ("3d", 10), ("4p", 6),
        ("5s", 2), ("4d", 10), ("5p", 6),
        ("6s", 2), ("4f", 14), ("5d", 10), ("6p", 6),
        ("7s", 2), ("5f", 14), ("6d", 10), ("7p", 6)
    ]

    resultado = []
    electrones = Z

    for orbital, capacidad in orbitales:
        if electrones <= 0:
            break
        
        usados = min(electrones, capacidad)
        resultado.append(f"{orbital}^{usados}")
        electrones -= usados

    return " ".join(resultado)


# input del usuario
Z = int(input("Ingresa el número de protones: "))
print("Configuración electrónica:", configuracion_electronica(Z))
