"""
model.py
Coarse-grained model for a dual-gated passive three-arm scaffold.

This is deliberately a *design-space* model, not a molecular simulation.
It contains:
  - rigid-body geometry of a keyed three-arm module docking to a keyed three-socket base
  - importance-sampled Monte Carlo for the capture probability and key selectivity
  - Brownian encounter rate and capture-time estimates
  - yield / redundancy bookkeeping
  - biased standing-wave threshold width and phase-error estimates
  - six figures and CSV tables

Run:
    python model.py --n 1000000
"""

import argparse
import csv
import math
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# ------------------------------------------------------------
# constants and geometry
# ------------------------------------------------------------

KB = 1.380649e-23
T = 300.0
ETA = 1.0e-3
NA = 6.02214076e23
BASE_ANGLES = np.array([0.0, 2.0 * math.pi / 3.0, 4.0 * math.pi / 3.0])
# Cyclic arm-to-socket pairings for the three orientation sectors.
# Sector 0: arm i -> socket i.  Sector 120: arm i -> socket i+1.  Sector 240: arm i -> socket i+2.
SECTOR_PERMS = [(0, 1, 2), (1, 2, 0), (2, 0, 1)]


def arm_lengths(L, eps):
    """L is the short-arm length; arm 1 is the keyed, longer arm."""
    return np.array([L * (1.0 + eps), L, L])


def base_sockets(L, eps):
    Ls = arm_lengths(L, eps)
    return Ls * np.cos(BASE_ANGLES), Ls * np.sin(BASE_ANGLES)


def arm_tips(theta, ux, uy, L, eps):
    """Arm-tip positions for center (ux, uy) and body orientation theta."""
    Ls = arm_lengths(L, eps)
    ang = theta[:, None] + BASE_ANGLES[None, :]
    x = ux[:, None] + Ls[None, :] * np.cos(ang)
    y = uy[:, None] + Ls[None, :] * np.sin(ang)
    return x, y


def capture_mask(theta, ux, uy, L, eps, delta, perm=(0, 1, 2)):
    sx, sy = base_sockets(L, eps)
    x, y = arm_tips(theta, ux, uy, L, eps)
    idx = np.array(perm, dtype=int)
    d2 = (x - sx[idx][None, :]) ** 2 + (y - sy[idx][None, :]) ** 2
    return np.all(d2 <= delta ** 2, axis=1)


def sector_probability(L, eps, delta, center, n, rng, perm=(0, 1, 2), width=1.2, ru_factor=5.0, rc=None):
    """
    Importance-sampled probability of a capture in one orientation sector.

    The module center is uniform in a disk of radius R_c (the site radius),
    and the body orientation is uniform in [0, 2*pi).  We sample a local
    orientation window of width `width` around `center`, and a local position
    disk of radius R_u, then multiply by the covered fractions.
    """
    if rc is None:
        rc = L
    ru = min(ru_factor * delta, 0.9 * L)

    theta = center + rng.uniform(-width / 2.0, width / 2.0, n)
    r = ru * np.sqrt(rng.uniform(0.0, 1.0, n))
    phi = rng.uniform(0.0, 2.0 * math.pi, n)
    ux, uy = r * np.cos(phi), r * np.sin(phi)

    mask = capture_mask(theta, ux, uy, L, eps, delta, perm=perm)
    f_local = float(mask.mean())
    covered = (width / (2.0 * math.pi)) * (ru / rc) ** 2
    p = f_local * covered
    return p, f_local, int(mask.sum()), covered


def mc_capture(L, eps, delta, n, seed=0, rc=None):
    """Capture probabilities for the correct (0) and wrong (120, 240 deg) sectors."""
    rng = np.random.default_rng(seed)
    centers = [0.0, 2.0 * math.pi / 3.0, 4.0 * math.pi / 3.0]
    ps, ses, counts, covereds = [], [], [], []
    for c, perm in zip(centers, SECTOR_PERMS):
        p, f, count, covered = sector_probability(L, eps, delta, c, n, rng, perm=perm, rc=rc)
        ps.append(p)
        se = covered * math.sqrt(max(f * (1.0 - f), 0.0) / n)
        # For an observed zero count, use the rule-of-three upper bound.
        hi = covered * (3.0 / n) if count == 0 else p + 1.96 * se
        ses.append(se)
        counts.append(count)
        covereds.append(covered)
    ps = np.array(ps)
    p_correct = float(ps[0])
    p_wrong = float(ps[1] + ps[2])
    p_total = p_correct + p_wrong
    f_correct = p_correct / p_total if p_total > 0 else 0.0
    se_correct = float(ses[0])
    se_wrong = math.hypot(ses[1], ses[2])
    hi_wrong = float(covereds[1] * (3.0 / n) if counts[1] == 0 else ps[1] + 1.96 * ses[1])
    hi_wrong += float(covereds[2] * (3.0 / n) if counts[2] == 0 else ps[2] + 1.96 * ses[2])
    return {
        "eps": float(eps),
        "p_correct": p_correct,
        "p_wrong": p_wrong,
        "p_total": p_total,
        "f_correct": f_correct,
        "p_correct_se": se_correct,
        "p_wrong_se": se_wrong,
        "p_wrong_lo": max(0.0, p_wrong - 1.96 * se_wrong),
        "p_wrong_hi": hi_wrong,
        "n_hits_correct": int(counts[0]),
        "n_hits_wrong": int(counts[1] + counts[2]),
    }


# ------------------------------------------------------------
# transport and capture kinetics
# ------------------------------------------------------------

def diffusion_coeff(L):
    """Stokes-Einstein with hydrodynamic radius L/2."""
    r_h = L / 2.0
    return KB * T / (6.0 * math.pi * ETA * r_h)


def encounter_rate(L):
    """Smoluchowski rate for a sphere of radius L/2 and a target of radius L.

    k = 4 pi D (R_h + L) = 6 pi D L.
    """
    r_h = L / 2.0
    return 4.0 * math.pi * diffusion_coeff(L) * (r_h + L)


def concentration_m3(C_nM):
    return C_nM * 1.0e-9 * 1000.0 * NA  # mol/L -> mol/m^3 -> m^-3


def p_shape(g, sigma_theta):
    """Fraction of modules whose arm-angle error lies within the docking acceptance g.

    The caller passes g_theta = delta / L_key, i.e. the tolerance of the longest
    arm.  This is a factorized approximation, not a joint shape-error geometry.
    """
    if sigma_theta <= 0:
        return 1.0
    if g <= 0:
        return 0.0
    return math.erf(g / (math.sqrt(2.0) * sigma_theta))


def correct_rate(mc, L, C_nM, sigma_theta, p_no_cross=0.98):
    """Mean-field correct-capture rate used in the kinetic layer."""
    g_theta = mc["g"] / (1.0 + mc.get("eps", 0.0))
    k_enc = encounter_rate(L)
    return k_enc * concentration_m3(C_nM) * mc["p_correct"] * p_shape(g_theta, sigma_theta) * p_no_cross


def capture_time_95(mc, L, C_nM, sigma_theta, p_no_cross=0.98):
    """Time for 95% of sites to capture a *correct* module, ignoring wrong captures."""
    k_c = correct_rate(mc, L, C_nM, sigma_theta, p_no_cross)
    if k_c <= 0:
        return float("inf")
    return -math.log(0.05) / k_c


def site_success(mc, L, C_nM, t, sigma_theta, p_no_cross=0.98):
    """Probability a site has one correct module and no wrong module by time t.

    This non-blocking expression is only used in the yield analysis at kappa=2,
    where p_wrong=0.  At smaller kappa the site-occupation assumption would need
    a first-event / replacement model.
    """
    k_c = correct_rate(mc, L, C_nM, sigma_theta, p_no_cross)
    k_enc = encounter_rate(L)
    k_w = k_enc * concentration_m3(C_nM) * mc["p_wrong"]
    p_correct = 1.0 - math.exp(-k_c * t)
    p_no_wrong = math.exp(-k_w * t)
    return p_correct * p_no_wrong


# ------------------------------------------------------------
# field / threshold model
# ------------------------------------------------------------

def field_width(p, delta_E):
    """
    Full width of the activated region around a peak for
        E(x) = E_b + E_a cos(2*pi*x/p),
        E_th = E_peak - delta_E * E_a.
    """
    x = max(-1.0, min(1.0, 1.0 - delta_E))
    return (p / math.pi) * math.acos(x)


def phase_error_shift(p, sigma_phi):
    return p * sigma_phi / (2.0 * math.pi)


def address_density_cm2(p):
    """2D areal density 1/p^2 for a square array; p in nm, result in cm^-2."""
    return 1.0e14 / (p ** 2)


# ------------------------------------------------------------
# plotting helpers
# ------------------------------------------------------------

def _save(fig, name, outdir):
    path = outdir / name
    fig.tight_layout()
    fig.savefig(path, dpi=180)
    plt.close(fig)
    return path


def make_fig1(g_grid, capture_rows, key_grid, key_rows, outdir):
    fig, axes = plt.subplots(1, 2, figsize=(10.0, 4.2))

    ax = axes[0]
    gs = np.array([r["g"] for r in capture_rows])
    p = np.array([r["p_correct"] for r in capture_rows])
    ax.loglog(gs, p, "o-", label="MC, correct orientation")
    # g^3 reference through the g=0.1 point
    idx = int(np.argmin(np.abs(gs - 0.1)))
    ax.loglog(gs, p[idx] * (gs / gs[idx]) ** 3, "--", label=r"$\propto g^3$")
    ax.set_xlabel(r"$g=\delta/L$")
    ax.set_ylabel("correct capture probability per local placement")
    ax.set_title("Three-contact capture")
    ax.grid(True, which="both", alpha=0.25)
    ax.legend(fontsize=8)

    ax = axes[1]
    ks = np.array([r["key"] for r in key_rows])
    fc = np.array([r["f_correct"] for r in key_rows])
    ax.semilogx(ks, fc, "o-")
    ax.axvline(2.0, color="k", ls="--", lw=1)
    ax.set_xticks([0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.5, 2.0, 3.0, 5.0])
    ax.set_xticklabels(["0.2", "0.4", "0.6", "0.8", "1", "1.2", "1.5", "2", "3", "5"])
    ax.minorticks_off()
    ax.set_xlabel(r"key selectivity $\epsilon L/\delta$")
    ax.set_ylabel("fraction of captures that are correctly oriented")
    ax.set_title("One-key orientation selectivity")
    ax.set_ylim(-0.02, 1.05)
    ax.grid(True, which="both", alpha=0.25)

    return _save(fig, "fig1_capture_geometry.png", outdir)


def make_fig2(p_grid, outdir):
    fig, axes = plt.subplots(1, 2, figsize=(10.0, 4.2))

    ax = axes[0]
    for dE in [0.01, 0.05, 0.1, 0.2]:
        w = [field_width(p, dE) for p in p_grid]
        ax.loglog(p_grid, w, label=fr"$\delta_E={dE}$")
    ax.axhline(10.0, color="k", ls=":", lw=1)
    ax.set_xlabel("pattern period p (nm)")
    ax.set_ylabel("activated linewidth w (nm)")
    ax.set_title("Threshold width near a peak")
    ax.grid(True, which="both", alpha=0.25)
    ax.legend(fontsize=8)

    ax = axes[1]
    sigma_grid = np.linspace(0.0, 0.5, 101)
    for dE in [0.01, 0.05, 0.2]:
        ratio = [phase_error_shift(100.0, s) / field_width(100.0, dE) for s in sigma_grid]
        ax.plot(sigma_grid, ratio, label=fr"$\delta_E={dE}$")
    ax.axhline(1.0, color="k", ls=":", lw=1)
    ax.set_xlabel(r"phase error $\sigma_\phi$ (rad)")
    ax.set_ylabel(r"position error / linewidth ($p=100$ nm)")
    ax.set_title("Phase-error tolerance")
    ax.grid(True, alpha=0.25)
    ax.legend(fontsize=8)

    return _save(fig, "fig2_field_threshold.png", outdir)


def make_fig3(yield_rows, outdir):
    fig, axes = plt.subplots(1, 2, figsize=(10.0, 4.2))

    ax = axes[0]
    for row in yield_rows:
        ax.semilogy(row["N"], row["Y"], "o-", label=row["label"])
    ax.set_xlabel("number of sites N")
    ax.set_ylabel("device yield")
    ax.set_title("Independent-site yield")
    ax.grid(True, which="both", alpha=0.25)
    ax.legend(fontsize=8)

    ax = axes[1]
    # redundancy: r attempts per site, q is the per-attempt success probability
    r_grid = np.arange(1, 8)
    N = 100
    Y_base = 0.9
    for row in yield_rows:
        q = row["q"]
        y = Y_base * (1.0 - (1.0 - q) ** r_grid) ** N
        ax.semilogy(r_grid, y, "o-", label=row["label"])
    ax.set_xlabel("redundant attempts per site r")
    ax.set_ylabel("device yield (N=100)")
    ax.set_title("Redundancy trade-off")
    ax.grid(True, which="both", alpha=0.25)
    ax.legend(fontsize=8)

    return _save(fig, "fig3_yield_redundancy.png", outdir)


def make_fig4(p_grid, outdir):
    fig, axes = plt.subplots(1, 2, figsize=(10.0, 4.2))

    ax = axes[0]
    dens = [address_density_cm2(p) for p in p_grid]
    ax.loglog(p_grid, dens, "o-")
    ax.set_xlabel("pattern period p (nm)")
    ax.set_ylabel(r"areal density (cm$^{-2}$, 2D extrapolation)")
    ax.set_title("Parallel areal address density (2D)")
    ax.grid(True, which="both", alpha=0.25)

    ax2 = ax.twiny()
    ax2.set_xscale("log")
    ax2.set_xlim(ax.get_xlim())
    # show wavelength ticks at p = 100, 200, 500, 1000 nm (lambda = 2p)
    xticks = [100, 200, 500, 1000]
    ax2.set_xticks(xticks)
    ax2.set_xticklabels([f"{2*x/1000:g} um" for x in xticks], fontsize=7)
    ax2.set_xlabel(r"free-space wavelength $\lambda=2p$")

    ax = axes[1]
    grad = [2.0 * math.pi / p for p in p_grid]  # E_a=1, period p
    ax.loglog(p_grid, grad, "o-")
    ax.set_xlabel("pattern period p (nm)")
    ax.set_ylabel("normalized max gradient |dE/dx| (1/nm)")
    ax.set_title("Gradient penalty at long periods")
    ax.grid(True, which="both", alpha=0.25)

    return _save(fig, "fig4_wavelength_density.png", outdir)


def make_fig5(g_grid, q_time_rows, times, outdir):
    fig, axes = plt.subplots(1, 2, figsize=(10.0, 4.2))

    ax = axes[0]
    for t in times:
        q = [r["q"] for r in q_time_rows if r["t"] == t]
        ax.semilogy(g_grid, q, "o-", label=f"t={t} s")
    ax.set_xlabel(r"normalized tolerance $g=\delta/L$")
    ax.set_ylabel("per-site success probability q")
    ax.set_title("Time–tolerance trade-off (10 nM, key=2)")
    ax.set_ylim(1e-4, 1.2)
    ax.grid(True, which="both", alpha=0.25)
    ax.legend(fontsize=8)

    ax = axes[1]
    for t in times:
        q = np.array([r["q"] for r in q_time_rows if r["t"] == t])
        y = 0.9 * q ** 100
        ax.semilogy(g_grid, y, "o-", label=f"t={t} s")
    ax.set_xlabel(r"normalized tolerance $g=\delta/L$")
    ax.set_ylabel("device yield, N=100 sites")
    ax.set_title("Independent-site yield (illustrative)")
    ax.set_ylim(1e-12, 2.0)
    ax.grid(True, which="both", alpha=0.25)
    ax.legend(fontsize=8)

    return _save(fig, "fig5_time_tolerance.png", outdir)


def make_fig6(fixed_rows, eps_fixed, outdir):
    """Fixed key length: true tolerance-selectivity trade-off."""
    g = np.array([r["g"] for r in fixed_rows])
    pc = np.array([r["p_correct"] for r in fixed_rows])
    pw = np.array([r["p_wrong"] for r in fixed_rows])
    pt = pc + pw
    fc = np.array([r["f_correct"] for r in fixed_rows])

    fig, axes = plt.subplots(1, 2, figsize=(10.0, 4.2))

    ax = axes[0]
    ax.semilogy(g, pc, "o-", label="correct")
    ax.semilogy(g, pt, "o-", label="total (correct + wrong)")
    ax.axvline(eps_fixed / 2.0, color="k", ls="--", lw=1.0,
               label=f"key=2 at g={eps_fixed/2:.2f}")
    ax.set_xlabel(r"normalized tolerance $g=\delta/L$")
    ax.set_ylabel("capture probability per local placement")
    ax.set_title(f"Fixed key length $\\varepsilon={eps_fixed:.1f}$")
    ax.grid(True, which="both", alpha=0.25)
    ax.legend(fontsize=8)

    ax = axes[1]
    ax.plot(g, fc, "o-")
    ax.axvline(eps_fixed / 2.0, color="k", ls="--", lw=1.0)
    ax.set_xlabel(r"normalized tolerance $g=\delta/L$")
    ax.set_ylabel("fraction of captures correctly oriented")
    ax.set_title("Selectivity-tolerance trade-off")
    ax.set_ylim(0.0, 1.05)
    ax.grid(True, which="both", alpha=0.25)

    return _save(fig, "fig6_fixed_eps.png", outdir)


# ------------------------------------------------------------
# main
# ------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--n", type=int, default=1000000)
    parser.add_argument("--quick", action="store_true")
    args = parser.parse_args()

    if args.quick:
        args.n = 50000

    root = Path(__file__).resolve().parent
    figdir = root / "figures"
    resdir = root / "results"
    figdir.mkdir(exist_ok=True)
    resdir.mkdir(exist_ok=True)

    L = 30.0e-9
    key = 2.0
    sigma_theta = 0.15
    C_nM = 10.0

    # --- geometry: g sweep at fixed key ---
    g_grid = np.array([0.04, 0.06, 0.08, 0.10, 0.15, 0.20, 0.25, 0.30])
    capture_rows = []
    for i, g in enumerate(g_grid):
        eps = key * g
        delta = g * L
        mc = mc_capture(L, eps, delta, args.n, seed=100 + i)
        mc["g"] = float(g)
        mc["key"] = key
        capture_rows.append(mc)
        print(
            f"g={g:4.2f} p_correct={mc['p_correct']:.3e} "
            f"p_wrong={mc['p_wrong']:.3e} f_correct={mc['f_correct']:.3f}"
        )

    # --- key selectivity sweep at g=0.1 ---
    key_grid = np.array([0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.5, 2.0, 3.0, 5.0])
    key_rows = []
    for i, k in enumerate(key_grid):
        g = 0.10
        eps = k * g
        delta = g * L
        mc = mc_capture(L, eps, delta, args.n, seed=200 + i)
        mc["g"] = g
        mc["key"] = float(k)
        key_rows.append(mc)
        print(
            f"key={k:4.2f} p_total={mc['p_total']:.3e} "
            f"f_correct={mc['f_correct']:.3f}"
        )

    # --- write geometry tables ---
    with open(resdir / "capture_geometry.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["g", "key", "p_correct", "p_wrong", "p_total", "f_correct",
                    "p_wrong_lo", "p_wrong_hi", "n_hits_correct", "n_hits_wrong"])
        for r in capture_rows:
            w.writerow([f"{r['g']:.3f}", f"{r['key']:.3f}", f"{r['p_correct']:.6e}",
                        f"{r['p_wrong']:.6e}", f"{r['p_total']:.6e}", f"{r['f_correct']:.6f}",
                        f"{r['p_wrong_lo']:.6e}", f"{r['p_wrong_hi']:.6e}",
                        r["n_hits_correct"], r["n_hits_wrong"]])

    with open(resdir / "key_selectivity.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["g", "key", "p_correct", "p_wrong", "p_total", "f_correct",
                    "p_wrong_lo", "p_wrong_hi", "n_hits_correct", "n_hits_wrong"])
        for r in key_rows:
            w.writerow([f"{r['g']:.3f}", f"{r['key']:.3f}", f"{r['p_correct']:.6e}",
                        f"{r['p_wrong']:.6e}", f"{r['p_total']:.6e}", f"{r['f_correct']:.6f}",
                        f"{r['p_wrong_lo']:.6e}", f"{r['p_wrong_hi']:.6e}",
                        r["n_hits_correct"], r["n_hits_wrong"]])

    # --- fixed key length: the real tolerance-selectivity trade-off ---
    eps_fixed = 0.20
    fixed_rows = []
    for i, g in enumerate(g_grid):
        mc = mc_capture(L, eps_fixed, g * L, args.n, seed=1000 + i)
        mc["g"] = float(g)
        fixed_rows.append(mc)
        print(
            f"fixed eps=0.20 g={g:4.2f} p_correct={mc['p_correct']:.3e} "
            f"p_wrong={mc['p_wrong']:.3e} f_correct={mc['f_correct']:.3f}"
        )
    with open(resdir / "fixed_eps_tradeoff.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["g", "p_correct", "p_wrong", "p_total", "f_correct",
                    "p_wrong_lo", "p_wrong_hi", "n_hits_correct", "n_hits_wrong"])
        for r in fixed_rows:
            w.writerow([f"{r['g']:.3f}", f"{r['p_correct']:.6e}", f"{r['p_wrong']:.6e}",
                        f"{r['p_total']:.6e}", f"{r['f_correct']:.6f}",
                        f"{r['p_wrong_lo']:.6e}", f"{r['p_wrong_hi']:.6e}",
                        r["n_hits_correct"], r["n_hits_wrong"]])

    # --- design window table: g, capture time, site success at t=300s ---
    t_process = 300.0
    window_rows = []
    for r in capture_rows:
        mc = dict(r)
        t95_by_C = {}
        for C in [1.0, 10.0, 100.0]:
            t95_by_C[C] = capture_time_95(mc, L, C, sigma_theta)
        q_300 = site_success(mc, L, C_nM, t_process, sigma_theta)
        g_theta = r["g"] / (1.0 + r["eps"])
        window_rows.append({
            "g": r["g"],
            "p_correct": r["p_correct"],
            "g_theta": g_theta,
            "p_angle": p_shape(g_theta, sigma_theta),
            "k_c_s-1": correct_rate(mc, L, C_nM, sigma_theta),
            "t95_1nM_h": t95_by_C[1.0] / 3600.0,
            "t95_10nM_min": t95_by_C[10.0] / 60.0,
            "t95_100nM_min": t95_by_C[100.0] / 60.0,
            "q_300s": q_300,
        })
        print(
            f"g={r['g']:4.2f} p_correct={r['p_correct']:.3e} "
            f"t95(1nM)={t95_by_C[1.0]/3600:.2f}h "
            f"t95(10nM)={t95_by_C[10.0]/60:.2f}min "
            f"q(300s,10nM)={q_300:.3f}"
        )

    with open(resdir / "design_window.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["g", "p_correct", "g_theta", "p_angle", "k_c_s-1",
                    "t95_1nM_h", "t95_10nM_min", "t95_100nM_min", "q_300s_10nM"])
        for r in window_rows:
            w.writerow([f"{r['g']:.3f}", f"{r['p_correct']:.6e}", f"{r['g_theta']:.5f}",
                        f"{r['p_angle']:.5f}", f"{r['k_c_s-1']:.6e}",
                        f"{r['t95_1nM_h']:.4f}",
                        f"{r['t95_10nM_min']:.4f}", f"{r['t95_100nM_min']:.4f}", f"{r['q_300s']:.6f}"])

    # --- time–tolerance table ---
    time_grid = [60, 300, 600, 1200, 3600]
    q_time_rows = []
    for r in capture_rows:
        for t in time_grid:
            q_time_rows.append({
                "g": r["g"],
                "t": t,
                "q": site_success(r, L, C_nM, t, sigma_theta),
            })
    with open(resdir / "design_window_time.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["g", "t_s", "q"])
        for r in q_time_rows:
            w.writerow([f"{r['g']:.3f}", r["t"], f"{r['q']:.6f}"])

    # --- yield curves ---
    # Use q values from the capture model at 10 nM, 60 s (g = 0.20, 0.25, 0.30).
    N_grid = np.arange(1, 101)
    yield_rows = []
    for r in q_time_rows:
        if r["t"] != 60 or r["g"] not in (0.20, 0.25, 0.30):
            continue
        q = r["q"]
        label = f"g={r['g']:.2f}, q={q:.4f}"
        Y = 0.9 * (q ** N_grid)
        yield_rows.append({"N": N_grid, "Y": Y, "q": q, "label": label})

    # --- field grids ---
    p_grid = np.array([50, 70, 100, 150, 200, 300, 500, 700, 1000], dtype=float)

    # --- figures ---
    make_fig1(g_grid, capture_rows, key_grid, key_rows, figdir)
    make_fig2(p_grid, figdir)
    make_fig3(yield_rows, figdir)
    make_fig4(p_grid, figdir)
    make_fig5(g_grid, q_time_rows, time_grid, figdir)
    make_fig6(fixed_rows, eps_fixed, figdir)

    # --- summary ---
    print("\n--- nominal values ---")
    print(f"L={L*1e9:.0f} nm, key=2 at g=0.1 -> eps=0.20, sigma_theta={sigma_theta} rad")
    print(f"Diffusion coefficient D(L)={diffusion_coeff(L):.3e} m^2/s")
    print(f"Encounter rate k_enc={encounter_rate(L):.3e} m^3/s")
    print(f"Capture zone radius R_c=L={L*1e9:.0f} nm")
    for p, dE in [(100, 0.05), (100, 0.10), (500, 0.05)]:
        print(f"p={p} nm, delta_E={dE}: w={field_width(p, dE):.2f} nm, "
              f"density={address_density_cm2(p):.3e} cm^-2")
    print("\nWrote figures to:", figdir)
    print("Wrote tables to:", resdir)


if __name__ == "__main__":
    main()
