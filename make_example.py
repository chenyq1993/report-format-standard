"""Generate a synthetic style illustration, not a research result."""
from pathlib import Path
import argparse
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=Path("."))
    parser.add_argument("--font-file", action="append", type=Path, default=[])
    args = parser.parse_args()
    for path in args.font_file:
        font_manager.fontManager.addfont(path)
    for family in ("FangSong", "Times New Roman"):
        try:
            font_manager.findfont(family, fallback_to_default=False)
        except ValueError as exc:
            raise SystemExit(f"Required font not found: {family}. Install a licensed font or use --font-file.") from exc
    style = Path(__file__).resolve().parent / "report.mplstyle"
    plt.style.use(style)
    t = np.linspace(0, 60, 1201)
    reference = np.sin(2 * np.pi * t / 12)
    estimate = reference + 0.04 * np.sin(2 * np.pi * t / 25)
    fig, axes = plt.subplots(2, 1, figsize=(7, 3.8), sharex=True)
    axes[0].plot(t, reference, color="black", label="参考曲线")
    axes[0].plot(t, estimate, color="#1764A0", linestyle="--", label="示例估计")
    axes[1].plot(t, estimate - reference, color="#BA342C", label="估计减参考")
    axes[0].set_ylabel("示例量 / 1")
    axes[1].set_ylabel("误差 / 1")
    axes[1].set_xlabel("时间 / s")
    for ax in axes:
        ax.grid(alpha=0.2)
        ax.legend()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    for suffix in ("png", "pdf"):
        fig.savefig(args.output_dir / ("figure-comparison." + suffix))
    plt.close(fig)
    print("Created synthetic illustration PNG and PDF.")


if __name__ == "__main__":
    main()
