import numpy as np
import matplotlib.pyplot as plt

g = 9.8 

def trajetoria(vel, ang):
    theta = np.radians(ang)


    v0x = vel * np.cos(theta)
    v0y = vel * np.sin(theta)

    t_trajeto = 2 * v0y / g

    t = np.linspace(0, t_trajeto, 200)

    x = v0x * t
    y = v0y * t - 0.5 * g * t**2

    return x, y
#valores angulo / vel

valores =  [
    (20, 30),   
    (45, 30),
    (60, 30),
    (45, 40),
    (45, 50)
]
plt.figure(figsize=(10,6))

for angulo, v in valores:
    x, y = trajetoria(v, angulo)
    plt.plot(x, y, label=f"{angulo}° , {v} m/s")

plt.title("Trajetórias da bala de canhão")
plt.xlabel("Distância (m)")
plt.ylabel("Altura (m)")
plt.legend()
plt.grid(True)
plt.show()
