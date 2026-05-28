def comparar(s1, s2):
    t1 = len(s1)
    t2 = len(s2)

    menor_comprimento = min(t1, t2)

    iguais = 0
    for i in range(menor_comprimento):
        if s1[i] == s2[i]:
            iguais += 1

    return t1, t2, iguais

a = 'Salsa'
b = 'Soltar'

t1, t2, iguais = comparar(a, b)
print(f"Tamanho de '{a}': {t1}")
print(f"Tamanho de '{b}': {t2}")
print(f"Número de caracteres iguais: {iguais}")