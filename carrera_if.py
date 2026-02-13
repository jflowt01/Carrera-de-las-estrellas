inscritos_actuales = 99

print("--- registro carrera de las estrellas ---")

try:
    nombre1 = input("nombre corredor 1: ")
    if nombre1 == "":
        print("error: el nombre no puede estar vacio")
        exit()
        
    edad1 = int(input("edad corredor 1: "))
    genero1 = input("genero (M/F): ").upper()
    if genero1 != "M" and genero1 != "F":
        print("error: genero no valido")
        exit()

    print("1-preescolar, 2-pri 1-3, 3-pri 4-6, 4-secu, 5-prepa, 6-uni, 7-emp 22-39, 8-emp 40-49, 9-emp 50+")
    cat1 = input("elige categoria (1-9): ")

    if cat1 == "1" or cat1 == "2" or cat1 == "3":
        precio1 = 50
        nom_cat1 = "infantil/primaria"
    elif cat1 == "4" or cat1 == "5" or cat1 == "6" or cat1 == "7" or cat1 == "8" or cat1 == "9":
        precio1 = 80
        nom_cat1 = "7km"
    else:
        print("error: categoria no valida")
        exit()

    tipo = input("inscripcion individual (I) o pareja (P)?: ").upper()

    if tipo == "P":
        nombre2 = input("nombre corredor 2: ")
        if nombre2 == "":
            print("el nombre 2 no puede estar vacio")
            exit()
        edad2 = int(input("edad corredor 2: "))
        cat2 = input("categoria corredor 2 (1-9): ")

        if cat2 == "1" or cat2 == "2" or cat2 == "3":
            precio2 = 50
        elif cat2 == "4" or cat2 == "5" or cat2 == "6" or cat2 == "7" or cat2 == "8" or cat2 == "9":
            precio2 = 80
        else:
            print("categoria 2 no valida")
            exit()

        if precio1 != precio2:
            print("error: las categorias tienen precios distintos. haga la inscripcion por cada participante.")
        else:
            if precio1 == 50:
                total = 80
            else:
                total = 150
            
            print(f"total a pagar por pareja: {total}")
            
            # checar medallas
            inscritos_actuales += 1
            if inscritos_actuales <= 100:
                print(f"{nombre1}: medalla ganada! (#{inscritos_actuales})")
            else:
                print(f"{nombre1}: medalla agotada (#{inscritos_actuales})")
                
            inscritos_actuales += 1
            if inscritos_actuales <= 100:
                print(f"{nombre2}: medalla ganada! (#{inscritos_actuales})")
            else:
                print(f"{nombre2}: medalla agotada (#{inscritos_actuales})")
    else:
        print(f"total a pagar: {precio1}")
        inscritos_actuales += 1
        if inscritos_actuales <= 100:
            print(f"medalla ganada! (#{inscritos_actuales})")
        else:
            print(f"medalla agotada (#{inscritos_actuales})")

except ValueError:
    print("error: la edad debe ser un numero entero")