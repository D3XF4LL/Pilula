def simularCrescimento(populacao, taxa, limite):
    anos = 0
    while populacao <= limite:
        populacao = populacao * (1 + taxa)
        anos += 1
    return anos

#main
p = float(input('População inicial: '))
t = float(input('Taxa (%): '))
l = float(input('Limite: '))

print(f'anos= {simularCrescimento(p, t, l)}')