# Librerías externas
from pyedflib import highlevel
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import welch, spectrogram, get_window, stft
import tkinter as tk

# Librerías locales
from readEDF import *
from dataframes import *
from fft import *
from parte2 import *

# PSD
def calculate_psd(signal, sample_rate):
    fourier_transform = np.fft.fft(signal)
    N = len(fourier_transform)
    
    psd = (np.abs(fourier_transform)) ** 2 / (N * sample_rate)
    
    frequencies = np.fft.fftfreq(N, 1/sample_rate)
    
    positive_freq_indices = frequencies >= 0
    frequencies = frequencies[positive_freq_indices]
    psd = np.array(psd)[positive_freq_indices]

    return frequencies, psd

def plot_psd(df, sample_rate, channel, description):
    signal = df[channel]
    frequencies, psd = calculate_psd(signal, sample_rate)

    plt.figure(figsize=(12, 8))
    plt.plot(frequencies, psd)
    plt.title(f'PSD de la señal {description}, canal: {channel}')
    plt.xlabel('Frecuencia (Hz)')
    plt.ylabel('Densidad Espectral de Potencia')
    plt.grid(True)
    plt.show()

# Periodograma
def estimate_psd(signal, sample_rate):
    nperseg = min(256, len(signal))
    f, Pxx = welch(signal, fs=sample_rate, nperseg=nperseg)
    return f, Pxx

def plot_periodogram(df, sample_rate, channel, description): 
    signal = df[channel]
    
    fig, ax = plt.subplots(1, 1, figsize=(14, 6))
    fig.suptitle(f'Periodograma de {channel}, {description}', fontsize=16)
    
    # PSD
    f, Pxx = estimate_psd(signal, sample_rate)
    # Graficar PSD
    ax.semilogy(f, Pxx)
    ax.set_xlabel('Frecuencia (Hz)')
    ax.set_ylabel('Densidad Espectral de Potencia')
    ax.grid(True)

    plt.tight_layout(rect=[0, 0, 1, 0.95])
    plt.show()