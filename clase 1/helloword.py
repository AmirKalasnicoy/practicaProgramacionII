#print("Hello, World!")
#1. Crear una lista que contenga nombres de provincias Argentinas, que contenga más de 5 elementos e imprimir por pantalla
list = ["tierra del fuego","santa cruz","chubut","neuquen","rio negro"]
#2. Imprimir por pantalla el tercer elemento de la lista
#print(list[2])
#3. Imprimir por pantalla del segundo al cuarto elemento
#for i in list[1:4]:
    #print(i);
#4. Mostrar el tipo de dato de la lista
#print(type(list))
#5. Mostrar los primeros 4 elementos de la lista
#for i in list[0:4]:
    #print(i);
#6. Agregar una provincia más a la lista que ya exista y otra que no.
list.append("tierra del fuego")
list.append("formosa")
#7. Agregar una provincia, pero en la cuarta posición.
list.insert(3, "san luis")
#8. Extender otra lista a la ya creada.
list.extend(["santa fe","cordoba"])
#9. Eliminar un elemento de la lista.
list.remove("san luis")
#10. Extraer el último elemento de la lista, guardarlo en una variable e imprimirlo.
last_element = list.pop()
print(last_element)