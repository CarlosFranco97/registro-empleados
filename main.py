# Registro Empleados id, nombres, correo, telefono, valor, hora, # horas, cargo. 

valor = 1

empleados=[]
totalNomina=0

while valor == 1:
    opcion=int(input("Ingrese una opcion: 1.Registrar empleado 2.Ver todos los empleados 3.Ver total de la nomina 4. Eliminar empleado por id 5.Salir"))
    if opcion == 1:
        print("registrar empleado")
        id=int(input("Ingrese un id: "))
        nombre=input("Ingrese un nombre: ")
        telefono=input("Ingrese un telefono: ")
        valorHora=int(input("Ingrese el valor de hora"))
        nroHoras=int(input("Ingrese nr de horas"))
        cargo=input("Ingrese cargo")

        empleado={
            "id": id, 
            "nombre": nombre,
            "telefono": telefono, 
            "valorHora": valorHora, 
            "nroHoras": nroHoras, 
            "cargo": cargo
        }

        empleados.append(empleado)

        continue
    elif opcion == 2: 
        print("ver todos los empleados")
        for i in empleados: 
            print(f"Nombre {i["nombre"]}, Cargo: {i["cargo"]}, Salario: {i["nroHoras"] * i["valorHora"]}")
        continue
    elif opcion == 3:
        print("ver el total de la nomina")
        for i in empleados: 
            totalNomina=totalNomina+(i["nroHoras"] * i["valorHora"])
        print(totalNomina)
        continue
    elif opcion == 4: 
        print("Eliminar empleado por id")
        idParaEliminar=int(input("Ingrese el id para eliminar"))
        for i in empleados:
            if empleado["id"] == idParaEliminar:
                empleados.remove(empleado)
        continue
    elif opcion == 5: 
        valor = 2
        continue