import math 

#Ejercicio 2
print('\nEJERCICIO 5')

print('a) Suma de 2 números')
def add_two_numbers():
    num1 = int(input("Introduce el 1er número: "))
    num2 = int(input("Introduce el 2o número: "))
    suma = num1 + num2
    return suma
resultado_suma = add_two_numbers()
print("Resultado: ", resultado_suma)


print('\nb) Calcula el área de un círculo')
def area_circulo():
    radio = int(input("Ingresa el radio del círculo (int): "))
    area = math.pi * (radio**2) #Área de un círculo
    return area, radio 
resultado_area, resultado_radio = area_circulo ()
print(f"Resultado del área con radio de {resultado_radio} es: {resultado_area}")


print('\nc) Suma de números')
def add_all_nums(*args):
    return sum(args)
print(f"Suma de (1, 2, 3): {add_all_nums(1, 2, 3)}")
print(f"Suma de (58, 120, 15, 20): {add_all_nums(58, 120, 15, 20)}")


print('\nd) Convierte grados Celsius a Fahrenheit')
def convert_celsius_to_fahrenheit(celsius):
  fahrenheit = (celsius * 9/5) + 32
  return fahrenheit
temp_celsius = int(input("Ingresa la temperatura en grados celsius: "))
temp_fahrenheit = convert_celsius_to_fahrenheit(temp_celsius)
print(f"{temp_celsius} grados Celsius son {temp_fahrenheit} grados Fahrenheit.")

print('\ne) Ecuación cuadrática')
def solve_quadratic_eqn(a,b,c):
    disc = b**2-4*a*c
    if disc > 0:
        raiz1 =(-b + math.sqrt(disc))/(2*a)
        raiz2 =(-b - math.sqrt(disc))/(2*a)
        return raiz1, raiz2
    elif disc == 0:
        raiz = -b/(2*a)
        return raiz,
    else:
        return "No hay soluciones reales"
        
a = float(input("Ingresa el valor de a: "))
b = float(input("Ingresa el valor de b: "))
c = float(input("Ingresa el valor de c: "))

ecuacion = solve_quadratic_eqn(a,b,c)
print("Las raíces de la ecuación cuadrática son: ", ecuacion)


print('\nf) Elementos de listas')
def print_list(lista):
    for elemento in lista: 
        print(elemento)
mi_lista = ['uno', 'dos', 'tres',9]
print_list(mi_lista)


print('\ng) Lista inversa')
def lista_inversa(matriz):
    inversa = []
    for i in range(len(matriz)-1, -1, -1):
        inversa.append(matriz[i])
    return inversa
mi_matriz = [10,20,3,40,400]
print(lista_inversa(mi_matriz))