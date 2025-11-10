#Ejercicio 4
print('\nEJERCICIO 4')

print('a) De 0 a 10:')
count = 0
while count < 11:
    print(count)
    count = count + 1

print('\nb) De 10 a 0:')
count = 10
while count > 0:
    print(count)
    count = count - 1

print('\nc): ')
for i in range(1,8):
    print("#"*i)

print('\nd): ')
for i in range(8):
    print('#'*7)

print('\ne): ')
for i in range(10):
    print(f"{i} x {i} = {i*i}")

print('\nf): ')
lista = ['Python','Numpy','Pandas','Django','Flask']
for elemento in lista:
    print(elemento)

print('\ng): ')
for numero in range(101):
    if numero % 2==0:
        print(numero)

print('\nh): ')
for numero in range(101):
    if numero % 2 !=0:
        print(numero)