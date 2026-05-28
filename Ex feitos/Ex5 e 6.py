import numpy as np
import matplotlib.pyplot as plt

N = 5000
x0 = 0.1
valores_a = [1, 2, 3.2, 3.5, 4]

def mapa_logistico(a, N, x0):
    xs = np.zeros(N)
    xs[0] = x0
    for n in range(1, N):
        xs[n] = a * xs[n-1] * (1 - xs[n-1])
    return xs

plt.figure(figsize=(12, 8))

for i, a in enumerate(valores_a):
    xs = mapa_logistico(a, N, x0)

    #manual
    media_manual = np.sum(xs) / N
    var_manual = np.sum((xs - media_manual)**2) / (N - 1)

    #np
    media_np = np.mean(xs)
    var_np = np.var(xs, ddof=1)

    print(f"a = {a}")
    print(f"  Média (manual) = {media_manual:.6f}, Média (numpy) = {media_np:.6f}")
    print(f"  Variância (manual) = {var_manual:.6f}, Variância (numpy) = {var_np:.6f}\n")
    
    # gráfico ex 6
    plt.subplot(3, 2, i+1)
    plt.plot(xs, lw=0.5)
    plt.title(f"a = {a}")
    plt.xlabel("n")
    plt.ylabel("x_n")
    plt.grid(True)

plt.tight_layout()
plt.show()