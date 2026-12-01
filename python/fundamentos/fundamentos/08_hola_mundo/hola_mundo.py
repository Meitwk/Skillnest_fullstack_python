# hola_mundo.py (Versión SIN respuestas)


# 1. Imprime "Hola, mundo"
#    Reemplaza el comentario con el código necesario para que, al ejecutar,
#    aparezca en pantalla la frase "Hola, mundo".
#    Ejemplo de uso: print("Mensaje")
# ---------------------------------------------------------------
print("Hola, mundo")




# 2. Imprime "Hola, Valeria" con el nombre en una variable
#    a) Concatenación usando comas
#    b) Concatenación usando +
# ---------------------------------------------------------------
nombre = "Valeria"


# a) Usando comas
print('Hola', 'Valeria')


# b) Usando +
print('Hola,' + 'Valeria')




# 3. Imprime "Hola 156!" con el número en una variable
#    a) Usando comas
#    b) Usando + (esto podría dar error si no conviertes el número a str)
# ---------------------------------------------------------------
numero = 156


# a) Usando comas
print("Hola", numero, "!")


# b) Usando +
print("Hola " + str(numero) + "!")
# BONUS: Corrige el error con conversión de tipos si aparece.




# 4. Imprime "Me encanta comer X e Y" con dos de tus comidas favoritas
#    a) Usando .format()
#    b) Usando f-strings
# ---------------------------------------------------------------
comida1 = "pizza"
comida2 = "hamburguesa"


# a) Con .format()
print("Me encanta comer {} e {}".format(comida1, comida2))

# b) Con f-string
print(f"Me encanta comer {comida1} e {comida2}")



comidaFav = "Sushi"
# Desafío bonus: Usa al menos un método de cadena adicional.
# Ejemplo: .upper(), .lower(), .replace(), etc.
# ---------------------------------------------------------------
print(f"""¡ME ENCANTA COMER {comida1.upper()} y {comida2.upper()}! 
Aunq me gusta más la {comidaFav.lower()}.""")

# Desafío extra:
# Crear una lista con las letras separadas de la palabra 
# "Parangaricutiricuaro"
# Crear 4 variables con palabras utilizando las letras de esta lista.
# de esta lista. (Utilizando posiciones).
# Uniendolas en una frase final.

# Ejemplo: "Acuario"

listaLetras = ["P","a","r","a","n","g","a","r","i","c","u","t","i","r","i","m","i","c","u","a","r","o"]

#Gato
palabra1 = letra[6].upper() + letra[2] + letra[12] + letra[22]
print(palabra1)

#Cortar
palabra2= letra[9].upper() + letra[21] + letra [2] + letra[11] + letra[1] + letra[7]
print(palabra2)

#Paga
palabra3 = letra[0] + letra[1] + letra[5] + letra[3]
print(palabra3)

#Aura
palabra4 = letra[1].upper() + letra [10] + letra[2] + letra[3]
print(palabra4)