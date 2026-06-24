def registrar_taller(talleres):
    print("\n--- Registrar taller ---")

    codigo = input("Ingrese código del taller: ").strip()

    if codigo == "":
        print("El código no puede estar vacío.")
        return

    for taller in talleres:
        if taller["codigo"] == codigo:
            print("Ya existe un taller con ese código.")
            return

    nombre = input("Ingrese nombre del taller: ").strip()

    if nombre == "":
        print("El nombre no puede estar vacío.")
        return

    docente = input("Ingrese nombre del docente responsable: ").strip()

    if docente == "":
        print("El nombre del docente no puede estar vacío.")
        return

    try:
        cupo = int(input("Ingrese cupo máximo de estudiantes: "))
    except ValueError:
        print("El cupo debe ser un número entero.")
        return

    if cupo <= 0:
        print("El cupo debe ser mayor a cero.")
        return

    taller = {
        "codigo": codigo,
        "nombre": nombre,
        "docente": docente,
        "cupo": cupo
    }

    talleres.append(taller)

    print("Taller registrado correctamente.")


def listar_talleres(talleres):
    print("\n--- Lista de talleres ---")

    if len(talleres) == 0:
        print("No existen talleres registrados.")
        return

    for taller in talleres:
        print(f"Código: {taller['codigo']}")
        print(f"Nombre : {taller['nombre']}")
        print(f"Docente: {taller['docente']}")
        print(f"Cupo   : {taller['cupo']}")
        print("----------------------------")


def buscar_taller(talleres):
    print("\n--- Buscar taller ---")

    codigo_buscar = input("Ingrese código del taller: ").strip()

    for taller in talleres:
        if taller["codigo"] == codigo_buscar:
            print("\nTaller encontrado")
            print(f"Código : {taller['codigo']}")
            print(f"Nombre : {taller['nombre']}")
            print(f"Docente: {taller['docente']}")
            print(f"Cupo   : {taller['cupo']}")
            return

    print("No se encontró un taller con ese código.")


def actualizar_taller(talleres):
    print("\n--- Actualizar taller ---")

    codigo_buscar = input("Ingrese código del taller a actualizar: ").strip()

    for taller in talleres:

        if taller["codigo"] == codigo_buscar:

            nuevo_nombre = input("Ingrese nuevo nombre: ").strip()

            if nuevo_nombre == "":
                print("El nombre no puede estar vacío.")
                return

            nuevo_docente = input("Ingrese nuevo docente: ").strip()

            if nuevo_docente == "":
                print("El docente no puede estar vacío.")
                return

            try:
                nuevo_cupo = int(input("Ingrese nuevo cupo máximo: "))
            except ValueError:
                print("El cupo debe ser un número entero.")
                return

            if nuevo_cupo <= 0:
                print("El cupo debe ser mayor a cero.")
                return

            taller["nombre"] = nuevo_nombre
            taller["docente"] = nuevo_docente
            taller["cupo"] = nuevo_cupo

            print("Taller actualizado correctamente.")
            return

    print("No se encontró un taller con ese código.")


def eliminar_taller(talleres):
    print("\n--- Eliminar taller ---")

    codigo_buscar = input("Ingrese código del taller a eliminar: ").strip()

    for taller in talleres:

        if taller["codigo"] == codigo_buscar:
            talleres.remove(taller)
            print("Taller eliminado correctamente.")
            return

    print("No se encontró un taller con ese código.")   