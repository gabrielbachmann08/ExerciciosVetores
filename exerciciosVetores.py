
#Exercício 1
a = [1, 0, 5, -2, -5, 7]
somaA = a[0] + a[1] + a[2] + a[3] + a[4] + a[5]
print(somaA)
a[4] = 100
for i in a:
    print(i)

#Exercício 2
numeros = []
for i in range(6):
    num = int(input("Digite um valor inteiro: "))
    numeros.append(num)
print("Valores:")
for num in numeros:
    print(num)

#Exercício 3
vetor = []
quadrados = []

for i in range(10):
    num = float(input("Digite um número real: "))
    vetor.append(num)
    quadrados.append(num ** 2)

print("Vetor original: ")
for valor in vetor:
    print(valor)

print("Vetor ao quadrado: ")
for valor in quadrados:
    print(valor)

#Exercício 4
vetor = []

for i in range(8):
    num = int(input("Digite um valor: "))
    vetor.append(num)

x = int(input("Digite a posição X: "))
y = int(input("Digite a posição Y: "))

print(f"Soma: {vetor[x] + vetor[y]}")


#Exercício 5
vetor = []
pares = 0

for i in range(10):
    num = int(input("Digite um valor: "))
    vetor.append(num)

for valor in vetor:
    if valor % 2 == 0:
        pares += 1

print(f"Quantidade de valores pares: {pares}")

#Exercício 6
vetor = []

for i in range(10):
    num = int(input("Digite um valor: "))
    vetor.append(num)

print(f"Maior: {max(vetor)}")
print(f"Menor: {min(vetor)}")

#Exercício 7
vetor = []

for i in range(10):
    num = int(input("Digite um valor: "))
    vetor.append(num)

maior = max(vetor)
posicao = vetor.index(maior)

print(f"Vetor: {vetor}")
print(f"Maior elemento: {maior}")
print(f"Posição: {posicao}")

#Exercício 8
notas = []
soma = 0

for i in range(15):
    nota = float(input("Digite a nota: "))
    notas.append(nota)
    soma += nota

media = soma / 15

print(f"Média geral: {media}")


#Exercício 9
vetor = []
negativos = 0
somaPositivos = 0

for i in range(10):
    num = float(input("Digite um número real: "))
    vetor.append(num)

for valor in vetor:
    if valor < 0:
        negativos += 1
    elif valor > 0:
        somaPositivos += valor

print(f"Quantidade de negativos: {negativos}")
print(f"Soma dos positivos: {somaPositivos}")

#Exercício 10
valores = []

for i in range(5):
    num = float(input("Digite um valor: "))
    valores.append(num)

print(f"Valores lidos: {valores}")
print(f"Maior: {max(valores)}")
print(f"Menor: {min(valores)}")
print(f"Média: {sum(valores) / 5}")

#Exercício 11
valores = []

for i in range(5):
    num = float(input("Digite um valor: "))
    valores.append(num)

maior = max(valores)
menor = min(valores)

print(f"Posição do maior: {valores.index(maior)}")
print(f"Posição do menor: {valores.index(menor)}")