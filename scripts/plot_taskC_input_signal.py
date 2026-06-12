import os
from pathlib import Path

os.environ.setdefault("MPLCONFIGDIR", str(Path("outputs/.matplotlib").resolve()))

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

plt.rcParams["font.family"] = "Hiragino Sans"
plt.rcParams["axes.unicode_minus"] = False


def main() -> None:
    csv_path = Path("outputs/data/taskC_noisy_input.csv")
    out_dir = Path("outputs/figures")
    out_dir.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(csv_path, header=None, names=["time", "voltage"])
    t = df["time"].to_numpy()
    v = df["voltage"].to_numpy()

    fig, ax = plt.subplots(figsize=(7.2, 3.6))
    ax.plot(t, v, lw=1.0)
    ax.set_title("課題C 入力信号: 100 Hz正弦波 + 10 kHzノイズ")
    ax.set_xlabel("Time [s]")
    ax.set_ylabel("Voltage [V]")
    ax.grid(True, ls=":", lw=0.6)
    ax.set_xlim(0, 0.03)
    fig.tight_layout()
    fig.savefig(out_dir / "taskC_input_signal_time.png", dpi=200)
    plt.close(fig)

    dt = t[1] - t[0]
    window = np.hanning(len(v))
    vf = np.fft.rfft(v * window)
    freq = np.fft.rfftfreq(len(v), d=dt)
    amp = 2 * np.abs(vf) / np.sum(window)

    fig, ax = plt.subplots(figsize=(7.2, 3.6))
    ax.plot(freq, amp, lw=1.0)
    ax.set_title("課題C 入力信号の周波数成分")
    ax.set_xlabel("Frequency [Hz]")
    ax.set_ylabel("Amplitude [V]")
    ax.grid(True, ls=":", lw=0.6)
    ax.set_xlim(0, 15_000)
    fig.tight_layout()
    fig.savefig(out_dir / "taskC_input_signal_fft.png", dpi=200)
    plt.close(fig)


if __name__ == "__main__":
    main()
