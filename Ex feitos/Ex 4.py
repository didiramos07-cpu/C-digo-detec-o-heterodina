import numpy as np
import matplotlib.pyplot as plt

# Função para calcular pi pela série de Leibniz
def pi_leibniz(N):
    soma = 0.0
    for k in range(N):
        soma += (-1)**k / (2*k + 1)
    return 4 * soma

# Número de termos
Ns = np.logspace(1, 6, 50, dtype=int)  # de 10 até 1e6 em escala log

pi_real = np.pi
erros = []

for N in Ns:
    approx = pi_leibniz(N)
    erros.append(abs(pi_real - approx))

# --- Gráfico em escala linear ---
plt.figure(figsize=(12,5))

plt.subplot(1,2,1)
plt.plot(Ns, erros, marker="o")
plt.xlabel("N (número de termos)")
plt.ylabel("|π - π_N|")
plt.title("Erro da série de Leibniz (escala linear)")
plt.grid(True)

# --- Gráfico em escala log-log ---
plt.subplot(1,2,2)
plt.loglog(Ns, erros, marker="o")
plt.xlabel("N (número de termos)")
plt.ylabel("|π - π_N|")
plt.title("Erro da série de Leibniz (escala log-log)")
plt.grid(True, which="both")

plt.tight_layout()
plt.show()