import numpy as np
import matplotlib.pyplot as plt

def poligono(pontos): 

    #cordenadas 
    x = pontos[:, 0]
    y = pontos[:, 1]

    #ligação pontos
    x = np.append(x, x[0])
    y = np.append(y, y[0])




    plt.figure(figsize=(6,6))
    plt.plot(x, y, 'b-', linewidth=2)   # linhas azuis
    plt.plot(x, y, 'ro')                # pontos vermelhos
    plt.title("poligono")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.axis("equal")
    plt.grid(True)
    plt.show()


pontos = np.loadtxt("meuarquivo.txt")

poligono(pontos)