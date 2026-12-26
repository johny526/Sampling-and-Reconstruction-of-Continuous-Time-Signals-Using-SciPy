import numpy as np
import matplotlib.pyplot as plt
from scipy.fft import fft, fftshift

# -------------------------------------------------
# Continuous-time signal
# -------------------------------------------------
t = np.linspace(0, 1, 5000)
x_ct = np.sin(2*np.pi*5*t) + 0.5*np.sin(2*np.pi*12*t)

# -------------------------------------------------
# Utility functions
# -------------------------------------------------
def sample_signal(fs):
    Ts = 1/fs
    n = np.arange(0, 1, Ts)
    x_dt = np.sin(2*np.pi*5*n) + 0.5*np.sin(2*np.pi*12*n)
    return n, x_dt

def sinc_reconstruct(n, x_dt, t, fs):
    Ts = 1/fs
    xr = np.zeros_like(t)
    for k in range(len(n)):
        xr += x_dt[k] * np.sinc((t - n[k]) / Ts)
    return xr

def plot_spectrum(x, fs, title):
    N = len(x)
    X = fftshift(fft(x))
    f = np.linspace(-fs/2, fs/2, N)
    plt.plot(f, np.abs(X))
    plt.xlabel("Frequency (Hz)")
    plt.ylabel("Magnitude")
    plt.title(title)
    plt.grid()

# -------------------------------------------------
# Plot CT signal
# -------------------------------------------------
plt.figure(figsize=(10,4))
plt.plot(t, x_ct)
plt.title("Continuous-Time Signal x(t)")
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.grid()
plt.show()

# -------------------------------------------------
# Sampling cases
# -------------------------------------------------
sampling_cases = {
    "Above Nyquist (fs = 50 Hz)": 50,
    "At Nyquist (fs = 24 Hz)": 24,
    "Below Nyquist (fs = 15 Hz)": 15
}

for label, fs in sampling_cases.items():
    n, x_dt = sample_signal(fs)
    xr = sinc_reconstruct(n, x_dt, t, fs)

    # ---- Time domain plots ----
    plt.figure(figsize=(12,4))
    plt.plot(t, x_ct, label="Original CT signal")
    plt.stem(n, x_dt, linefmt='r-', markerfmt='ro',
             basefmt='k-', label="Sampled DT signal")
    plt.plot(t, xr, '--g', label="Reconstructed signal")
    plt.title(f"Time Domain: {label}")
    plt.xlabel("Time (s)")
    plt.ylabel("Amplitude")
    plt.legend(loc="upper right")
    plt.grid()
    plt.savefig("continuous_time_signal.png",
                dpi=300, bbox_inches="tight")
    if fs == 50:
        filename = "above_nyquist_time.png"
    elif fs == 24:
        filename = "at_nyquist_time.png"
    else:
        filename = "below_nyquist_time.png"

    plt.savefig(filename, dpi=300, bbox_inches="tight")
    plt.show()

    # ---- Frequency domain plots ----
    plt.figure(figsize=(12,4))
    plt.subplot(1,2,1)
    plot_spectrum(x_ct, 5000, "CT Signal Spectrum")

    plt.subplot(1,2,2)
    plot_spectrum(x_dt, fs, f"DT Signal Spectrum (fs = {fs} Hz)")

    plt.tight_layout()
    if fs == 50:
        filename = "above_nyquist_frequency.png"
    elif fs == 24:
        filename = "at_nyquist_frequency.png"
    else:
        filename = "below_nyquist_frequency.png"

    plt.savefig(filename, dpi=300, bbox_inches="tight")
    plt.show()