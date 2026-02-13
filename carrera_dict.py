inscritos_actuales = 99

# Estructura con toda la informacion
cats = {
    "1": ("Preescolar", 50),
    "2": ("Primaria 1-3", 50),
    "3": ("Primaria 4-6", 50),
    "4": ("Secundaria", 80),
    "5": ("Prepa", 80),
    "6": ("Uni", 80),
    "7": ("Emp 22-39", 80),
    "8": ("Emp 40-49", 80),
    "9": ("Emp 50+", 80)
}

# Diccionario para las promociones
promos = {50: 80, 80: 150}

try:
    n1 = input("nombre corredor 1: ")
    if not n1:
        print("error: nombre vacio")
        exit()
        
    e1 = int(input("edad 1: "))
    c1 = input("elije cat (1-9): ")
    
    # Busca directo en el diccionario 
    nom_cat1, p1 = cats.get(c1, (None, None))
    
    if nom_cat1 is None:
        print("error: categoria no valida")
        exit()

    tipo = input("Individual (I) o Pareja (P): ").upper()

    if tipo == "P":
        n2 = input("nombre corredor 2: ")
        c2 = input("cat corredor 2: ")
        
        nom_cat2, p2 = cats.get(c2, (None, None))
        
        if nom_cat2 is None:
            print("error: categoria 2 no valida")
            exit()

        # Validamos precio igual con un solo if
        if p1 == p2:
            total = promos[p1]
            print(f"total promo: {total}")
            
            # Medallas
            for p in [n1, n2]:
                inscritos_actuales += 1
                estado = "Ganada" if inscritos_actuales <= 100 else "Agotada"
                print(f"{p}: Medalla {estado} (#{inscritos_actuales})")
        else:
            print("error: las categorias tienen precios distintos. haga la inscripcion por cada participante.")
            
    else:
        print(f"total a pagar: {p1}")
        inscritos_actuales += 1
        estado = "Ganada" if inscritos_actuales <= 100 else "Agotada"
        print(f"Medalla {estado} (#{inscritos_actuales})")

except ValueError:
    print("error: la edad debe ser un numero entero")