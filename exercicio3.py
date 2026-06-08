palavras = ['python', 'lista', 'programação', 'código', 'loop', 'função']
numeros = list(range(1, 21))

# 1
quadrados = [x**2 for x in range(1, 11)]
print("Quadrados:", quadrados)

# 2
pares = [n for n in numeros if n % 2 == 0]
print("Pares:", pares)

# 3
tamanhos = [len(palavra) for palavra in palavras]
print("Comprimento das palavras:", tamanhos)

# 4
maiusculas = [palavra.upper() for palavra in palavras if len(palavra) > 5]
print("Mais de 5 letras em maiúsculas:", maiusculas)

# 5
tuplas = [(n, n**2) for n in range(1, 6)]
print("Tuplas:", tuplas)