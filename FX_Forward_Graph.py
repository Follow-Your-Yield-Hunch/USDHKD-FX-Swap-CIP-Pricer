import pandas as pd 
import matplotlib.pyplot as plt
from pathlib import Path

spot_HKDUSD = 7.7850

curve_data = {
    "Tenors": ["1M", "3M", "6M", "1Y", "2Y", "3Y", "5Y"],
    "days": [30, 90, 180, 360, 720, 1080, 1800],
    "SOFR": [0.03933, 0.041, 0.042, 0.045, 0.048, 0.05, 0.052],
    "HIBOR": [0.0353, 0.037, 0.038, 0.04, 0.042, 0.045, 0.048]
}

fx_curve = pd.DataFrame(curve_data)

fx_curve["Forward_Rate"] = (
    spot_HKDUSD
    * (1 + fx_curve["HIBOR"] * (fx_curve["days"] / 365))
    / (1 + fx_curve["SOFR"] * (fx_curve["days"] / 360))
)

fx_curve["Swap_Points_Pips"] = (fx_curve["Forward_Rate"] - spot_HKDUSD) * 10000
fx_curve["Rate_Diff_bps"] = (fx_curve["HIBOR"] - fx_curve["SOFR"]) * 10000

print("=== USD/HKD (CIP Forward Curve) ===")
print(fx_curve.round({"Forward_Rate": 4, "Swap_Points_Pips": 1, "Rate_Diff_bps": 0}).to_string(index=False))

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))
ax1.plot(fx_curve["Tenors"], fx_curve["HIBOR"] * 100, marker="o", linewidth=2.5, color="#2b5c8f", label="HKD HIBOR (%)")
ax1.plot(fx_curve["Tenors"], fx_curve["SOFR"] * 100, marker="s", linewidth=2.5, color="#e67e22", label="USD SOFR (%)")
ax1.set_title("HKD HIBOR vs. USD SOFR Yield Curves", fontsize=12, fontweight="bold")
ax1.set_ylabel("Interest Rate (%)", fontsize=11)
ax1.grid(True, linestyle="--", alpha=0.4)
ax1.legend()

colors = ["#2b5c8f" if p >= 0 else "#c0392b" for p in fx_curve["Swap_Points_Pips"]]
bars = ax2.bar(fx_curve["Tenors"], fx_curve["Swap_Points_Pips"], color=colors, edgecolor="black", alpha=0.85, width=0.5)
ax2.axhline(0, color="black", linewidth=1)
ax2.set_title("USD/HKD Implied Swap Points (Pips)", fontsize=12, fontweight="bold")
ax2.set_ylabel("Swap Points (Pips)", fontsize=11)
ax2.grid(axis="y", linestyle="--", alpha=0.4)

for bar in bars:
    yval = bar.get_height()
    va = "bottom" if yval >= 0 else "top"
    y_offset = 6 if yval >= 0 else -6
    ax2.annotate(
        f"{yval:+.1f}",
        xy=(bar.get_x() + bar.get_width() / 2, yval),
        xytext=(0, y_offset),
        textcoords="offset points",
        ha="center",
        va=va,
        fontweight="bold"
    )
ax2.margins(y=0.12)

plt.tight_layout()
output_path = Path(__file__).parent / "fx_swap_curve.png"
plt.savefig(output_path, dpi=300)
print(f"\nFX Swap Curve Graph saved to: {output_path}")
plt.show()