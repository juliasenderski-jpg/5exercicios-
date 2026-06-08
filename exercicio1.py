frutas = ['maçã', 'banana', 'laranja', 'uva', 'melancia']
numeros = [10, 25, 3, 47, 8, 15, 30]

# 1
print("Primeiro elemento (sem índice negativo):", frutas[0])
print("Último elemento (sem índice negativo):", frutas[len(frutas) - 1])

print("Primeiro elemento:", frutas[0])
print("Último elemento (índice negativo):", frutas[-1])

# 2
frutas.append('morango')
frutas.insert(2, 'kiwi')

# 3
frutas.remove('banana')

print("Lista de frutas:", frutas)

# 4
print("Números maiores que 15:")
for numero in numeros:
    if numero > 15:
        print(numero)

# 5
print("Ordem crescente:", sorted(numeros))
print("Ordem decrescente:", sorted(numeros, reverse=True))