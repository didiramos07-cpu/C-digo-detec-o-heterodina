#Lista 1
#Ex 1
import numpy as np
import time
import random
import matplotlib.pyplot as plt

#Função
def calclulo_vetor (n):
    tempo_inicial = time.time()
    a = np.random.rand(n)
    b = np.random.rand(n)
    alpha = np.random.rand()
    beta = np.random.rand()
    c = alpha * a + beta * b
    tempo_final = time.time()
    tempo_total = tempo_final - tempo_inicial
    return c, tempo_total

tamanho_vetor = [10**5, 10**6, 10**7, 10**8]
tempo_execução = []

for n in tamanho_vetor:
    _, tempo = calclulo_vetor(n)
    tempo_execução.append(tempo)

#Gráfico
figura, eixos = plt.subplots(1, 2, figsize=(14, 6))

# Gráfico em escala linear
eixos[0].plot(tamanho_vetor, tempo_execução, 'o-', label='Tamanho de 10⁵ a 10⁸')
eixos[0].set_xlabel('Tamanho do Vetor')
eixos[0].set_ylabel('Tempo de Execução (s)')
eixos[0].set_title('Gráfico em Escala Linear')
eixos[0].grid(True)
eixos[0].legend()

# Gráfico em escala log-log
eixos[1].loglog(tamanho_vetor, tempo_execução, 'o-', label='Tamanho de 10⁵ a 10⁸')
eixos[1].set_xlabel('Tamanho do Vetor')
eixos[1].set_ylabel('Tempo de Execução (s)')
eixos[1].set_title('Gráfico em Escala Log-Log')
eixos[1].grid(True)
eixos[1].legend()

plt.tight_layout()  # Ajusta a disposição dos elementos
plt.show()
