"""Plot LLM API prices (input vs output, USD per million tokens, log-log).

Usage (from the project root):
    python src/plot_prices.py   # -> figures/llm_api_prices_2026-12.png

All data comes from data/llm_api_prices_2026-12.csv, where each row cites its source.
"""
from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D
from matplotlib.ticker import FixedLocator, NullFormatter

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "llm_api_prices_2026-12.csv"
FIG_DIR = ROOT / "figures"

COLORS = {
    "OpenAI": "#1b9e84",
    "Anthropic": "#d9782d",
    "Google": "#2f74e6",
    "xAI": "#3a3a3a",
    "DeepSeek": "#8e44ad",
    "Mistral": "#e2b007",
}

# Label placement: (dx, dy) offset in points from the marker, horizontal alignment,
# and whether to draw a leader line. Purely cosmetic -- no data lives here.
LABELS = {
    "GPT-6.2 Astra": (-25, 14, "right", True),
    "Claude Fable 5.2": (15, -26, "center", True),
    "Claude Opus 5.5": (-25, 14, "right", True),
    "Gemini 4 Carbon": (18, -3, "left", False),
    "Gemini 4 Neon": (16, -3, "left", False),
    "GPT-6.2 Sol": (-28, 10, "right", True),
    "Claude Sonnet 5.5": (22, -10, "left", True),
    "Grok 4.7": (18, -14, "left", True),
    "Gemini 4 Hydrogen": (-16, 0, "right", False),
    "GPT-6.1 Terra": (-16, 0, "right", False),
    "DeepSeek V4 Pro": (16, -3, "left", False),
    "Gemini 3.8 Flash": (-16, 3, "right", False),
    "Gemini 3.5 Flash-Lite": (-16, 0, "right", False),
    "Mistral Large 4": (16, -3, "left", False),
    "DeepSeek V4.1 Flash": (16, -3, "left", False),
    "Mistral Small 4": (16, 2, "left", False),
    "GPT-6 Luna": (-5, 38, "center", True),
    "Claude Haiku 5.5": (22, -22, "left", True),
}


def dodge(df: pd.DataFrame, factor: float = 1.045) -> pd.Series:
    """Nudge models with identical prices apart horizontally (multiplicatively, for log axes)."""
    x = df["input_usd_per_mtok"].astype(float).copy()
    for _, grp in df.groupby(["input_usd_per_mtok", "output_usd_per_mtok"]):
        n = len(grp)
        if n > 1:
            shifts = np.arange(n) - (n - 1) / 2
            x.loc[grp.index] = grp["input_usd_per_mtok"] * factor ** (2 * shifts)
    return x


def main() -> None:
    df = pd.read_csv(DATA)
    out = FIG_DIR / "llm_api_prices_2026-12.png"
    df["x_plot"] = dodge(df)

    plt.rcParams.update({"font.family": "serif", "font.size": 11})
    fig, ax = plt.subplots(figsize=(13, 9.5), dpi=150)
    bg = "#faf9f6"
    fig.patch.set_facecolor(bg)
    ax.set_facecolor(bg)
    ax.set_xscale("log")
    ax.set_yscale("log")

    # Reference line: output = 5 x input (the ratio most vendors use)
    xs = np.array([0.05, 20])
    ax.plot(xs, 5 * xs, ls=(0, (4, 4)), lw=1, color="#b0aca4", zorder=1)
    ref_label_x = 0.165

    for _, r in df.iterrows():
        ax.scatter(r["x_plot"], r["output_usd_per_mtok"], s=230,
                   color=COLORS[r["provider"]], edgecolor="#2b2b2b",
                   linewidth=1.4, zorder=3)
        dx, dy, ha, leader = LABELS.get(r["model"], (14, 0, "left", False))
        ax.annotate(
            f"{r['provider']} {r['model']}" if r["provider"] not in r["model"] else r["model"],
            xy=(r["x_plot"], r["output_usd_per_mtok"]),
            xytext=(dx, dy), textcoords="offset points",
            ha=ha, va="center", fontsize=10.5, fontweight="bold", color="#2b2b2b",
            arrowprops=dict(arrowstyle="-", color="#9a968e", lw=0.9) if leader else None,
            zorder=4,
        )

    xt = [0.1, 0.15, 0.3, 0.75, 1, 1.5, 2, 3, 4, 8]
    yt = [0.5, 1, 2.5, 5, 10, 20, 40]
    ax.xaxis.set_major_locator(FixedLocator(xt))
    ax.yaxis.set_major_locator(FixedLocator(yt))
    ax.xaxis.set_minor_formatter(NullFormatter())
    ax.yaxis.set_minor_formatter(NullFormatter())
    fmt = lambda v: f"${v:g}" if v >= 1 and float(v).is_integer() else f"${v:.2f}"
    ax.set_xticklabels([fmt(v) for v in xt])
    ax.set_yticklabels([fmt(v) for v in yt])
    ax.set_xlim(0.06, 16)
    ax.set_ylim(0.33, 70)

    ax.grid(which="major", ls="--", color="#d8d5ce", lw=0.8)
    ax.grid(which="minor", ls=":", color="#e8e5df", lw=0.6)
    for s in ax.spines.values():
        s.set_color("#c4c0b8")

    ax.set_xlabel("Price per million input tokens (USD, log scale)", fontweight="bold", fontsize=13, labelpad=10)
    ax.set_ylabel("Price per million output tokens (USD, log scale)", fontweight="bold", fontsize=13, labelpad=10)
    title = "LLM API prices (December 2026)"
    ax.set_title(title, fontweight="bold", fontsize=18, pad=16)

    providers = [p for p in COLORS if p in set(df["provider"])]
    handles = [Line2D([], [], marker="o", ls="", markersize=11, markerfacecolor=COLORS[p],
                      markeredgecolor="#2b2b2b", label=p) for p in providers]
    leg = ax.legend(handles=handles, title="Provider", loc="upper left", frameon=True,
                    title_fontproperties={"weight": "bold"}, borderpad=0.8)
    leg.get_frame().set_facecolor("white")
    leg.get_frame().set_edgecolor("#c4c0b8")

    note = ("Standard list prices, accessed 2026-12-11. Sources: vendor pricing pages "
            "(see data/llm_api_prices_2026-12.csv). ")
    if "DeepSeek" in set(df["provider"]):
        note += "DeepSeek: peak rates. "
    note += "Gemini 3.8 Flash: promo price until 2026-12-31."
    fig.text(0.99, 0.008, note,
             ha="right", va="bottom", fontsize=8, color="#7a766e")

    fig.tight_layout(rect=(0, 0.02, 1, 1))
    # Label the reference line once the layout is final, so the angle matches the drawn line.
    p0, p1 = ax.transData.transform([(1, 5), (10, 50)])
    angle = np.degrees(np.arctan2(p1[1] - p0[1], p1[0] - p0[0]))
    ax.annotate("output = 5 × input", xy=(ref_label_x, 5 * ref_label_x), xytext=(0, 5),
                textcoords="offset points", rotation=angle, rotation_mode="anchor",
                color="#8f8a80", fontsize=9, style="italic", ha="left", va="bottom")

    FIG_DIR.mkdir(exist_ok=True)
    fig.savefig(out, facecolor=bg)
    print(f"Saved {out.relative_to(ROOT)}  ({len(df)} models)")


if __name__ == "__main__":
    main()
