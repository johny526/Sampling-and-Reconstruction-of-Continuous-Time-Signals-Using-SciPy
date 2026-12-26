

# Sampling and Reconstruction of Continuous-Time Signals Using SciPy



## Project Overview



This project demonstrates the sampling and reconstruction of continuous-time signals using Python, NumPy, Matplotlib and SciPy.



The project investigates the Nyquist sampling theorem, aliasing, sinc interpolation and the importance of anti-aliasing filters in digital signal processing.



A continuous-time signal is approximated using a high-resolution discrete-time signal containing two sinusoidal frequency components of 5 Hz and 12 Hz.



## Objectives



- Generate a continuous-time signal using a high-resolution time vector.

- Study sampling above, at and below the Nyquist rate.

- Reconstruct sampled signals using sinc interpolation.

- Analyse signals in the time and frequency domains.

- Demonstrate the effect of aliasing.

- Design and implement a Butterworth anti-aliasing filter.

- Compare reconstruction with and without anti-aliasing filtering.



## Mathematical Model



The original signal is:



x(t) = sin(2π × 5t) + 0.5 sin(2π × 12t)



The highest frequency component is:



fmax = 12 Hz



According to the Nyquist sampling theorem, the Nyquist rate is:



fs = 2 × fmax = 24 Hz



## Sampling Cases



| Sampling condition | Sampling frequency | Expected behaviour |

|---|---:|---|

| Above Nyquist rate | 50 Hz | Reconstruction without spectral overlap |

| At Nyquist rate | 24 Hz | Critical sampling |

| Below Nyquist rate | 15 Hz | Aliasing occurs |



## Methodology



### 1. Signal Generation



A high-resolution signal is generated over a duration of one second using NumPy.



### 2. Sampling



The original signal is sampled at three different sampling frequencies:



- 50 Hz

- 24 Hz

- 15 Hz



### 3. Signal Reconstruction



Sinc interpolation is used to reconstruct the sampled signals.



The reconstructed signal is calculated using the interpolation formula:



xr(t) = Σ x[n] sinc((t − nTs)/Ts)



where Ts is the sampling period.



### 4. Frequency-Domain Analysis



The Fast Fourier Transform (FFT) and FFT shift are used to examine the frequency spectra of the original and sampled signals.



### 5. Anti-Aliasing Filtering



A sixth-order Butterworth low-pass filter is designed using `scipy.signal.butter()`.



The cutoff frequency is selected as 90% of the Nyquist frequency associated with the target sampling rate of 15 Hz.



- Target sampling frequency: 15 Hz

- Nominal Nyquist frequency: 7.5 Hz

- Filter cutoff frequency: 6.75 Hz

- Filter order: 6



Zero-phase filtering is implemented using `scipy.signal.filtfilt()`.



The filtered signal is then sampled and reconstructed for comparison with the unfiltered case.



## Results



### Continuous-Time Signal



![Continuous-Time Signal](continuous\_time\_signal.png)



### Sampling Above the Nyquist Rate



![Above Nyquist Time Domain](above\_nyquist\_time.png)



![Above Nyquist Frequency Domain](above\_nyquist\_frequency.png)



### Sampling at the Nyquist Rate



![At Nyquist Time Domain](at\_nyquist\_time.png)



![At Nyquist Frequency Domain](at\_nyquist\_frequency.png)



### Sampling Below the Nyquist Rate



![Below Nyquist Time Domain](below\_nyquist\_time.png)



![Below Nyquist Frequency Domain](below\_nyquist\_frequency.png)



### Anti-Aliasing Time-Domain Comparison



![Anti-Aliasing Time Comparison](anti\_aliasing\_time\_comparison.png)



### Anti-Aliasing Frequency-Domain Comparison



![Anti-Aliasing Frequency Comparison](anti\_aliasing\_spectrum\_comparison.png)



## Key Observations



- Sampling above the Nyquist rate allows the principal frequency components to be reconstructed without aliasing.

- Sampling at the Nyquist rate represents the theoretical minimum rate under ideal conditions.

- Sampling below the Nyquist rate causes higher-frequency components to appear at incorrect lower frequencies.

- An anti-aliasing filter suppresses frequency components that cannot be represented at the selected sampling rate.

- Anti-aliasing prevents spectral overlap but cannot recover frequency components removed before sampling.

- Finite-duration sinc reconstruction can introduce boundary errors.



## Project Files



- `sampling\_reconstruction.py` – Sampling and sinc reconstruction at three sampling rates.

- `sampling\_reconstruction\_anti\_aliasing.py` – Butterworth anti-aliasing filter and reconstruction comparison.

- `continuous\_time\_signal.png` – Continuous-time signal.

- `above\_nyquist\_time.png` – Above-Nyquist time-domain comparison.

- `above\_nyquist\_frequency.png` – Above-Nyquist frequency-domain comparison.

- `at\_nyquist\_time.png` – Critical sampling time-domain comparison.

- `at\_nyquist\_frequency.png` – Critical sampling frequency-domain comparison.

- `below\_nyquist\_time.png` – Below-Nyquist time-domain comparison.

- `below\_nyquist\_frequency.png` – Below-Nyquist frequency-domain comparison.

- `anti\_aliasing\_time\_comparison.png` – Time-domain comparison with and without filtering.

- `anti\_aliasing\_spectrum\_comparison.png` – Frequency-domain comparison with and without filtering.



## Software Requirements



- Python 3.x

- NumPy

- Matplotlib

- SciPy



## How to Run



Install the required libraries:



`pip install numpy matplotlib scipy`



Run the sampling and reconstruction program:



`python sampling\_reconstruction.py`



Run the anti-aliasing program:



`python sampling\_reconstruction\_anti\_aliasing.py`



## Implementation Notes



The continuous-time signal is represented numerically using a high-resolution sampling rate.



The anti-aliasing demonstration uses integer-step downsampling to approximate the target sampling rate. Accurate arbitrary-rate resampling can be implemented using `scipy.signal.resample\_poly()`.



The continuous-time output image should be saved before entering the sampling loop to avoid overwriting it with a sampling-case plot.



## Conclusion



This project demonstrates the practical importance of the Nyquist sampling theorem in digital signal processing. It illustrates how insufficient sampling causes aliasing and how anti-aliasing filtering can reduce unwanted spectral components before sampling.



Sinc interpolation provides a numerical method for reconstructing sampled signals and understanding the relationship between continuous-time and discrete-time representations.



## Tools



Python, NumPy, Matplotlib and SciPy.



