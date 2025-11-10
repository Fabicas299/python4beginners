import math 

#Ejercicio 2
print('\nEJERCICIO 2')
radio = float(input("Ingresa el radio del círculo: "))

area = math.pi * (radio**2) #Área de un círculo
circum_of_circle = 2* math.pi * radio #Circunferencia de un círculo

print(f"El área del círculo con radio {radio} es: {area}")
print(f"La circunferencia del círculo con radio {radio} es: {circum_of_circle}")
