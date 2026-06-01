from pathlib import Path

import numpy as np
import pandas as pd


def main() -> None:
    out_dir = Path("outputs/data")
    out_dir.mkdir(parents=True, exist_ok=True)

    fs = 100_000  # sampling frequency [Hz]
    duration = 0.1  # [s]
    signal_freq = 100  # [Hz]
    noise_freq = 10_000  # [Hz]
    signal_amp = 1.0  # [V]
    noise_amp = 0.3  # [V]

    t = np.arange(0, duration, 1 / fs)
    clean = signal_amp * np.sin(2 * np.pi * signal_freq * t)
    noise = noise_amp * np.sin(2 * np.pi * noise_freq * t)
    vin = clean + noise

    data = pd.DataFrame({"time": t, "voltage": vin})
    # LTspice PWL FILE input is easiest with no header: time, voltage.
    data.to_csv(out_dir / "taskC_noisy_input.csv", index=False, header=False)

    meta = "\n".join(
        [
            "# taskC_noisy_input.csv",
            "",
            f"sampling_frequency_hz: {fs}",
            f"duration_s: {duration}",
            f"signal_frequency_hz: {signal_freq}",
            f"signal_amplitude_v: {signal_amp}",
            f"noise_frequency_hz: {noise_freq}",
            f"noise_amplitude_v: {noise_amp}",
            "",
            "signal_formula: vin(t) = sin(2*pi*100*t) + 0.3*sin(2*pi*10000*t)",
            "csv_format: no header, column 1 = time [s], column 2 = voltage [V]",
        ]
    )
    (out_dir / "taskC_noisy_input_meta.md").write_text(meta + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
