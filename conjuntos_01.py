"""Creacion y operaciones basicas de conjuntos"""
#Para crear un conjunto, utiliza llaves o la función set():
#frutas = {"manzanas", "bananas", "naranja"}
#numeros = set([1,2,3,4,5])
conjunto1 ={1,2,3}
conjunto2 = {3,4,5}
#Los conjuntos admiten operaciones matemáticas de conjuntos, como la unión (|),
# la intersección (&), la diferencia (-) y la diferencia simétrica (^).
union = conjunto1 | conjunto2
print(union)
interseccion = conjunto1 & conjunto2
print(interseccion)
diferencia = conjunto1 - conjunto2
print(diferencia)
diferencia_simetrica = conjunto1 ^ conjunto2
print(diferencia_simetrica)