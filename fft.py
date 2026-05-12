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