notas = [7.5, 8.0, 6.0, 9.5, 5.5, 8.5, 7.0, 9.0, 6.5, 8.0]
nomes = ['Carlos', 'Ana', 'Bruno', 'Ana', 'Diego', 'Ana', 'Bruno']

# 1
media = sum(notas) / len(notas)
print(f"Média: {media:.2f}")

# 2
print("Maior nota:", max(notas))
print("Menor nota:", min(notas))

acima_media = sum(1 for nota in notas if nota > media)
print("Alunos acima da média:", acima_media)

# 3
print("Quantidade de 'Ana':", nomes.count('Ana'))

# 4
print("Primeiro índice de Bruno:", nomes.index('Bruno'))

# 5
nomes_sem_repeticao = []

for nome in nomes:
    if nome not in nomes_sem_repeticao:
        nomes_sem_repeticao.append(nome)

print("Sem repetição:", nomes_sem_repeticao)notas = [7.5, 8.0, 6.0, 9.5, 5.5, 8.5, 7.0, 9.0, 6.5, 8.0]
nomes = ['Carlos', 'Ana', 'Bruno', 'Ana', 'Diego', 'Ana', 'Bruno']

# 1
media = sum(notas) / len(notas)
print(f"Média: {media:.2f}")

# 2
print("Maior nota:", max(notas))
print("Menor nota:", min(notas))

acima_media = sum(1 for nota in notas if nota > media)
print("Alunos acima da média:", acima_media)

# 3
print("Quantidade de 'Ana':", nomes.count('Ana'))

# 4
print("Primeiro índice de Bruno:", nomes.index('Bruno'))

# 5
nomes_sem_repeticao = []

for nome in nomes:
    if nome not in nomes_sem_repeticao:
        nomes_sem_repeticao.append(nome)

print("Sem repetição:", nomes_sem_repeticao)