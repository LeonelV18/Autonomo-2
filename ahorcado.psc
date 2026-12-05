
Algoritmo ahorcado
	
	Definir palabra, letra, oculta, nueva Como Cadena
	Definir i, errores Como Entero
	Definir acierto Como Logico
	
	palabra <- "COMPRA"
	oculta <- ""
	errores <- 0
	
	// Mostrar las dos primeras letras como pistas
	Para i <- 1 Hasta Longitud(palabra) Hacer
		
		Si i <= 2 Entonces
			oculta <- Concatenar(oculta, Subcadena(palabra, i, i))
		SiNo
			oculta <- Concatenar(oculta, "_")
		FinSi
		
	FinPara
	
	Escribir "================================"
	Escribir "       JUEGO DEL AHORCADO"
	Escribir "================================"
	
	Mientras errores < 6 Y oculta <> palabra Hacer
		
		Escribir ""
		Escribir "Palabra: ", oculta
		Escribir "Errores: ", errores, " de 6"
		Escribir "Ingrese una letra:"
		Leer letra
		
		letra <- Mayusculas(letra)
		acierto <- Falso
		nueva <- ""
		
		Para i <- 1 Hasta Longitud(palabra) Hacer
			
			Si Subcadena(palabra, i, i) = letra Entonces
				nueva <- Concatenar(nueva, Subcadena(palabra, i, i))
				acierto <- Verdadero
			SiNo
				nueva <- Concatenar(nueva, Subcadena(oculta, i, i))
			FinSi
			
		FinPara
		
		Si acierto Entonces
			Escribir "Correcto! La letra existe."
			oculta <- nueva
		SiNo
			errores <- errores + 1
			Escribir "Incorrecto! Pierdes un intento."
		FinSi
		
	FinMientras
	
	Escribir ""
	
	Si oculta = palabra Entonces
		Escribir "FELICIDADES! GANASTE."
		Escribir "La palabra era: ", palabra
	SiNo
		Escribir "PERDISTE! Se acabaron los intentos."
		Escribir "La palabra era: ", palabra
	FinSi
	
FinAlgoritmo
