# Librerías externas
from pyedflib import highlevel
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import welch, spectrogram, get_window, stft
import tkinter as tk

# Librerías locales
from readEDF import *   

def edf_to_dataframe(file_path):
    signals, signal_headers, header = highlevel.read_edf(file_path)
    df = pd.DataFrame(signals).T
    df.columns = [signal_header['label'] for signal_header in signal_headers]
    return df, signals

def dataFrameSegmented(df):
    sample_rate, channels, files = getEDFSummary("chb05-summary.txt")
    start_time_crisis = files[0]['Seizure Start Time']
    end_time_crisis = files[0]['Seizure End Time']

    time_2_min_before_crisis = start_time_crisis - 120
    start_index = int(time_2_min_before_crisis * sample_rate)
    end_index = int(start_time_crisis * sample_rate)
    df_before = df.iloc[start_index:end_index, :]

    start_index = int(start_time_crisis * sample_rate)
    end_index = int(end_time_crisis * sample_rate)
    df_during = df.iloc[start_index:end_index, :]

    time_2_min_after_crisis = end_time_crisis + 120
    start_index = int(end_time_crisis * sample_rate)
    end_index = int(time_2_min_after_crisis * sample_rate)
    df_after = df.iloc[start_index:end_index, :]

    time_2_min_before_crisis = start_time_crisis - 120
    time_2_min_after_crisis = end_time_crisis + 120
    start_index = int(time_2_min_before_crisis * sample_rate)
    end_index = int(time_2_min_after_crisis * sample_rate)
    df = df.iloc[start_index:end_index, :]
    
    return df_before, df_during, df_after, df

file_path = "chb05_06.edf"
df, signals = edf_to_dataframe(file_path)
df_before, df_during, df_after, df = dataFrameSegmented(df)
sample_rate, channels, files = getEDFSummary("chb05-summary.txt")
start_time = files[0]['Seizure Start Time']
end_time = files[0]['Seizure End Time']
print(f"Tiempo inicio crisis: {start_time}, Tiempo final crisis: {end_time}")