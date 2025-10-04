print('')

def dar_bienvenida(nombre_completo):
    #Esta funcion da la bievenida a la persona cuyo nombre se pasa como parametro
    print('Bienvenido', nombre_completo)
    #Esta funcion retornara la constante None

def multiplicar_numeros(primer_numero, segundo_numero):
    """Esta funcion multiplica dos numero y retorna el 
    resultado de la multiplicacion"""
    resultado_multiplicacion = primer_numero * segundo_numero
    return resultado_multiplicacion

#Invocando a la funcion dar_bienvenida()
dar_bienvenida("Carlos Guevara")

#Invocando la funcion multiplicar_numeros()
total_multiplicacion = multiplicar_numeros(12, 4)
print("El total de la primera multiplicacion es:", total_multiplicacion)

print("El total de la segunda multiplicacion es:", multiplicar_numeros(7, 70))

print('')

def imprimir_datos_personales(nombre_completo, edad, genero):
    print("El nombre de la persona es: " + nombre_completo + " su edad es: " + str(edad) + " y su genero es: " + genero)

imprimir_datos_personales("Carlos Guevara", 38, "Masculino")

print('')
imprimir_datos_personales(edad = 40, genero = "Masculino", nombre_completo = "Alberto Gomez")

print('')
def saludar_usuario(saludo="Hola", nombre="Invitado"):
    print(saludo, nombre)

saludar_usuario() #Hola Invitado
saludar_usuario("Bienvenido") #Bienvenido Invitado
saludar_usuario("Buenas", "Alberto") #Buenas Alberto
saludar_usuario(nombre="Elizabeth") #Hola Elizabeth

print('')
primer_apellido = "Guevara"

def imprimir_nombre_apellido():
    primer_nombre = "Carlos"
    print(primer_nombre, primer_apellido) 

def modificar_apellido(apellido):
    global primer_apellido
    primer_apellido = apellido

imprimir_nombre_apellido()
modificar_apellido('Gonzales')
print(primer_apellido)

print('')
bienvenida_usuario = dar_bienvenida
bienvenida_usuario('Orlando Fernandez')

print('')
def sumar(primer_numero, segundo_numero):
    return primer_numero + segundo_numero

def restar(primer_numero, segundo_numero):
    return primer_numero - segundo_numero

def multiplicar(primer_numero, segundo_numero):
    return primer_numero * segundo_numero

def dividir(primer_numero, segundo_numero):
    return primer_numero / segundo_numero

def escoger_operacion_basica(nombre_funcion, primer_numero, segundo_numero):
    return nombre_funcion(primer_numero, segundo_numero)

print('El resultado de la suma es:', escoger_operacion_basica(sumar, 4, 7))
print('El resultado de la resta es:', escoger_operacion_basica(restar, 10, 3))
print('El resultado de la multiplicacion es:', escoger_operacion_basica(multiplicar, 7, 7))
print('El resultado de la division es:', escoger_operacion_basica(dividir, 10, 2))

print('')
multiplicacion_lambda = lambda primer_numero, segundo_numero: primer_numero * segundo_numero
print("El resultado de multiplicar dos numeros con una funcion lambda es:", multiplicacion_lambda(7, 7) )