"""Schematic of the dual-gated passive scaffold (paper Fig. 1)."""

from pathlib import Path
import math

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch, FancyArrowPatch


def arm_points(angle_deg, length):
    a = math.radians(angle_deg)
    return (length * math.cos(a), length * math.sin(a))


def draw_module(ax):
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_xlim(-1.55, 1.55)
    ax.set_ylim(-1.55, 1.55)

    lengths = [1.22, 1.0, 1.0]
    angles = [0, 120, 240]
    for i, (ang, ell) in enumerate(zip(angles, lengths)):
        x, y = arm_points(ang, ell)
        color = "#C84B31" if i == 0 else "#2E6F95"
        ax.plot([0, x], [0, y], color=color, lw=5.5, solid_capstyle="round")
        ax.add_patch(Circle((x, y), 0.075, facecolor=color, edgecolor="white", lw=1.5, zorder=5))
        ax.text(
            x * 0.62,
            y * 0.62,
            f"{'L(1+ε)' if i == 0 else 'L'}",
            color=color,
            fontsize=12,
            ha="center",
            va="center",
            bbox=dict(boxstyle="round,pad=0.18", facecolor="white", edgecolor="none", alpha=0.85),
        )

    ax.add_patch(Circle((0, 0), 0.075, facecolor="black", edgecolor="white", lw=1.2, zorder=6))
    ax.set_title("Single-type module\n(one key arm breaks C3 symmetry)", fontsize=13, pad=8)


def draw_base(ax):
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_xlim(-1.55, 1.55)
    ax.set_ylim(-1.55, 1.55)

    # base footprint
    ax.add_patch(Circle((0, 0), 1.45, facecolor="#F2F2F2", edgecolor="#999999", lw=1.2, ls="--", zorder=0))

    radii = [1.22, 1.0, 1.0]
    angles = [0, 120, 240]
    for i, (ang, r) in enumerate(zip(angles, radii)):
        x, y = arm_points(ang, r)
        color = "#C84B31" if i == 0 else "#2E6F95"
        ax.add_patch(Circle((x, y), 0.105, facecolor=color, edgecolor="white", lw=1.5, zorder=5))
        ax.text(
            x * 0.55,
            y * 0.55,
            "key socket" if i == 0 else "socket",
            color=color,
            fontsize=12,
            ha="center",
            va="center",
            bbox=dict(boxstyle="round,pad=0.18", facecolor="white", edgecolor="none", alpha=0.85),
        )

    ax.add_patch(Circle((0, 0), 0.06, facecolor="black", edgecolor="white", lw=1.0, zorder=6))
    ax.set_title("Asymmetric base\n(one key socket + two short sockets)", fontsize=13, pad=8)


def draw_flow(ax):
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 1.5)
    ax.axis("off")

    boxes = [
        (0.1, "Gate 1\nuniform release of A"),
        (2.55, "Brownian capture\nkeyed docking at base"),
        (5.0, "Gate 2\nthresholded field opens B"),
        (7.45, "Passive scaffold\n(yield ∝ q^N)"),
    ]
    for x, text in boxes:
        ax.add_patch(
            FancyBboxPatch(
                (x, 0.35),
                2.15,
                0.8,
                boxstyle="round,pad=0.08,rounding_size=0.08",
                linewidth=1.2,
                edgecolor="#444444",
                facecolor="#F7F7F7",
            )
        )
        ax.text(x + 1.075, 0.75, text, ha="center", va="center", fontsize=11)

    for x in [2.25, 4.7, 7.15]:
        ax.add_patch(
            FancyArrowPatch(
                (x, 0.75),
                (x + 0.28, 0.75),
                arrowstyle="-|>",
                mutation_scale=14,
                linewidth=1.2,
                color="#444444",
            )
        )


def main():
    outdir = Path(__file__).resolve().parent / "figures"
    outdir.mkdir(exist_ok=True)

    fig = plt.figure(figsize=(10, 7.0), constrained_layout=True)
    gs = fig.add_gridspec(2, 2, height_ratios=[1.05, 0.42])
    ax_mod = fig.add_subplot(gs[0, 0])
    ax_base = fig.add_subplot(gs[0, 1])
    ax_flow = fig.add_subplot(gs[1, :])

    draw_module(ax_mod)
    draw_base(ax_base)
    draw_flow(ax_flow)

    fig.suptitle("Dual-gated passive scaffold: module, base, and two-gate sequence", fontsize=15, y=1.02)
    out = outdir / "fig0_architecture.png"
    fig.savefig(out, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
