frutas = ["manzana", "banana", "naranja"]
print(frutas[0])
print(frutas[1])
print(frutas[2])
# También puedes acceder a los elementos desde el final de la lista utilizando índices negativos. El índice -1 representa el último elemento, -2 representa el penúltimo, y así sucesivamente
print("\n")
print(frutas[-1])
print(frutas[-2])
print(frutas[-3])
# Las listas en Python tienen varios métodos incorporados que nos permiten manipular y modificar los elementos de la lista. Algunos métodos comunes son:

# append(elemento): agrega un elemento al final de la lista.
# insert(indice, elemento): inserta un elemento en una posición específica de la lista.
# remove(elemento): elimina la primera aparición de un elemento en la lista.
# pop(indice): elimina y devuelve el elemento en una posición específica de la lista.
# sort(): ordena los elementos de la lista en orden ascendente.
# reverse(): invierte el orden de los elementos en la lista.
print("\n")
frutas1 = ["patilla", "mango", "fresa"]
frutas1.append("pera")
print(frutas1)
frutas1.insert(1, "uva")
print(frutas1)
frutas1.remove("mango")
print(frutas1)
frutas1.sort()
print(frutas1)
frutas1.reverse()
print(frutas1)