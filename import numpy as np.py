import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import LogNorm

# Parâmetros experimentais simulados
detuning = np.linspace(-10, 10, 200)   # Δc (MHz)
pump = np.linspace(0, 5, 150)          # Potência do bombeio (V)

# Malhas 2D
X, Y = np.meshgrid(pump, detuning)

# Simulação da intensidade intracavitada (|α|²)
# Pico de ressonância quando Δc ≈ f(pump)
resonance_center = 3*np.tanh(Y/5)      # deslocamento do pico com Δc
intensity = np.exp(-((X - resonance_center)**2) / 0.2)  # gaussiano
intensity += 0.05*np.random.rand(*intensity.shape)       # ruído leve

# Simulação da fase — muda rapidamente perto da ressonância
phase = np.arctan2(Y - resonance_center, 0.5)
phase = phase / np.pi  # normaliza entre -1 e 1

# ----- Plot -----
fig, ax = plt.subplots(1, 2, figsize=(10, 4))

# Mapa 1: Amplitude
im1 = ax[0].pcolormesh(X, Y, intensity*1e3, cmap="magma", norm=LogNorm(vmin=1e-1))
ax[0].set_title("Amplitude (|α|²)")
ax[0].set_xlabel("Transverse Pump (V)")
ax[0].set_ylabel("Cavity Detuning Δc (MHz)")
fig.colorbar(im1, ax=ax[0], label="Intensidade (a.u.)")

# Mapa 2: Fase
im2 = ax[1].pcolormesh(X, Y, phase, cmap="RdBu", vmin=-1, vmax=1)
ax[1].set_title("Fase (φ/π)")
ax[1].set_xlabel("Transverse Pump (V)")
ax[1].set_ylabel("Cavity Detuning Δc (MHz)")
fig.colorbar(im2, ax=ax[1], label="Fase (φ/π)")

plt.tight_layout()
plt.show()