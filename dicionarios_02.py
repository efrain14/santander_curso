"""Metodos de diccionarios"""
#Los diccionarios en Python tienen varios métodos incorporados para manipular y acceder a los elementos. Algunos métodos comunes son:
#keys(): devuelve una vista de todas las claves del diccionario.
#values(): devuelve una vista de todos los valores del diccionario.
#items(): devuelve una vista de todos los pares clave-valor del diccionario.
#update(otro_diccionario): actualiza el diccionario con los pares clave-valor de otro diccionari
persona = {"nombre": "juan", "edad":25, "ciudad": "madrid"}
print(persona.keys())
print(persona.values())
print(persona.items())
persona.update({"profecion": "ingeniero"})
print(persona)
