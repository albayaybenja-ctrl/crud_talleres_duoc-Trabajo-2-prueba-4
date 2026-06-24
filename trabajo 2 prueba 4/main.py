from funciones import (
    registrar_taller,
    listar_talleres,
    buscar_taller,
    actualizar_taller,
    eliminar_taller
)

talleres = []

opcion = 0

while opcion != 6:

    print("\n=== SISTEMA DE TALLERES ACADÉMICOS DUOC ===")
    print("1. Registrar taller")
    print("2. Listar talleres")
    print("3. Buscar taller")
    print("4. Actualizar taller")
    print("5. Eliminar taller")
    print("6. Salir")

    try:
        opcion = int(input("Seleccione una opción: "))
    except ValueError:
        print("Debe ingresar una opción numérica.")
        continue

    if opcion == 1:
        registrar_taller(talleres)

    elif opcion == 2:
        listar_talleres(talleres)

    elif opcion == 3:
        buscar_taller(talleres)

    elif opcion == 4:
        actualizar_taller(talleres)

    elif opcion == 5:
        eliminar_taller(talleres)

    elif opcion == 6:
        print("Gracias por utilizar el sistema.")

    else:
        print("Opción inválida.")