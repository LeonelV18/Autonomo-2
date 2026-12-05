#INSTITUCION:UNIVERSIDAD INTERNACIONAL DEL ECUADOR
# NOMBRE: CRISTOPHER LEONEL ABARCA ZAMBRANO
# ASIGNATURA: LOGICA DE PROGRAMACION 
# TEMA: JUEGO DEL AHORCADO 
#LENGUAJE: PYTHON
# ==================================
#       JUEGO DEL AHORCADO
# ==================================

# Palabra que el jugador debe adivinar. Puedes cambiarla por otra.
palabra = "COMPRA"
# Se muestran las dos primeras letras desde el inicio. Los guiones bajos
# representan las letras que todavía faltan por adivinar.
oculta = list(palabra[:2] + "_" * (len(palabra) - 2))

errores = 0                 # Cantidad de letras incorrectas ingresadas.
max_errores = 6             # El jugador pierde al llegar a este límite.
letras_usadas = []          # Guarda letras para impedir que se repitan.

print("==================================")
print("        JUEGO DEL AHORCADO")
print("==================================")

# La partida continúa mientras queden intentos y haya letras ocultas.
while errores < max_errores and "_" in oculta:

    print("\nPalabra:", " ".join(oculta))
    print("Errores:", errores, "de", max_errores)

    # upper() convierte a mayúscula y strip() elimina espacios sobrantes.
    letra = input("Ingrese una letra: ").upper().strip()

    # La entrada debe contener exactamente un carácter y ser una letra.
    if len(letra) != 1 or not letra.isalpha():
        print("Ingrese solamente una letra.")
        continue

    # Si ya se intentó esa letra, no se consume un intento.
    if letra in letras_usadas:
        print("Ya ingresaste esa letra.")
        continue

    letras_usadas.append(letra)  # Registrar el intento antes de comprobarlo.

    acierto = False  # Indica si la letra aparece al menos una vez.

    # Revisar cada posición para revelar todas las apariciones de la letra.
    for i in range(len(palabra)):

        if palabra[i] == letra:
            oculta[i] = letra
            acierto = True

    if acierto:
        print("¡Correcto! La letra existe.")
    else:
        errores += 1
        print("¡Incorrecto! Pierdes un intento.")

# Al salir del ciclo, se ganó o se agotaron los intentos. Mostrar el resultado.
print("\n==================================")

if "_" not in oculta:
    print("¡FELICIDADES! GANASTE.")
else:
    print("¡PERDISTE! Se acabaron los intentos.")

print("Palabra correcta:", palabra)
print("==================================")
