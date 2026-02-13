inscritos_actuales = 99

try:
    nom1 = input("nombre: ")
    if not nom1:
        print("no dejes el nombre vacio")
        exit()
        
    edad1 = int(input("edad: "))
    gen1 = input("genero (M/F): ").upper()
    cat1 = input("categoria (1-9): ")

    match cat1:
        case "1" | "2" | "3":
            p1 = 50
        case "4" | "5" | "6" | "7" | "8" | "9":
            p1 = 80
        case _:
            print("categoria no valida")
            exit()

    modo = input("individual (I) o pareja (P): ").upper()

    if modo == "P":
        nom2 = input("nombre 2: ")
        edad2 = int(input("edad 2: "))
        cat2 = input("categoria 2: ")

        match cat2:
            case "1" | "2" | "3":
                p2 = 50
            case "4" | "5" | "6" | "7" | "8" | "9":
                p2 = 80
            case _:
                print("error en cat 2")
                exit()

        if p1 == p2:
            costo = 80 if p1 == 50 else 150
            print(f"promo valida: {costo} pesos")
            
            for n in [nom1, nom2]:
                inscritos_actuales += 1
                if inscritos_actuales <= 100:
                    print(f"{n}: medalla ganada (#{inscritos_actuales})")
                else:
                    print(f"{n}: medalla agotada (#{inscritos_actuales})")
        else:
            print("error: las categorias tienen precios distintos. haga la inscripcion por cada participante.")
    else:
        print(f"total: {p1}")
        inscritos_actuales += 1
        if inscritos_actuales <= 100:
            print(f"medalla ganada (#{inscritos_actuales})")
        else:
            print(f"medalla agotada (#{inscritos_actuales})")

except ValueError:
    print("error: la edad debe ser un numero entero")