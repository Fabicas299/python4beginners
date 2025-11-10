#Ejercicio 3
print('\nEJERCICIO 3')

perro = {
    'nombre':'Furia',
    'color':'negro',
    'raza':'labrador',
    'patas':'grandes',
    'edad':3
}
print('Longitud de diccionario "perro": ', len(perro))

estudiante = {
    'nombre':'Fabiola',
    'apellido':'Castillo',
    'sexo':'Femenino',
    'edad':31,
    'estado civil':'casado',
    'habilidades' : ['inglés','francés', 'gestion', 'liderazgo'],
    'pais':'Mexico',
    'ciudad':'CDMX',
    'direccion':'Xochimilco',
}
print('Longitud de diccionario "estudiante": ', len(estudiante))
print('Valores de lista "habilidades": ', estudiante['habilidades'])

estudiante['habilidades'].append('python')
print('Valores de lista modificada "habilidades": ', estudiante['habilidades'])
keys = estudiante.keys()
print('llaves de diccionario: ',keys)
valores = estudiante.values()
print('llaves de diccionario: ',valores)
print('tuplas de diccionario: ', estudiante.items()) 

del estudiante['direccion']
del perro

print('\n Nueva longitud de diccionario "estudiante": ', len(estudiante))


