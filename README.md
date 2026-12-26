

# Sampling and Reconstruction of Continuous-Time Signals Using SciPy



## Project Overview



This project demonstrates the sampling and reconstruction of continuous-time signals using Python, NumPy, Matplotlib and SciPy.



The project investigates the Nyquist sampling theorem, aliasing, sinc interpolation and the importance of anti-aliasing filters in digital signal processing.



A continuous-time signal is approximated using a high-resolution discrete-time signal containing two sinusoidal frequency components of 5 Hz and 12 Hz.



## Objectives



_ Generate a continuous-time signal using a high-resolution time vector.

_ Study sampling above, at and below the Nyquist rate.

_ Reconstruct sampled signals using sinc interpolation.

_ Analyse signals in the time and frequency domains.

_ Demonstrate the effect of aliasing.

_ Design and implement a Butterworth antialiasing filter.

_ Compare reconstruction with and without antialiasing filtering.



## Mathematical Model



The original signal is:



x(t) = sin(2π × 5t) + 0.5 sin(2π × 12t)



The highest frequency component is:



fmax = 12 Hz



According to the Nyquist sampling theorem, the Nyquist rate is:



fs = 2 × fmax = 24 Hz



## Sampling Cases



| Sampling condition | Sampling frequency | Expected behaviour |

|___|___:|___|

| Above Nyquist rate | 50 Hz | Reconstruction without spectral overlap |

| At Nyquist rate | 24 Hz | Critical sampling |

| Below Nyquist rate | 15 Hz | Aliasing occurs |



## Methodology



### 1. Signal Generation



A high-resolution signal is generated over a duration of one second using NumPy.



### 2. Sampling



The original signal is sampled at three different sampling frequencies:



_ 50 Hz

_ 24 Hz

_ 15 Hz



### 3. Signal Reconstruction



Sinc interpolation is used to reconstruct the sampled signals.



The reconstructed signal is calculated using the interpolation formula:



xr(t) = Σ x[n] sinc((t − nTs)/Ts)



where Ts is the sampling period.



### 4. Frequency_Domain Analysis



The Fast Fourier Transform (FFT) and FFT shift are used to examine the frequency spectra of the original and sampled signals.



### 5. Anti_Aliasing Filtering



A sixth_order Butterworth low_pass filter is designed using `scipy.signal.butter()`.



The cutoff frequency is selected as 90% of the Nyquist frequency associated with the target sampling rate of 15 Hz.



_ Target sampling frequency: 15 Hz

_ Nominal Nyquist frequency: 7.5 Hz

_ Filter cutoff frequency: 6.75 Hz

_ Filter order: 6



Zero_phase filtering is implemented using `scipy.signal.filtfilt()`.



The filtered signal is then sampled and reconstructed for comparison with the unfiltered case.



## Results



### Continuous_Time Signal



![Continuous_Time Signal](continuous_time_signal.png)



### Sampling Above the Nyquist Rate



![Above Nyquist Time Domain](above_nyquist_time.png)



![Above Nyquist Frequency Domain](above_nyquist_frequency.png)



### Sampling at the Nyquist Rate



![At Nyquist Time Domain](at_nyquist_time.png)



![At Nyquist Frequency Domain](at_nyquist_frequency.png)



### Sampling Below the Nyquist Rate



![Below Nyquist Time Domain](below_nyquist_time.png)



![Below Nyquist Frequency Domain](below_nyquist_frequency.png)



### Anti_Aliasing Time_Domain Comparison



![Anti_Aliasing Time Comparison](anti_aliasing_time_comparison.png)



### Anti_Aliasing Frequency_Domain Comparison



![Anti_Aliasing Frequency Comparison](anti_aliasing_spectrum_comparison.png)



## Key Observations



_ Sampling above the Nyquist rate allows the principal frequency components to be reconstructed without aliasing.

_ Sampling at the Nyquist rate represents the theoretical minimum rate under ideal conditions.

_ Sampling below the Nyquist rate causes higher_frequency components to appear at incorrect lower frequencies.

_ An anti_aliasing filter suppresses frequency components that cannot be represented at the selected sampling rate.

_ Anti_aliasing prevents spectral overlap but cannot recover frequency components removed before sampling.

_ Finite_duration sinc reconstruction can introduce boundary errors.



## Project Files



_ `sampling_reconstruction.py` – Sampling and sinc reconstruction at three sampling rates.

_ `sampling_reconstruction_anti_aliasing.py` – Butterworth anti_aliasing filter and reconstruction comparison.

_ `continuous_time_signal.png` – Continuous_time signal.

_ `above_nyquist_time.png` – Above_Nyquist time_domain comparison.

_ `above_nyquist_frequency.png` – Above_Nyquist frequency_domain comparison.

_ `at_nyquist_time.png` – Critical sampling time_domain comparison.

_ `at_nyquist_frequency.png` – Critical sampling frequency_domain comparison.

_ `below_nyquist_time.png` – Below_Nyquist time_domain comparison.

_ `below_nyquist_frequency.png` – Below_Nyquist frequency_domain comparison.

_ `anti_aliasing_time_comparison.png` – Time_domain comparison with and without filtering.

_ `anti_aliasing_spectrum_comparison.png` – Frequency_domain comparison with and without filtering.



## Software Requirements



_ Python 3.x

_ NumPy

_ Matplotlib

_ SciPy



## How to Run



Install the required libraries:



`pip install numpy matplotlib scipy`



Run the sampling and reconstruction program:



`python sampling_reconstruction.py`



Run the anti_aliasing program:



`python sampling_reconstruction_anti_aliasing.py`



## Implementation Notes



The continuous_time signal is represented numerically using a high_resolution sampling rate.



The anti_aliasing demonstration uses integer_step downsampling to approximate the target sampling rate. Accurate arbitrary_rate resampling can be implemented using `scipy.signal.resample_poly()`.



The continuous_time output image should be saved before entering the sampling loop to avoid overwriting it with a sampling_case plot.



## Conclusion



This project demonstrates the practical importance of the Nyquist sampling theorem in digital signal processing. It illustrates how insufficient sampling causes aliasing and how anti_aliasing filtering can reduce unwanted spectral components before sampling.



Sinc interpolation provides a numerical method for reconstructing sampled signals and understanding the relationship between continuous_time and discrete_time representations.



## Tools



Python, NumPy, Matplotlib and SciPy.



