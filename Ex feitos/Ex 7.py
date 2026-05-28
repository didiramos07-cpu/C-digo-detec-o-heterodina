import numpy as np
import matplotlib.pyplot as plt

def mapa_logistico(a, x):
    return a * x * (1 - x)

valores_a = np.linspace(2.5, 4.0, 10000)
n_iteracoes = 1000
n_descarte = 200
x0 = 0.5

X, A = [], []

for a in valores_a:
    x = x0

    for _ in range(n_descarte):
        x = mapa_logistico(a, x)
    
    for _ in range(n_iteracoes - n_descarte):
        x =  mapa_logistico(a, x)

        X.append(x)
        A.append(a)
        
plt.figure(figsize=(10, 6))
plt.scatter(A, X, s=0.1, color="purple")  # Pontinhos pequenos
plt.title("Diagrama de Bifurcações do Mapa Logístico")
plt.xlabel("a")
plt.ylabel("x")
plt.show()