# taskC_noisy_input.csv

sampling_frequency_hz: 100000
duration_s: 0.1
signal_frequency_hz: 100
signal_amplitude_v: 1.0
noise_frequency_hz: 10000
noise_amplitude_v: 0.3

signal_formula: vin(t) = sin(2*pi*100*t) + 0.3*sin(2*pi*10000*t)
csv_format: no header, column 1 = time [s], column 2 = voltage [V]
