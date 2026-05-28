# -*- coding: utf-8 -*-
"""
ANÁLISE HETERÓDINA AUTOMÁTICA (ROBUSTA E FÍSICA)

Fluxo do código:
1) Leitura do CSV
2) Detecção automática da região heteródina (via C1)
3) Expansão temporal da janela (margem antes/depois)
4) FFT completa do sinal de referência (diagnóstico)
5) FFT robusta (com janela + banda física) → freq_ref
6) Estimativa rápida da fase (para localizar transições)
7) Bins temporais centrados na transição (antes–durante–depois)
8) Demodulação heteródina usando C2 como LO real
9) Cálculo de amplitude e fase
10) Gráficos finais
"""

import numpy as np
import matplotlib.pyplot as plt
import csv

# ========================================================
# 1. LEITURA DO ARQUIVO CSV
# ========================================================

arquivo = "os2.csv"

time, C1, C2 = [], [], []

with open(arquivo, newline='') as csvfile:
    reader = csv.reader(csvfile, delimiter=',')

    for row in reader:
        time.append(float(row[0]))
        C2.append(float(row[4]))   # LO
        C1.append(float(row[3]))   # sinal heteródino

time = np.array(time)
C1 = np.array(C1)
C2 = np.array(C2)

# ========================================================
# GARANTE TEMPO CRESCENTE
# ========================================================

if time[1] < time[0]:
    time = time[::-1]
    C1 = C1[::-1]
    C2 = C2[::-1]

# ========================================================
# PARÂMETROS TEMPORAIS
# ========================================================

dt = np.mean(np.diff(time))
Fs = 1 / dt
N = len(time)

print(f"Amostras totais: {N}")
print(f"Fs: {Fs:.2f} Hz")

# ========================================================
# 2. DETECÇÃO DA REGIÃO HETERÓDINA
# ========================================================

env = np.abs(C1)

window_env = max(int(0.001 * abs(Fs)), 5)

env_smooth = np.convolve(
    env,
    np.ones(window_env)/window_env,
    mode='same'
)

threshold = 0.2 * np.max(env_smooth)

mask_het = env_smooth > threshold

if not np.any(mask_het):
    raise ValueError("Região heteródina não detectada")

idx_start = np.where(mask_het)[0][0]
idx_end   = np.where(mask_het)[0][-1]

# ========================================================
# 3. EXPANSÃO DA JANELA TEMPORAL
# ========================================================

margin_frac = 0.5

margin = int(
    (idx_end - idx_start) * margin_frac
)

idx_start = max(idx_start - margin, 0)
idx_end   = min(idx_end + margin, N-1)

t_fft_start = time[idx_start]
t_fft_end   = time[idx_end]

print("Janela heteródina automática:")

print(f"t_start = {t_fft_start:.6f} s")
print(f"t_end   = {t_fft_end:.6f} s")

# ========================================================
# 4. FFT COMPLETA
# ========================================================

fft_full = np.fft.fft(C2)
freq_full = np.fft.fftfreq(N, dt)

# ordena frequências
idx_sort = np.argsort(freq_full)

freq_full_sorted = freq_full[idx_sort]
fft_full_sorted = np.abs(fft_full[idx_sort])

plt.figure(figsize=(10,5))

plt.plot(
    freq_full_sorted,
    fft_full_sorted,
    label="FFT completa"
)

plt.yscale("log")

plt.xlim(-2e6, 2e6)

plt.xlabel("Frequência (Hz)")
plt.ylabel("|FFT|")

plt.title(
    "FFT completa do sinal LO"
)

plt.legend(loc='upper right')

plt.grid(True)

# ========================================================
# 4.1 FFT POSITIVA LOG-LOG
# ========================================================

mask_pos_full = freq_full > 0

freq_pos = freq_full[mask_pos_full]

fft_pos = np.abs(
    fft_full[mask_pos_full]
)

plt.figure(figsize=(10,5))

plt.loglog(
    freq_pos,
    fft_pos,
    linewidth=1,
    label="FFT positiva"
)

plt.xlim(1e3, 1e6)

plt.ylim(
    np.min(fft_pos)*0.8,
    np.max(fft_pos)
)

plt.xlabel("Frequência (Hz)")
plt.ylabel("|FFT(C2)|")

plt.title(
    "FFT positiva do sinal LO"
)

plt.legend(loc='upper right')

plt.grid(
    True,
    which="both",
    ls="--",
    alpha=0.5
)

# ========================================================
# 5. FFT ROBUSTA PARA freq_ref
# ========================================================

mask = (
    (time >= t_fft_start)
    &
    (time <= t_fft_end)
)

time_cut = time[mask]
C2_cut = C2[mask]

if len(C2_cut) < 10:
    raise ValueError(
        "Janela temporal inválida"
    )

window = np.hanning(len(C2_cut))

fft_vals = np.abs(
    np.fft.fft(C2_cut * window)
)

freqs = np.fft.fftfreq(
    len(C2_cut),
    np.mean(np.diff(time_cut))
)

mask_pos = freqs > 0

freqs = freqs[mask_pos]
fft_vals = fft_vals[mask_pos]

# banda esperada
band = (
    (freqs >= 20e3)
    &
    (freqs <= 40e3)
)

if not np.any(band):
    raise ValueError(
        "Nenhuma frequência encontrada"
    )

freq_ref = freqs[band][
    np.argmax(fft_vals[band])
]

print(
    f"Frequência de referência estimada: "
    f"{freq_ref/1e3:.2f} kHz"
)

# ========================================================
# FFT DA JANELA HETERÓDINA
# ========================================================

plt.figure(figsize=(10,5))

plt.plot(
    freqs/1e3,
    fft_vals,
    label="FFT janela heteródina"
)

plt.axvline(
    freq_ref/1e3,
    color='r',
    linestyle='--',
    label="freq_ref"
)

plt.xlabel("Frequência (kHz)")
plt.ylabel("|FFT|")

plt.title(
    "FFT da janela heteródina"
)

plt.legend(loc='upper right')

plt.grid(True)

# ========================================================
# 6. ESTIMATIVA RÁPIDA DA FASE
# ========================================================

analytic_ref = C2 * np.exp(
    -1j * 2*np.pi*freq_ref * time
)

phase_fast = np.unwrap(
    np.angle(analytic_ref)
)

weight = np.abs(
    np.gradient(phase_fast, time)
)

weight /= np.max(weight)

# ========================================================
# 7. BINS TEMPORAIS
# ========================================================

Nbins = 80

indices_bins = np.linspace(
    idx_start,
    idx_end,
    Nbins,
    dtype=int
)

Time_bins = np.zeros(Nbins)

I = np.zeros(Nbins)
Q = np.zeros(Nbins)

bin_frac = 0.05

bin_half = int(
    bin_frac * (idx_end - idx_start)
)

bin_half = max(bin_half, 10)

# ========================================================
# 8. DEMODULAÇÃO HETERÓDINA
# ========================================================

for i, center in enumerate(indices_bins):

    start = max(center - bin_half, 0)
    end   = min(center + bin_half, N)

    c1 = C1[start:end]

    t_local = time[start:end]

    # osciladores em quadratura
    dx = np.cos(
        2*np.pi*freq_ref * t_local
    )

    dy = np.sin(
        2*np.pi*freq_ref * t_local
    )

    # mistura IQ
    I_mix = c1 * dx
    Q_mix = c1 * dy

    # média temporal
    I[i] = np.mean(I_mix)
    Q[i] = np.mean(Q_mix)

    Time_bins[i] = np.mean(t_local)

# ========================================================
# 9. AMPLITUDE E FASE
# ========================================================

amplitude = np.sqrt(I**2 + Q**2)

phase = np.unwrap(
    np.arctan2(Q, I)
)

# remove offset DC da fase
phase = phase - np.mean(phase)

# fase em unidades de pi
phase_norm = phase / np.pi

# tempo em ms
Time_bins_ms = Time_bins * 1e3

# ========================================================
# 10. GRÁFICOS FINAIS
# ========================================================

plt.figure(figsize=(10,5))

plt.plot(
    Time_bins_ms,
    amplitude,
    'o-',
    label="Amplitude"
)

plt.title("Amplitude óptica demodulada")

plt.xlabel("Tempo (ms)")
plt.ylabel("Amplitude (u.a.)")

plt.legend(loc='upper right')

plt.grid(True)

# --------------------------------------------------------

plt.figure(figsize=(10,5))

plt.plot(
    Time_bins_ms,
    phase_norm,
    'o-',
    label="Fase / π"
)

plt.ylim(-1, 1)

plt.title(
    "Fase normalizada"
)

plt.xlabel("Tempo (ms)")
plt.ylabel("Fase / π")

plt.legend(loc='upper right')

plt.grid(True)

# --------------------------------------------------------

plt.figure(figsize=(10,5))

plt.plot(
    Time_bins_ms,
    phase,
    'o-',
    label="Fase da luz"
)

phase_lim = np.max(np.abs(phase))*1.1

plt.ylim(-phase_lim, phase_lim)

plt.title("Fase da luz (rad)")

plt.xlabel("Tempo (ms)")
plt.ylabel("Fase (rad)")

plt.legend(loc='upper right')

plt.grid(True)

# ========================================================
# 11. VISUALIZAÇÃO GLOBAL DA HETERÓDINA
# ========================================================

fig, axs = plt.subplots(
    3,
    1,
    figsize=(12,8),
    sharex=True
)

# --------------------------------------------------------
# SINAL LO
# --------------------------------------------------------

axs[0].plot(
    time,
    C2 / np.max(np.abs(C2)),
    color='tab:blue',
    label="Sinal de referência"
)

axs[0].axvspan(
    time[idx_start],
    time[idx_end],
    color='gray',
    alpha=0.2
)

axs[0].set_ylabel("Amplitude")
axs[0].set_title("Sinal de referência")

axs[0].grid(True)

# --------------------------------------------------------
# SINAL HETERÓDINO
# --------------------------------------------------------

axs[1].plot(
    time,
    C1 / np.max(np.abs(C1)),
    color='tab:orange',
    label="Sinal heteródino"
)

axs[1].axvspan(
    time[idx_start],
    time[idx_end],
    color='gray',
    alpha=0.2
)

axs[1].set_ylabel("Amplitude")
axs[1].set_title("Sinal heteródino")

axs[1].grid(True)

# --------------------------------------------------------
# OSCILADOR LOCAL
# --------------------------------------------------------

LO_vis = np.cos(
    2 * np.pi * freq_ref * time
)

axs[2].plot(
    time,
    LO_vis,
    color='tab:green',
    label="Oscilador local"
)

axs[2].axvspan(
    time[idx_start],
    time[idx_end],
    color='gray',
    alpha=0.2,
    label="Janela heteródina"
)

axs[2].set_ylabel("Amplitude")
axs[2].set_xlabel("Tempo (s)")

axs[2].set_title(
    "Oscilador local"
)

axs[2].grid(True)

# ========================================================
# LEGENDA ÚNICA
# ========================================================

handles = []
labels = []

for ax in axs:

    h, l = ax.get_legend_handles_labels()

    handles.extend(h)
    labels.extend(l)

fig.legend(
    handles,
    labels,
    loc='upper right',
    bbox_to_anchor=(0.98, 0.98)
)

fig.suptitle(
    "Detecção Heteródina: sinais temporais",
    fontsize=14
)

plt.tight_layout()

# ========================================================
# MOSTRA TODOS OS GRÁFICOS
# ========================================================

plt.show()