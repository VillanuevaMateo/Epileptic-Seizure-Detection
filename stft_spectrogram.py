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
from parte2 import *


def plot_stft(df, sample_rate, channel_name, description, frequency_ranges):
    signal = df[channel_name]
    f, t, Zxx = stft(signal, sample_rate)
    
    plt.figure(figsize=(10, 6))
    colors = ['b','g','orange','r','purple']

    for i in range(len(frequency_ranges)):
        label, (fmin, fmax) = frequency_ranges[i]
        mask = (f >= fmin) & (f <= fmax)
        Zxx_band = Zxx[mask, :]
        
        plt.plot(t, np.mean(np.abs(Zxx_band), axis=0), color=colors[i], alpha=0.8, label=f'{label}')
        i+=1
    
    plt.title(f'STFT de la señal {description}, {channel_name}', fontsize=16)
    plt.xlabel('Tiempo (s)')
    plt.ylabel('Magnitud')
    plt.legend()
    plt.grid(True)
    plt.show()

# Espectogramas 
def compute_spectrogram(signal, sample_rate, window_type):
    max_window_size = len(signal)
    window_size = min(256, max_window_size)

    if window_type == 'rectangular':
        window = 'boxcar'
    elif window_type == 'hamming':
        window = 'hamming'
    elif window_type == 'blackman-harris':
        window = 'blackmanharris'

    if len(signal) < window_size:
        window_size = len(signal)

    window = get_window(window, window_size)
    noverlap = int(window_size / 2)

    f, t, Sxx = spectrogram(signal, fs=sample_rate, window=window, noverlap=noverlap, nperseg=window_size)
    
    return f, t, Sxx

def plot_spectrograms(df, sample_rate, channel, description, f_ranges, window_type):
    signal = df[channel]
    fig, axs = plt.subplots(1, len(f_ranges), figsize=(20, 5))
    fig.suptitle(f'Espectrograma para {channel}, {description}', fontsize=16)
    
    for i in range(len(f_ranges)):
        band, (fmin, fmax) = f_ranges[i]
        f, t, Sxx= compute_spectrogram(signal, sample_rate, window_type)

        mask = (f >= fmin) & (f <= fmax)
        f_band = f[mask]
        Sxx_band = Sxx[mask, :]
        
        ax = axs[i]
        im = ax.pcolormesh(t, f_band, 10 * np.log10(Sxx_band), shading='gouraud')
        ax.set_title(band)
        ax.set_xlabel('Tiempo (s)')
        ax.set_ylabel('Frecuencia (Hz)')
        fig.colorbar(im, ax=ax, orientation='vertical')
    
    plt.tight_layout(rect=[0, 0, 1, 0.95])
    plt.show()

    
