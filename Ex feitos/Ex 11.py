import numpy as np
import matplotlib.pyplot as plt

passos = 1000
trajetos = 5
delta = 1    

plt.figure(figsize=(8, 8))

for i in range(trajetos):

    x, y = 0, 0
    xs = [x]
    ys = [y]

     # 0=direita, 1=esquerda, 2=cima, 3=baixo
    for _ in range(passos):
        direcao = np.random.randint(4)
        if direcao == 0:
            x += delta 
        elif direcao == 1:
            x -= delta
        elif direcao == 2:
            y += delta
        else:
            y -= delta

        xs.append(x)
        ys.append(y)

    plt.plot(xs, ys, alpha=0.7, label=f"Trajetória {i+1}")

    plt.scatter(xs[0], ys[0], c="green", marker="o", s=50)

    plt.scatter(xs[-1], ys[-1], c="red", marker="x", s=70)    

plt.title(f"{trajetos} passeios aleatórios de {passos} passos")
plt.xlabel("x")
plt.ylabel("y")
plt.axis("equal")
plt.legend()
plt.grid(True)
plt.show()


