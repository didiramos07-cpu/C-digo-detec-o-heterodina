import numpy as np
import time
import random
import matplotlib.pyplot as plt


def calculo_matriz(A, B):
    m, r = A.shape
    r2, n = B.shape
    assert r == r2

    C = np.zeros((m, n))
    for i in range(m):
        for j in range(n):
            for k in range(r):
                C[i, j] += A[i, k] * B[k, j]
    return C

def medida_tempo(tamanho):
    A = np.random.rand(tamanho, tamanho)
    B = np.random.rand(tamanho, tamanho)
    t_inicio = time.time()
    calculo_matriz(A, B)
    t_final = time.time()
    return t_final - t_inicio

tamanho_matriz = [50, 100, 150, 200, 250]
tempo = []

for n in tamanho_matriz:
    tempo.append(medida_tempo(n))


plt.figure(figsize=(8,6))
plt.loglog(tamanho_matriz, tempo, marker='o', label="Calculo matriz")

plt.xlabel("Dimensão da Matriz (n)")
plt.ylabel("Tempo de Execução (s)")
plt.title("Tempo de Execução x Dimensão da Matriz (log-log)")
plt.legend()
plt.grid(True, which="both")
plt.show()