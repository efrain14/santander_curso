"""La instrucción break se utiliza para salir prematuramente de un bucle,
independientemente de la condición. Cuando se encuentra un break, el bucle se
detiene y el flujo de ejecución continúa con la siguiente instrucción fuera
del bucle."""
contador = 0
while True:
    print(contador)
    contador = contador + 1
    if contador == 5:
        break
# En este ejemplo, el bucle while se ejecuta indefinidamente debido a la condición True. Sin embargo, dentro del bucle se utiliza una estructura condicional if para verificar si contador es igual a 5. Cuando se cumple esta condición, se ejecuta la instrucción break, lo que hace que el bucle se detenga y el flujo de ejecución continúe con la siguiente instrucción fuera del bucle.

# La instrucción continue se utiliza para saltar el resto del bloque de código dentro de un bucle y pasar a la siguiente iteración.
print("\n")
for i in range(10):
    if i % 2 == 0:
        continue
    print(1)
# La instrucción pass es una operación nula que no hace nada. Se utiliza como marcador de posición cuando se requiere una instrucción sintácticamente, pero no se desea realizar ninguna acción.
print("\n")
for i in range(5):
    pass
# En este ejemplo, el bucle for itera sobre los números del 0 al 4, pero no se realiza ninguna acción dentro del bucle debido a la instrucción pass. Esto puede ser útil cuando se está desarrollando un programa y se desea reservar un bloque de código para implementarlo más adelante.
