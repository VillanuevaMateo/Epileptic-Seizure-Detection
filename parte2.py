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
from psd_periodogram import *
from stft_spectrogram import *

# FFTs
def fft(signal, sample_rate):
    N = len(signal)
    X = np.fft.fft(signal)
    mag = np.abs(X)
    f = np.fft.fftfreq(N, 1/sample_rate)
    return f, mag, N, X

def plot_fft(df, channel, fs, description):
    signal = df[channel]
    f, mag, N, X = fft(signal, fs)

    plt.figure(figsize=(12, 7))
    plt.plot(f[:N // 2], mag[:N // 2])
    plt.xlabel('Frecuencia (Hz)')
    plt.ylabel('Magnitud')
    plt.title(f'FFT para canal {channel}, {description}')
    plt.grid(True)
    plt.show()

def plot_stft(df, sample_rate, channel_name, description, frequency_ranges,start_time=0):
    signal = df[channel_name]
    f, t, Zxx = stft(signal, sample_rate, window='blackmanharris', noverlap=128)
    t = t + start_time 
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

# Espectrogramas 
def compute_spectrogram(signal, sample_rate, window_type, noverlap):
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
    # noverlap = int(window_size / 2)
    print(noverlap)

    f, t, Sxx = spectrogram(signal, fs=sample_rate, window=window, noverlap=noverlap, nperseg=window_size)
    
    return f, t, Sxx

def plot_spectrograms(df, sample_rate, channel, description, f_ranges, window_type, noverlap, start_time=0):
    signal = df[channel]
    fig, axs = plt.subplots(1, len(f_ranges), figsize=(20, 5))
    fig.suptitle(f'Espectrograma para {channel}, {description}', fontsize=16)
    
    for i in range(len(f_ranges)):
        band, (fmin, fmax) = f_ranges[i]
        f, t, Sxx= compute_spectrogram(signal, sample_rate, window_type, noverlap)
        t = t + start_time 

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

# PSD
def calculate_psd(signal, sample_rate):
    fourier_transform = np.fft.fft(signal)
    N = len(fourier_transform)
    
    psd = [(np.abs(value)) ** 2 / (N * sample_rate) for value in fourier_transform]
    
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
    f, Pxx = welch(signal, fs=sample_rate, window='hamming', nperseg=nperseg, noverlap=128)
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

f_ranges = [
    ('Delta', (0, 4)),
    ('Theta', (4, 8)),
    ('Alpha', (8, 12)),
    ('Beta', (12, 30)),
    ('Gamma', (30, 64))
]

CH = 'F3-C3'

# plot_fft(df_before, CH, sample_rate, 'Antes')
# plot_fft(df_during, CH, sample_rate, 'Durante')
# plot_fft(df_after, CH, sample_rate, 'Después')
# plot_fft(df, CH, sample_rate, 'Total')

# plot_psd(df_before, sample_rate, CH, 'Antes')
# plot_psd(df_during, sample_rate, CH, 'Durante')
# plot_psd(df_after, sample_rate, CH, 'Después')
# plot_psd(df, sample_rate, CH, 'Total')

# plot_periodogram(df_before, sample_rate, CH, 'Antes')
# plot_periodogram(df_during, sample_rate, CH, 'Durante')
# plot_periodogram(df_after, sample_rate, CH, 'Después')
# plot_periodogram(df, sample_rate, CH, 'Total')


# plot_stft(df_during, sample_rate, CH, 'Durante', f_ranges, start_time=start_time)
# plot_stft(df_before, sample_rate, CH, 'Antes', f_ranges, start_time=start_time - 120)
# plot_stft(df_after, sample_rate, CH, 'Después', f_ranges, start_time=end_time)
# plot_stft(df, sample_rate, CH, 'Total', f_ranges, start_time=start_time - 120)

# plot_stft(df_before, sample_rate, CH, 'Antes', f_ranges)
# plot_stft(df_during, sample_rate, CH, 'Durante', f_ranges)
# plot_stft(df_after, sample_rate, CH, 'Después', f_ranges)
# plot_stft(df, sample_rate, CH, 'Total', f_ranges)

# plot_spectrograms(df_before, sample_rate, CH,'Antes', f_ranges, 'blackman-harris',128,start_time=start_time - 120)
# plot_spectrograms(df_during, sample_rate, CH, 'Durante', f_ranges, 'blackman-harris',128,start_time=start_time)
# plot_spectrograms(df_after, sample_rate, CH, 'Después', f_ranges, 'blackman-harris',128,start_time=end_time)
# plot_spectrograms(df, sample_rate, CH, 'Total', f_ranges, 'blackman-harris',128,start_time=start_time - 120)


# def main():
#     window_types = ['hamming', 'blackman-harris', 'rectangular']
#     overlaps = [0, 64, 128]
#     segments = [
#         ('Antes', df_before),
#         ('Durante', df_during),
#         ('Después', df_after),
#         ('Total', df)
#     ]

#     for w in window_types:
#         for ov in overlaps:
#             for label, df_segment in segments:
#                 print(f"Generando espectrograma para {label} - ventana: {w}, overlap: {ov}")
#                 plot_spectrograms(df_segment, sample_rate, CH, f"{label} - {w} - overlap {ov}", f_ranges, w, ov)

# main() 

def get_band_time_magnitudes(df, sample_rate, channel, frequency_ranges):
    signal = df[channel]
    f, t, Zxx = stft(signal, sample_rate, window='blackmanharris', noverlap=128)

    # Extraemos magnitudes en el tiempo por cada banda
    band_time_series = {}

    for label, (fmin, fmax) in frequency_ranges:
        mask = (f >= fmin) & (f <= fmax)
        Zxx_band = Zxx[mask, :]
        magnitudes = np.mean(np.abs(Zxx_band), axis=0)  # promedio por ventana temporal
        band_time_series[label] = magnitudes

    return band_time_series



def scatterplot_multiple_segments(df_before, df_during, df_after, sample_rate, channel):
    f_ranges = [('Delta', (0, 4)), ('Theta', (4, 8))]

    before = get_band_time_magnitudes(df_before, sample_rate, channel, f_ranges)
    during = get_band_time_magnitudes(df_during, sample_rate, channel, f_ranges)
    after = get_band_time_magnitudes(df_after, sample_rate, channel, f_ranges)

    plt.figure(figsize=(8, 6))

    plt.scatter(before['Delta'], before['Theta'], color='blue', alpha=0.5, label='Antes')
    plt.scatter(during['Delta'], during['Theta'], color='red', alpha=0.5, label='Durante')
    plt.scatter(after['Delta'], after['Theta'], color='green', alpha=0.5, label='Después')

    plt.xlabel('Magnitud en banda Delta')
    plt.ylabel('Magnitud en banda Theta')
    plt.title('Comparación temporal Delta vs Theta')
    plt.legend()
    plt.grid(True)
    plt.show()


scatterplot_multiple_segments(df_before, df_during, df_after, sample_rate, CH)
