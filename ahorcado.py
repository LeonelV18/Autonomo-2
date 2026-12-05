#INSTITUCION:UNIVERSIDAD INTERNACIONAL DEL ECUADOR
# NOMBRE: CRISTOPHER LEONEL ABARCA ZAMBRANO
# ASIGNATURA: LOGICA DE PROGRAMACION 
# TEMA: JUEGO DEL AHORCADO 
#LENGUAJE: PYTHON
# ==================================
#       JUEGO DEL AHORCADO
# ==================================

#palabra = "#PALABRA SECRETA#"
palabra = "COMPRA"
# Mostrar las dos primeras letras
oculta = list(palabra[:2] + "_" * (len(palabra) - 2))

errores = 0
max_errores = 6
letras_usadas = []

print("==================================")
print("        JUEGO DEL AHORCADO")
print("==================================")

while errores < max_errores and "_" in oculta:

    print("\nPalabra:", " ".join(oculta))
    print("Errores:", errores, "de", max_errores)

    letra = input("Ingrese una letra: ").upper().strip()

    # Validar entrada
    if len(letra) != 1 or not letra.isalpha():
        print("Ingrese solamente una letra.")
        continue

    # Evitar letras repetidas
    if letra in letras_usadas:
        print("Ya ingresaste esa letra.")
        continue

    letras_usadas.append(letra)

    acierto = False

    # Buscar la letra en la palabra
    for i in range(len(palabra)):

        if palabra[i] == letra:
            oculta[i] = letra
            acierto = True

    if acierto:
        print("¡Correcto! La letra existe.")
    else:
        errores += 1
        print("¡Incorrecto! Pierdes un intento.")

# Mostrar resultado
print("\n==================================")

if "_" not in oculta:
    print("¡FELICIDADES! GANASTE.")
else:
    print("¡PERDISTE! Se acabaron los intentos.")

print("Palabra correcta:", palabra)
print("==================================")