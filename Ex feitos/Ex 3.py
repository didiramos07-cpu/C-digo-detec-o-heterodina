import numpy as np
import matplotlib.pyplot as plt

def pontos_triangulos(n, seed=None):
    rng = np.random.default_rng(seed)
    u = rng.random(n)
    v = rng.random(n)

    # Reflexão 
    mask = (u + v) > 1
    u[mask] = 1 - u[mask]
    v[mask] = 1 - v[mask]

    return np.column_stack((u, v))

n_pontos = [50, 500, 5000]

for n in n_pontos:
    pontos = pontos_triangulos(n, seed=None)

    plt.figure(figsize=(6,6))
    plt.scatter(pontos[:, 0], pontos[:, 1], s=10, color="purple")

    #definir região
    eixo_x = [0, 1, 0, 0]
    eixo_y = [0, 0, 1, 0]
    plt.plot(eixo_x, eixo_y, color="blue")

    
    plt.title(f"Pontos gerados (n={n})")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.axis("equal")
    plt.grid(alpha=0.3)
    plt.show()