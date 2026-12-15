# A High-Tolerance Dual-Gated Passive Scaffold: v0.1 Technical Report

**Status:** working preprint draft, v0.1 (2026-12-15). **Not peer reviewed. No experimental realization is claimed.**  
**Author:** meng-lx (correspondence: meng-lx@qq.com). **License:** CC BY 4.0 for the preprint text.

This repository contains a small design-space model of a dual-gated passive scaffold: a single-type three-arm module with one geometric key, an asymmetric three-socket base, a global first release, and a thresholded second gate. The model asks what tolerances and selectivity are geometrically possible, how long Brownian capture would take, and how field period and site count trade against resolution, density, yield, and cost. It is deliberately not a device paper. The closest experimental precedent is DNA origami placement (DOP), which also uses shape complementarity for orientation; the distinction and the full prior-art check are in `Prior_art_check.md`.

## Files

| File | What it is |
|---|---|
| `Paper_draft_v0.1.md` | Main technical report draft (English, Markdown, 495 lines) |
| `Paper_draft_v0.1.html` | Styled HTML rendering (MathJax for equations, captions for figures) |
| `Paper_draft_v0.1.pdf` | 20-page PDF draft generated from the HTML with Edge |
| `Prior_art_check.md` | Prior-art search, closest precedents, and novelty positioning (Chinese) |
| `model.py` | Main model and figure generator |
| `make_fig0_architecture.py` | Generates the architecture schematic |
| `build_paper_pdf.py` | Markdown-to-HTML/PDF presentation builder (does not change the paper content) |
| `requirements.txt` | Python dependencies for the model and builder |
| `LICENSE` | MIT license for the Python code |
| `figures/` | Scheme 1 and Figures 1–6 (PNG) |
| `results/` | CSV tables used by the paper |

## Quick start

Use Python 3.12 with NumPy and Matplotlib. The current run used Python 3.12.14, NumPy 2.5.5, and Matplotlib 3.11.2. On a clean environment:

```powershell
pip install -r requirements.txt
python model.py --n 1000000
python make_fig0_architecture.py
python build_paper_pdf.py --pdf
```

The last command is optional and writes HTML/PDF; PDF generation currently requires Microsoft Edge on Windows. Monte Carlo seeds are fixed in `model.py`.

## Model in one paragraph

A rigid planar three-arm module has short arms of length `L` and one key arm of length `L(1+epsilon)`. Its base has three sockets at radii `L(1+epsilon)`, `L`, and `L`. The correct orientation is selected by the key arm/key socket pair; a strictly C3-symmetric module cannot orient. In the model, `g = delta/L` is the normalized contact tolerance and `kappa = epsilon L / delta` is the key selectivity. Capture is sampled by Monte Carlo; diffusion-limited encounter rates, a 1D standing-wave threshold, independent-site yield, redundancy, and cost bookkeeping are layered on top. The model does not claim a 10 nm pitch or a DNA-safe 200 nm illumination.

## Closest prior art

DOP already demonstrates shape-complementary orientation on lithographically patterned patches, with about 95% single-origami occupancy and orientation-matching yields in the 33–77% range after optimization. Shape-complementary lock-and-key interactions, programmed binding angles, electric-field actuation of DNA origami, and polyhedral design-space analyses are also established. The contribution claimed here is narrower: the specific two-gate sequence with a mobile keyed module and an asymmetric three-socket base, plus a reduced capture/yield/cost design-space model. `Prior_art_check.md` lists the closest works and the remaining search gaps.

## Selected results

- A key selectivity of `kappa >= 2` suppresses wrong-orientation capture in the rigid model. For this three-socket geometry, the optimized rigid-body residual of the wrong orientation is `kappa * delta / sqrt(3)`; it exceeds `delta` for `kappa > sqrt(3) ~= 1.732`, and at `kappa = 2` it is `1.155 delta`. The paper's `kappa >= 2` design rule is therefore conservative.
- At fixed `kappa = 2`, `p_correct` scales approximately as `g^3` over `0.04 <= g <= 0.30`; maintaining `kappa = 2` requires `epsilon = 2g`, so higher tolerance costs a longer key arm.
- Holding `epsilon = 0.20` instead exposes the tolerance/selectivity trade-off: `f_correct` is 1 up to `g = 0.10`, 0.903 at `g = 0.15`, 0.681 at `g = 0.20`, and 0.493 at `g = 0.30`.
- At 10 nM and `g = 0.20`, the per-site `t95` is about 1.89 min; at `g = 0.30`, about 0.50 min. Transport is not the bottleneck; the small correct-capture probability is.
- A period `p` gives activation width `w = (p/pi) arccos(1 - delta_E)`, a 2D-extrapolated areal address density `1/p^2`, and a maximum field gradient `2 pi E_a / p`. At `p = 100 nm` and `delta_E = 0.05`, `w = 10.1 nm` and the 2D-extrapolated density is `10^10 cm^-2`; the pitch is still 100 nm.
- Device yield is `Y = Y_base (Y_module q)^N` for independent sites; redundancy helps but multiplies module use and process steps.
- The base is not free: design reuse, physical master reuse, and per-device base cost are different cases.

## Known limitations

No experiments, no atomistic DNA simulation, no chemical gate kinetics, no hydrodynamics/surface effects. The geometry is planar and rigid; only cyclic orientations are considered. The angle-error factor `p_angle = erf(g_theta / sqrt(2) sigma_theta)` with `g_theta = g/(1+epsilon)` is a factorized approximation, not a joint shape/orientation Monte Carlo. The field is global and 1D; it creates a parallel periodic pattern, not random-access addressing. Yield assumes independent sites. The cost model has categories, not quotations. The 200 nm number is a field-wavelength scale, not a DNA-safe illumination wavelength.

## Citation and status

The preprint is authored by meng-lx, with affiliation Independent Researcher and correspondence meng-lx@qq.com. A preprint DOI and repository DOI are planned after the text is frozen. This is v0.1; the model and wording may change after review.

## License

The preprint text and figures are released under CC BY 4.0. The Python code is released under the MIT License; see `LICENSE`.
