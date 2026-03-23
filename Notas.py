notas=[]
pesos=[]
somapon = 0
media = input('Qual o tipo da média a ser calculada?\nDigite "s" para média simples ou "p" para ponderada:  ')
if media == 's':
    q = int(input('Insira a quantidade de notas: '))
    for i in range(q):
        nota = float((input(f'Insira a {i + 1}° nota: ')))
        notas.append(nota)
    sum(notas)
    print(f'Suas notas foram: {notas}\nSua média: {sum(notas)/q:.2f}')
if media == 'p':
    q = int(input('Insira a quantidade de notas: '))
    for i in range(q):
        nota = float((input(f'Insira a {i + 1}° nota: ')))
        notas.append(nota)
    for i in range(q):
        peso = float((input(f'Insira o peso da {i + 1}° nota: ')))
        pesos.append(peso)
        somapon += notas[i]*pesos[i]
    mediapon = somapon/sum(pesos)
    print(f'Suas notas e pesos respectivos foram {notas} {pesos}\n média final: {mediapon:.2f}')

else:
    print("Caractere inválido")