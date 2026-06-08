# Tabela de notas: cada sublista = [nome, nota1, nota2, nota3]
turma = [
    ['Alice', 8.0, 7.5, 9.0],
    ['Bruno', 6.5, 7.0, 8.0],
    ['Carla', 9.5, 9.0, 9.5],
    ['Diego', 5.0, 6.0, 5.5],
    ['Elena', 7.0, 8.5, 7.5],
]

# 1
print("Média dos alunos:")
for aluno in turma:
    nome = aluno[0]
    media = sum(aluno[1:]) / 3
    print(f"{nome}: {media:.2f}")

# 2
melhor_aluno = ""
maior_media = 0

for aluno in turma:
    media = sum(aluno[1:]) / 3

    if media > maior_media:
        maior_media = media
        melhor_aluno = aluno[0]

print(f"\nAluno com maior média: {melhor_aluno} ({maior_media:.2f})")

# 3
aprovados = []
reprovados = []

for aluno in turma:
    media = sum(aluno[1:]) / 3

    if media >= 6.0:
        aprovados.append(aluno[0])
    else:
        reprovados.append(aluno[0])

print("\nAprovados:", aprovados)
print("Reprovados:", reprovados)

# 4
medias = [sum(aluno[1:]) / 3 for aluno in turma]
media_geral = sum(medias) / len(medias)

print(f"\nMédia geral da turma: {media_geral:.2f}")

# 5
turma.append(['Felipe', 8.0, 7.5, 8.5])

ranking = sorted(
    turma,
    key=lambda aluno: sum(aluno[1:]) / 3,
    reverse=True
)

print("\nRanking da turma:")
for posicao, aluno in enumerate(ranking, start=1):
    media = sum(aluno[1:]) / 3
    print(f"{posicao}º - {aluno[0]}: {media:.2f}")