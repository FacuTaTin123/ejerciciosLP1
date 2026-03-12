'''7. crear un programa que le pida al usuario
nombre, edad y ciudad de residencia, realizar
cálculos basados en la edad, y luego mostrará
la información en pantalla 
(# Pedir al usuario que ingrese su nombre
# Pedir al usuario que ingrese su edad
# Pedir al usuario que ingrese su ciudad de residencia
# Calcular el año de nacimiento
# Saludar al usuario y mostrar la información
# Comprobar si la edad es mayor de 18 años
# Comprobar si la edad es un múltiplo de 5).'''

nombre = input('cual es tu nombre: ')
edad = float(input('cual es tu edad: '))
ciudad = input('ciudad de residencia: ')

año = 2026 - edad
print(f'hola {nombre} \ntenes {edad} años \nnaciste en {año} \nsos de {ciudad}')
if edad>=18:
    print('sos mayor de edad')
else:
    print('sos menor')
    
if edad%5 == 0:
    print('multiplo de 5')
else:
    print('no es multiplo de 5')