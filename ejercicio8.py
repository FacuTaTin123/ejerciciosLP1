'''8.  crearemos un programa que verifica si
un número ingresado por el usuario es positivo,
negativo o cero, y también si es un número par o impar.'''

numero = int(input('numerito: '))

if numero > 0:
    print('positivo')
elif numero == 0:
    print('cero')
else:
    print('negativo')
    
if numero%2 == 0:
    print('par')
else:
    print('impar')