import numpy as np
import matplotlib.pyplot as plt
from scipy.fft import fft, fftshift
from scipy.signal import butter, filtfilt

# -------------------------------------------------
# Continuous-time signal (high-resolution)
# -------------------------------------------------
fs_ct = 5000  # "continuous-time" sampling rate
t = np.linspace(0, 1, fs_ct)
x_ct = np.sin(2*np.pi*5*t) + 0.5*np.sin(2*np.pi*12*t)

# -------------------------------------------------
# Anti-aliasing filter
# -------------------------------------------------
def anti_alias_filter(x, fs, cutoff):
    wn = cutoff / (fs / 2)
    b, a = butter(6, wn, btype='low')
    return filtfilt(b, a, x)

# -------------------------------------------------
# Sampling & reconstruction
# -------------------------------------------------
def sample_signal(x, fs_target):
    step = int(fs_ct / fs_target)
    return x[::step], fs_target

def sinc_reconstruct(x_dt, fs, t):
    Ts = 1/fs
    n = np.arange(len(x_dt)) * Ts
    xr = np.zeros_like(t)
    for k in range(len(n)):
        xr += x_dt[k] * np.sinc((t - n[k]) / Ts)
    return xr

def plot_spectrum(x, fs, title):
    N = len(x)
    X = fftshift(fft(x))
    f = np.linspace(-fs/2, fs/2, N)
    plt.plot(f, np.abs(X))
    plt.title(title)
    plt.xlabel("Frequency (Hz)")
    plt.ylabel("Magnitude")
    plt.grid()

# -------------------------------------------------
# BELOW-NYQUIST CASE (fs = 15 Hz)
# -------------------------------------------------
fs = 15

# Without anti-aliasing
x_dt_noaa, _ = sample_signal(x_ct, fs)
xr_noaa = sinc_reconstruct(x_dt_noaa, fs, t)

# With anti-aliasing
cutoff = fs / 2 * 0.9
x_filt = anti_alias_filter(x_ct, fs_ct, cutoff)
x_dt_aa, _ = sample_signal(x_filt, fs)
xr_aa = sinc_reconstruct(x_dt_aa, fs, t)

# -------------------------------------------------
# Time-domain comparison
# -------------------------------------------------
plt.figure(figsize=(12,4))
plt.plot(t, x_ct, label="Original CT")
plt.plot(t, xr_noaa, '--r', label="Reconstructed (No AA Filter)")
plt.plot(t, xr_aa, '--g', label="Reconstructed (With AA Filter)")
plt.legend()
plt.title("Effect of Anti-Aliasing Filter (fs = 15 Hz)")
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.grid()
plt.savefig("anti_aliasing_time_comparison.png",
            dpi=300, bbox_inches="tight")
plt.show()

# -------------------------------------------------
# Frequency-domain comparison
# -------------------------------------------------
plt.figure(figsize=(12,4))
plt.subplot(1,2,1)
plot_spectrum(x_dt_noaa, fs, "Spectrum without Anti-Aliasing")

plt.subplot(1,2,2)
plot_spectrum(x_dt_aa, fs, "Spectrum with Anti-Aliasing")
plt.tight_layout()
plt.savefig("anti_aliasing_spectrum_comparison.png",
            dpi=300, bbox_inches="tight")
plt.show()