# High-tolerance dual-gated passive scaffolds: a design-space analysis of geometric selectivity, Brownian capture, and thresholded field addressing

> **Preprint v0.1** — 2026-12-15 — not peer reviewed.  
> **Status:** model study; no experimental data are reported.  
> **Author:** meng-lx  
> **Affiliation:** Independent Researcher  
> **Correspondence:** meng-lx@qq.com  
> **License:** CC BY 4.0  
> **Keywords:** DNA origami; self-assembly; field-controlled assembly; Brownian capture; geometric selectivity; yield; design space

---

## Abstract

Passive self-assembly of nanoscale building blocks is an attractive complement to top-down fabrication, but most field-controlled schemes are specified at the level of exact geometry and ideal activation. Here we analyze a minimal dual-gated passive scaffold that deliberately separates three functions: a single-type rigid three-arm module carries a geometric key; an asymmetric three-socket base selects orientation; and a second, thresholded field gates connection after a global first activation. We combine a rigid-body geometric model, diffusion-limited capture kinetics, a one-dimensional standing-wave activation model, and simple yield/cost bookkeeping. Monte Carlo and scaling analysis give a compact set of design rules. First, a strictly C3-symmetric module cannot distinguish 120° orientations; the minimal choice is one key arm and one matching socket. Second, the correct-capture probability per local placement scales approximately as $g^3$ for fixed key selectivity $\kappa=\varepsilon L/\delta=2$, where $g=\delta/L$. Third, $\kappa\gtrsim2$ suppresses wrong-orientation capture in the model, but maintaining $\kappa=2$ requires $\varepsilon=2g$, so higher tolerance demands a longer key arm. Fourth, at 10 nM the per-site $t_{95}$ ranges from hours at $g=0.06$ to minutes at $g=0.2$ under the assumed parameters. Fifth, a field period $p$ gives an activation width $w\approx(p/\pi)\sqrt{2\delta_E}$, a 2D-extrapolated areal address density $\sim1/p^2$, and a phase-error tolerance in radians that is independent of $p$. Sixth, device yield is exponentially sensitive to the number of sites $N$ and requires either high per-site success or redundancy. The model addresses periods of roughly 100 nm and activation widths of roughly 10 nm, not 10 nm pitch; the 100 nm-period example uses a 200 nm free-space mapping, not a DNA-safe illumination wavelength. All numbers are model outputs; no experimental realization is claimed. The purpose is to expose trade-offs and to provide falsifiable predictions for future single-site experiments.

---

## 1. Introduction

Bottom-up self-assembly is attractive because it can, in principle, place many nanoscale components in parallel without a serial writing step. DNA origami has made this idea concrete: a long scaffold and short staple strands can fold into prescribed two- and three-dimensional shapes with nanometre-scale addressability [9]. The field has since expanded from static structures to dynamic, reconfigurable, and responsive systems [2,7,8], and externally applied electric or surface-potential fields have been used to control DNA assembly on surfaces [4]. At the same time, manufacturing remains a practical bottleneck: large DNA origami structures require long scaffolds and hundreds of staples, multiple assembly and purification steps, and careful control of ionic conditions [1,3]. Simulation tools and good-practice guidelines have matured enough to support quantitative design studies [5,6], but a parameter-level design space is still missing for many proposed architectures.

This paper is not a proposal for a new lithography and does not claim a 10 nm pitch. It is a minimal design-space study of a *passive* scaffold that could be assembly-based and field-gated at the ~100 nm scale. The motivation is to answer a question that often appears after a schematic is drawn: *what combinations of manufacturing tolerance, orientation selectivity, capture time, field resolution, and yield are mutually compatible?* We deliberately avoid a full device proposal and instead ask what a simple, falsifiable model says about the trade-offs.

The architecture analyzed here has two gates and three ingredients. A single-type rigid three-arm module has one longer "key" arm and two short arms. An asymmetric base has one matching key socket and two short sockets. A first, global activation releases the module's anchor end; the module then docks by Brownian motion. A second, spatially thresholded field opens the connection end only in regions where the field exceeds a threshold. The base supplies the fine geometric address and orientation; the field supplies a coarser activation gate. This separation is the central design idea: *do not ask the module to carry three orthogonal chemical types if a geometric key can do the orientation job, and do not ask the field to resolve the finest feature if the base can do it.*

The ingredients are not new. DNA origami placement (DOP) already uses shape complementarity between a lithographically patterned patch and an origami to set in-plane orientation and position; DOP reports about 95% single-origami occupancy, and a recent optimization raised orientation-matching yield from 33% to 77% [11], with a recent review surveying lithographic placement more broadly [12]. Shape-complementary, non-base-pairing interactions and programmed binding angles provide geometric specificity without orthogonal chemical labels [13,14]. Electric fields actuate DNA origami [15], substrate potential changes origami adsorption and lattice order [4], and three-arm DNA origami motifs are established in membrane-model systems [18]. At the design level, high-dimensional polyhedral yield landscapes have been mapped for equilibrium assembly of patchy DNA-origami particles [16], and scalable production and chip integration remain active concerns [17,19].

What is not established, to our knowledge, is the particular reduced architecture analyzed here: a mobile single-type three-arm module with one geometric key, an asymmetric three-socket base, a global release followed by a thresholded field gate, and a design-space model that connects these geometric and kinetic variables to selectivity, capture time, yield, and cost. DOP fixes the patch on the substrate and relies on the shape of the origami; it does not add a mobile keyed module or a second field-gated connectivity step. The polyhedral design-space work addresses equilibrium yields of mutually interacting particles, not diffusion-limited capture with a spatially thresholded activation gate. We therefore claim neither the first use of shape-based orientation nor the first design-space treatment of self-assembly; the contribution is the specific combination and the falsifiable scaling and negative results in Sections 2–4.

The contribution is fourfold. (i) We formulate a minimal geometric model with an explicit symmetry-breaking key and show why a strictly C3-symmetric module cannot orient. (ii) We couple that geometry to diffusion-limited capture kinetics and to a thresholded standing-wave model. (iii) We derive design rules for selectivity, tolerance, capture time, field period, phase error, yield, and cost bookkeeping. (iv) We state what the model does not claim and give falsifiable predictions for single-site experiments. We do not claim that field-controlled DNA assembly itself is new; the novelty is the coupled design-space analysis and the negative results that follow from it.

## 2. Design concept and model

### 2.1 Architecture and scope

Scheme 1 shows the architecture. The module is a planar rigid three-arm star. Arm 1 is the key arm with length $L(1+\varepsilon)$; arms 2 and 3 have length $L$. The base has three sockets at the same three directions, with radii $L(1+\varepsilon)$, $L$, and $L$. The module is therefore *single-type* but *not* C3-symmetric: the key arm is the only feature that labels one direction. The base is likewise asymmetric, with one key socket.

![Scheme 1. Dual-gated passive scaffold. The module (left) is a single type with one long key arm; the base (right) has one matching key socket and two short sockets. The bottom row shows the intended sequence: global release of the anchor (A), Brownian capture at the base, thresholded field opening of the connection (B), and formation of a passive scaffold.</br>Source file: `figures/fig0_architecture.png`.](figures/fig0_architecture.png)

The two gates are treated differently in this paper. The first gate is assumed to be ideal and global: it releases the anchor end on all modules, with no spatial selectivity. The second gate is the one we model: a field pattern opens the connection end only where the local field is above a threshold. The chemical implementation of either gate—photolabile groups, ligand exchange, DNA strand displacement, or another mechanism—is outside the scope of the model. We model the gates as binary switches, not as chemical reaction networks.

The base is assumed to be fabricated externally; we do not assume self-bootstrapping. The base supplies the precise socket geometry and orientation. The field pattern supplies a coarser gate: we assume one address per field period, and a base array aligned to the pattern. If several sockets lie within one activated region, they share the same gate; the field alone does not distinguish them. This division is important for interpreting the address-density numbers below.

The model is material-agnostic. DNA origami, protein cages, or colloidal clusters could in principle provide a rigid three-arm module, but we do not assume any specific chemistry. The numerical examples use DNA-origami-scale dimensions ($L=30$ nm) for concreteness. The architecture is not proposed as a replacement for lithography; the relevant length scale is the period of the field pattern, not the 10 nm scale of advanced lithographic nodes.

### 2.2 Geometry and orientation selectivity

Let $\delta$ be the contact tolerance at a socket. Define

$$
g=\frac{\delta}{L},\qquad \kappa=\frac{\varepsilon L}{\delta}=\frac{\varepsilon}{g}. \tag{1}
$$

Here $g$ is the normalized docking tolerance and $\kappa$ is the key selectivity: the length difference between the key arm and a short arm, divided by the contact tolerance. For a planar rigid module, only cyclic orientations are considered. If the module is in sector $k\in\{0,1,2\}$, arm $i$ is paired with socket $i+k\pmod 3$. A capture is counted when all three arm tips lie within $\delta$ of their paired sockets. Sector $k=0$ is correct; $k=1,2$ are 120° wrong orientations. Mirror or flipped orientations are excluded because the module is assumed planar and rigid.

If the module is strictly C3-symmetric, the three arms are physically indistinguishable. An asymmetric base can create a preferred *position*, but it cannot tell which identical arm is which; the module has no internal label to match the base's key. The module itself must therefore contain a symmetry-breaking feature; a base asymmetry alone cannot label identical arms. The minimal choice used here is one key arm on the module and one matching key socket on the base. This point is a hard geometric constraint, not a tuning parameter.

The capture probability per local placement is estimated by Monte Carlo. For each sector, the module center is sampled uniformly in a disk of radius $R_c=L$, and the orientation is sampled in a window of width 1.2 rad around the sector center. A local sampling radius

$$
R_u=\min(5\delta,\,0.9L) \tag{2}
$$

is used to avoid wasting samples on impossible distances. If $f_{{\rm local},k}$ is the fraction of local samples satisfying the three-contact condition, the sector probability is

$$
p_k=f_{{\rm local},k}\,\frac{\Delta\theta}{2\pi}\left(\frac{R_u}{R_c}\right)^2, \tag{3}
$$

with $\Delta\theta=1.2$ rad. The quantities reported below are

$$
p_{\rm correct}=p_0,\quad
p_{\rm wrong}=p_1+p_2,\quad
p_{\rm total}=p_0+p_1+p_2,\quad
f_{\rm correct}=\frac{p_0}{p_{\rm total}}. \tag{4}
$$

All probabilities are per independent local placement, not per unit time. Each data point uses $N=1{,}000{,}000$ samples. The smallest correct-capture count is about 900, and the rarest wrong-capture count is 89, so the quoted smaller probabilities should be read as a few percent, not to the last digit. The rarest wrong-orientation point, $\kappa=1.5$, has a 95% confidence interval of $3.4\times10^{-6}$ to $5.5\times10^{-6}$. The local sampling window is intended to cover the capture basin at these parameters; runs with larger windows changed the reported probabilities by at most about 10%, which is included in the quoted uncertainty. The window is therefore a computational convenience, not an additional physical assumption.

For the wrong cyclic orientation, the key arm faces a short socket and one short arm faces the key socket, leaving two radial mismatches of $\kappa\delta$ and one matched contact. Minimizing the maximum residual over rigid translation and rotation gives $\kappa\delta/\sqrt{3}$ for this three-socket geometry; hence $\kappa>\sqrt{3}$ is the geometric exclusion threshold, while the conservative design rule $\kappa\gtrsim2$ used below is safe.

### 2.3 Brownian encounters and a mean-field kinetic layer

The module is approximated as a sphere of hydrodynamic radius $R_h=L/2$. Its diffusion coefficient and the Smoluchowski encounter rate with a target of radius $L$ are [10]

$$
D=\frac{k_BT}{6\pi\eta R_h},\qquad
k_{\rm enc}=4\pi D(R_h+L)=6\pi D L. \tag{5}
$$

For $L=30$ nm, $T=300$ K, and $\eta=10^{-3}$ Pa s, this gives $D=1.465\times10^{-11}$ m$^2$/s and $k_{\rm enc}=8.284\times10^{-18}$ m$^3$/s. A concentration $C$ in nM is converted by

$$
C[{\rm m^{-3}}]=C_{\rm nM}\times10^{-9}\times1000\times N_A. \tag{6}
$$

The effective correct and wrong capture rates are

$$
k_c=k_{\rm enc}C\,p_{\rm correct}\,p_{\rm angle}\,p_{\rm no\text{-}cross},\qquad
k_w=k_{\rm enc}C\,p_{\rm wrong}. \tag{7}
$$

Equation (7) is a mean-field construction, not a first-passage calculation. The Monte Carlo $p_{\rm correct}$ is the fraction of uniform local placements that fall in the capture basin. Multiplying it by a Smoluchowski encounter rate assumes that each encounter resamples that local distribution; a real diffusive encounter enters the interaction region with a non-uniform position and orientation distribution. A first-passage treatment would solve the Smoluchowski equation in position and orientation, which we do not attempt here. The absolute rates should therefore be read as order-of-magnitude estimates; the geometric scalings, selectivity, and parameter comparisons are the robust outputs.

The factor

$$
p_{\rm angle}={\rm erf}\!\left(\frac{g_\theta}{\sqrt2\,\sigma_\theta}\right),\qquad
g_\theta=\frac{\delta}{L(1+\varepsilon)}=\frac{g}{1+\varepsilon}. \tag{8}
$$

is the fraction of modules whose manufacturing angle error lies within the tolerance of the key arm; $\sigma_\theta$ is the standard deviation of the angle error. The short arms have the larger angular tolerance $g$, but the key arm is the limiting arm. This is a factorized approximation: it multiplies an ideal-shape Monte Carlo by a tolerance fraction rather than sampling shape errors and orientation jointly. The hydrodynamic radius is held at $R_h=L/2$; the key arm is treated as a thin appendage whose length does not change the body radius. This makes the absolute rates approximate and is adequate for the scaling comparison only. The factor $p_{\rm no\text{-}cross}$ is an assumed non-specific loss; the value 0.98 used here is a placeholder, not a fitted or measured number. It should be calibrated experimentally.

For a conservative design estimate, $p_{\rm angle}$ is applied to the correct channel only; the wrong channel is treated as shape-tolerant. This overstates wrong capture and understates clean yield. Treating both channels symmetrically would multiply $k_w$ by the same factor and shift the yield curves, but it would not change the geometry-only selectivity in Figure 1.

In the selective regime $\kappa>\sqrt3$ the wrong-orientation channel is geometrically excluded, so $p_{\rm wrong}=0$ and the per-site probability of at least one correct capture by time $t$ is

$$
q(t)=1-e^{-k_ct}. \tag{9}
$$

For $\kappa<\sqrt3$ a wrong capture can occupy a site; we do not interpret $q$ as a clean yield and do not use those points in the yield figures. The time by which 95% of sites have had at least one correct capture is

$$
t_{95}=\frac{-\ln 0.05}{k_c}. \tag{10}
$$

The model assumes a dilute bath, a reservoir that is not depleted, and independent sites. At 10 nM, $k_{\rm enc}C\approx49.9$ s$^{-1}$ per site: encounters are frequent. The bottleneck is not the encounter rate but the small probability that a local placement is in the correct position and orientation.

### 2.4 Thresholded field addressing

The second gate is modeled as a one-dimensional sinusoidal field along $x$; its activated regions are parallel stripes. With a bias $E_b$, amplitude $E_a$, and peak $E_{\rm peak}=E_b+E_a$,

$$
E(x)=E_b+E_a\cos\!\left(\frac{2\pi x}{p}\right), \tag{11}
$$

where $p$ is the pattern period. For normal incidence in a medium of index $n$, $p\approx\lambda/(2n)$; the numerical examples use $n=1$ and quote the free-space wavelength only as an order-of-magnitude mapping. The threshold is set a fraction $\delta_E$ of the amplitude below the peak,

$$
E_{\rm th}=E_{\rm peak}-\delta_E E_a. \tag{12}
$$

The full width in which $E(x)\ge E_{\rm th}$ is

$$
w=\frac{p}{\pi}\arccos(1-\delta_E)
\approx\frac{p}{\pi}\sqrt{2\delta_E}\quad(\delta_E\ll1). \tag{13}
$$

A phase error $\sigma_\phi$ shifts the pattern by

$$
\Delta x=\frac{p\,\sigma_\phi}{2\pi}, \tag{14}
$$

The one-dimensional field defines a line density, for one stripe per period,

$$
\rho_1=\frac{1}{p}. \tag{15}
$$

If the pattern is extended periodically along a second, orthogonal direction with the same period, the areal density is $\rho_2=1/p^2$. That second period is an explicit extra assumption, not a consequence of the one-dimensional model; Table 6 and Figure 5 report the 2D areal value as an extrapolation. 

The maximum first-order gradient is

$$
\left|\frac{dE}{dx}\right|_{\max}=\frac{2\pi E_a}{p}. \tag{16}
$$

Equation (16) is the reason for using a peak-referenced threshold rather than a gradient threshold: the gradient at a peak is zero, and the maximum gradient falls as $1/p$. At long periods it becomes progressively harder to trigger with a fixed gradient threshold. A threshold referenced to the peak–valley contrast depends on $\delta_E$, not directly on $p$. The 200 nm value in Table 6 is the free-space wavelength $\lambda=2p$ for the $p=100$ nm example, not the period; it is a field-addressing scale, not a claim that 200 nm light can illuminate DNA directly. DNA absorbs strongly in the deep ultraviolet, and a photochemical gate would require a separate chemistry and probably a longer wavelength or a two-photon scheme.

### 2.5 Yield, redundancy, and cost bookkeeping

For $N$ independent sites, with base yield $Y_{\rm base}$ and module yield $Y_{\rm module}$,

$$
Y=Y_{\rm base}\left(Y_{\rm module}\,q\right)^N. \tag{17}
$$

If each site is attempted up to $r$ times with fresh modules, and failed attempts can be removed or cleaned, the per-attempt success probability is $Y_{\rm module}q$ and the per-site success after $r$ attempts is

$$
Q_r=1-\left(1-Y_{\rm module}q\right)^r,\qquad
Y_r=Y_{\rm base}\,Q_r^N. \tag{18}
$$

This assumes a failed attempt does not permanently block the site; if it does, $r$ is not simply additive. Redundancy increases the number of modules, activation/cleanup steps, and detection events. We do not model those costs numerically, but the bookkeeping below charges $r$ modules and $r$ process steps per site. We distinguish three cost cases. Here $C_{\rm base}$ is the per-device base cost, $C_{\rm module}$ the cost of one module, $C_{\rm master}$ a master-template cost, $C_{\rm replica}$ the cost of one replica made from that master, $M$ the number of replicas, $C_{\rm step}$ the cost per layer per attempt, and $N_{\rm layer}$ the number of capture/activation layers. If the base is part of the device, the cost per device is

$$
C_{\rm device}=C_{\rm base}+N r\frac{C_{\rm module}}{Y_{\rm module}}+C_{\rm process}. \tag{19}
$$

If the base is a physical master that is replicated $M$ times, the master cost is amortized:

$$
C_{\rm device}=\frac{C_{\rm master}+M C_{\rm replica}}{M}
+N r\frac{C_{\rm module}}{Y_{\rm module}}+C_{\rm process}. \tag{20}
$$

If the base is only a *design* reuse (shared CAD, masks, or process recipes), there is no material amortization; the per-device base cost remains. The process cost can be approximated as

$$
C_{\rm process}=C_{\rm step}\,N_{\rm layer}\,r, \tag{21}
$$

This is a linear accounting, not a full cost model; rework and scrap would make the true cost higher. We do not assign numerical costs because no quotations or experimental yields are available. The purpose of Equations (19)–(21) is to prevent a common category error: *design reuse is not the same as physical reuse*.

### 2.6 Parameter values and numerical methods

Table 1 lists the nominal parameters. The geometry Monte Carlo uses 1,000,000 samples per point and fixed random seeds. The code is Python 3.12 with NumPy 2.5.5 and Matplotlib 3.11.2. The model is deterministic given the seeds. The figures and tables in this draft are generated by the accompanying code; no experimental data are used.

**Table 1. Nominal parameters used in the numerical examples.**

| Symbol | Meaning | Nominal value / range |
|---|---|---|
| $L$ | short arm length | 30 nm |
| $\varepsilon$ | fractional key-arm extension | 0.20 in the fixed-key case; $\varepsilon=2g$ in the fixed-$\kappa$ case |
| $g$ | normalized contact tolerance $\delta/L$ | 0.04–0.30 |
| $\delta$ | contact tolerance | $gL$; e.g. 3 nm at $g=0.1$ |
| $\kappa$ | key selectivity $\varepsilon/g$ | 2 (design target) |
| $\sigma_\theta$ | module angle-error standard deviation | 0.15 rad (8.6°) |
| $p_{\rm no\text{-}cross}$ | non-specific loss factor | 0.98 (placeholder) |
| $T$ | temperature | 300 K |
| $\eta$ | viscosity | $10^{-3}$ Pa s |
| $C$ | module concentration | 10 nM unless stated |
| $p$ | field period | 100–1000 nm |
| $\delta_E$ | threshold depth below peak | 0.01–0.20; nominal 0.05 |
| $\sigma_\phi$ | field phase error | 0–0.5 rad |
| $N$ | sites per device | 100 in examples |
| $r$ | redundant attempts per site | 1–7 |
| $Y_{\rm base}$ | base yield | 0.9 (illustrative) |
| $Y_{\rm module}$ | module yield | 1.0 (illustrative) |
| $N_{\rm MC}$ | Monte Carlo samples per point | 1,000,000 |

## 3. Results

### 3.1 Symmetry breaking and key selectivity

Figure 1b shows the fraction of correctly oriented captures at fixed $g=0.1$ as a function of $\kappa$. The correct-capture probability itself varies within about 20% across the sweep ($9.8\times10^{-5}$ to $1.2\times10^{-4}$), with no trend larger than the statistical scatter and the change in key geometry, while the wrong-capture probability falls as $\kappa$ increases. The total capture probability *decreases* as $\kappa$ increases, because wrong-orientation channels are being closed. This is the first negative result of the design: a faster total capture rate is not evidence of a better design. At $\kappa=0.2$, $p_{\rm wrong}=2.16\times10^{-4}$ and only 35% of captures are correct; at $\kappa=1.0$, 31% are wrong; at $\kappa=1.5$, about 3.6% are wrong. At $\kappa=2$, the wrong orientation is geometrically excluded: for the present three-socket geometry, after optimizing the rigid-body translation and rotation, the minimax mismatch is $\kappa\delta/\sqrt{3}=1.155\delta>\delta$, so $p_{\rm wrong}=0$ is not merely a sampling accident. The strict exclusion threshold is $\kappa>\sqrt{3}\approx1.732$; the same exclusion holds at $\kappa=3$ and 5.

![Figure 1. (a) Correct-capture probability per local placement versus normalized tolerance $g$ at fixed key selectivity $\kappa=2$; the dashed line is a guide proportional to $g^3$. (b) Fraction of captures that are correctly oriented versus key selectivity $\kappa$ at fixed $g=0.1$; the dashed vertical line marks the conservative design rule $\kappa=2$. Source file: `figures/fig1_capture_geometry.png`.](figures/fig1_capture_geometry.png)

Table 2 gives the key-selectivity sweep. The design rule within this model is

$$
\kappa=\frac{\varepsilon L}{\delta}\gtrsim2. \tag{22}
$$

This is a statement about the idealized rigid-body model. A real socket shape, DNA compliance, or additional chemistry could make the transition sharper or broader; the rule should be calibrated, not treated as a universal constant.

**Table 2. Key selectivity at fixed $g=0.1$ ($L=30$ nm, $\delta=3$ nm).**

| $\kappa$ | $p_{\rm correct}$ | $p_{\rm wrong}$ | $p_{\rm total}$ | $f_{\rm correct}$ |
|---:|---:|---:|---:|---:|
| 0.2 | $1.18\times10^{-4}$ | $2.16\times10^{-4}$ | $3.33\times10^{-4}$ | 0.353 |
| 0.4 | $1.18\times10^{-4}$ | $1.80\times10^{-4}$ | $2.98\times10^{-4}$ | 0.396 |
| 0.6 | $1.13\times10^{-4}$ | $1.32\times10^{-4}$ | $2.44\times10^{-4}$ | 0.461 |
| 0.8 | $1.22\times10^{-4}$ | $8.74\times10^{-5}$ | $2.09\times10^{-4}$ | 0.583 |
| 1.0 | $1.14\times10^{-4}$ | $5.14\times10^{-5}$ | $1.65\times10^{-4}$ | 0.689 |
| 1.2 | $1.11\times10^{-4}$ | $2.52\times10^{-5}$ | $1.36\times10^{-4}$ | 0.816 |
| 1.5 | $1.13\times10^{-4}$ | $4.25\times10^{-6}$ | $1.17\times10^{-4}$ | 0.964 |
| 2.0 | $1.10\times10^{-4}$ | 0 | $1.10\times10^{-4}$ | 1.000 |
| 3.0 | $1.07\times10^{-4}$ | 0 | $1.07\times10^{-4}$ | 1.000 |
| 5.0 | $9.84\times10^{-5}$ | 0 | $9.84\times10^{-5}$ | 1.000 |

### 3.2 Capture probability scales as $g^3$ under fixed selectivity

Figure 1a and Table 3 show the other family of designs: hold $\kappa=2$ and vary $g$. Because $\kappa=\varepsilon/g$, this requires $\varepsilon=2g$; the key arm grows with tolerance. In this family the correct-capture probability follows a power law,

$$
p_{\rm correct}\propto g^3 \tag{23}
$$

over the range shown. The exponent has a simple interpretation: two positional degrees of freedom contribute $g^2$, and the angular acceptance contributes a further factor of $g$. Doubling the tolerance increases the correct-capture probability by roughly $2^3=8$. The wrong-capture probability remains zero in this family because $\kappa$ is held at 2.

**Table 3. Fixed key selectivity $\kappa=2$: correct capture versus tolerance.**

| $g$ | $p_{\rm correct}$ | $f_{\rm correct}$ |
|---:|---:|---:|
| 0.04 | $6.99\times10^{-6}$ | 1.000 |
| 0.06 | $2.43\times10^{-5}$ | 1.000 |
| 0.08 | $5.78\times10^{-5}$ | 1.000 |
| 0.10 | $1.06\times10^{-4}$ | 1.000 |
| 0.15 | $3.50\times10^{-4}$ | 1.000 |
| 0.20 | $8.21\times10^{-4}$ | 1.000 |
| 0.25 | $1.54\times10^{-3}$ | 1.000 |
| 0.30 | $2.60\times10^{-3}$ | 1.000 |

The practical consequence is that a modest increase in allowed contact error can buy an order of magnitude in capture rate, but only if the key arm is lengthened to preserve $\kappa$. That lengthening is a manufacturing and packing cost, not a free lunch.

### 3.3 Fixed key length exposes the tolerance–selectivity trade-off

The fixed-$\kappa$ family answers "how long must the key be to tolerate this error?" The complementary question is "if the key cannot be made longer, how much tolerance can be allowed?" Figure 2 and Table 4 fix $\varepsilon=0.20$ and vary $g$; now $\kappa=0.20/g$ decreases, and wrong captures appear. At $g=0.15$ about 10% of captures are wrong; at $g=0.20$ about 32%; at $g=0.30$ about 51%. The total capture probability increases with $g$, but the fraction that is correct falls. This is the central trade-off of the architecture: *high tolerance without a correspondingly long key sacrifices orientation fidelity*.

![Figure 2. Fixed key length $\varepsilon=0.20$: correct and total capture probabilities versus $g$ (left), and fraction of correctly oriented captures (right). The dashed line marks the point at which $\kappa=2$ ($g=0.10$). Source file: `figures/fig6_fixed_eps.png`.](figures/fig6_fixed_eps.png)

**Table 4. Fixed key length $\varepsilon=0.20$: tolerance vs selectivity.**

| $g$ | $p_{\rm correct}$ | $p_{\rm wrong}$ | $f_{\rm correct}$ |
|---:|---:|---:|---:|
| 0.04 | $6.94\times10^{-6}$ | 0 | 1.000 |
| 0.06 | $2.39\times10^{-5}$ | 0 | 1.000 |
| 0.08 | $5.65\times10^{-5}$ | 0 | 1.000 |
| 0.10 | $1.08\times10^{-4}$ | 0 | 1.000 |
| 0.15 | $3.56\times10^{-4}$ | $3.84\times10^{-5}$ | 0.903 |
| 0.20 | $8.72\times10^{-4}$ | $4.09\times10^{-4}$ | 0.681 |
| 0.25 | $1.72\times10^{-3}$ | $1.37\times10^{-3}$ | 0.557 |
| 0.30 | $2.97\times10^{-3}$ | $3.06\times10^{-3}$ | 0.493 |

The two families should be reported together. The fixed-$\kappa$ family says what key length is needed for a target tolerance; the fixed-$\varepsilon$ family says what goes wrong if the key length is held fixed. A paper that reports only the first would overstate the benefit of tolerance; a paper that reports only the second would understate what a longer key can buy.

### 3.4 Capture times and per-site success

Table 5 and Figure 3 convert the geometric probabilities into times and per-site success probabilities using Equations (5)–(10). At 10 nM, $k_{\rm enc}C\approx49.9$ s$^{-1}$ per site. The correct capture rate is far smaller because $p_{\rm correct}$ is only $10^{-6}$–$10^{-3}$ and $p_{\rm angle}$ is below 1. The resulting $t_{95}$ values are nevertheless in the minute-to-hour range, not the second range, because the rare correct event is the bottleneck. Figure 3a plots $q(g)$ for several capture times at 10 nM; Figure 3b converts $q$ into an illustrative device yield for $N=100$.

![Figure 3. (a) Per-site probability $q$ of a clean capture by time $t$ versus normalized tolerance $g$ at 10 nM for several capture times (60–3600 s). (b) Device yield versus $g$ for $N=100$ at the same times (illustrative $Y_{\rm base}=0.9$, $Y_{\rm module}=1$). Source file: `figures/fig5_time_tolerance.png`.](figures/fig5_time_tolerance.png)

**Table 5. Capture kinetics at 10 nM ($L=30$ nm, $\sigma_\theta=0.15$ rad, $\kappa=2$, $p_{\rm no\text{-}cross}=0.98$).**

| $g$ | $p_{\rm correct}$ | $g_\theta$ | $p_{\rm angle}$ | $t_{95}$ (10 nM) | $q(300\ {\rm s})$ | $q(600\ {\rm s})$ | $q(1200\ {\rm s})$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.04 | $6.99\times10^{-6}$ | 0.0370 | 0.195 | 12.5 h | 0.0198 | 0.0392 | 0.0769 |
| 0.06 | $2.43\times10^{-5}$ | 0.0536 | 0.279 | 2.51 h | 0.0948 | 0.181 | 0.329 |
| 0.08 | $5.78\times10^{-5}$ | 0.0690 | 0.354 | 49.9 min | 0.259 | 0.452 | 0.699 |
| 0.10 | $1.06\times10^{-4}$ | 0.0833 | 0.421 | 22.8 min | 0.481 | 0.731 | 0.928 |
| 0.15 | $3.50\times10^{-4}$ | 0.1154 | 0.558 | 5.23 min | 0.943 | 0.997 | 1.000 |
| 0.20 | $8.21\times10^{-4}$ | 0.1429 | 0.659 | 1.89 min | 0.99964 | 1.000 | 1.000 |
| 0.25 | $1.54\times10^{-3}$ | 0.1667 | 0.733 | 0.907 min | 1.000 | 1.000 | 1.000 |
| 0.30 | $2.60\times10^{-3}$ | 0.1875 | 0.789 | 0.499 min | 1.000 | 1.000 | 1.000 |

Two interpretations matter. First, concentration can be traded for time: at $g=0.2$, $t_{95}$ is 18.9 min at 1 nM, 1.89 min at 10 nM, and 11.3 s at 100 nM. Second, $t_{95}$ is a *per-site* quantity. In a device with $N$ sites, all sites capture in parallel from the same bath, but the probability that all sites are clean at a fixed time is $q(t)^N$, not $q(t)$. The per-site $t_{95}$ is therefore not the device completion time.

### 3.5 Field period, activation width, and phase tolerance

Figure 4 and Table 6 summarize the field model. At $p=100$ nm and $\delta_E=0.05$, the activated width is $w=10.1$ nm. The one-dimensional field gives a line density $1/p=10^5$ cm$^{-1}$; with an additional orthogonal period, the 2D-extrapolated areal density is $1.0\times10^{10}$ cm$^{-2}$. At $p=500$ nm the width is 50.5 nm, the line density is $2.0\times10^4$ cm$^{-1}$, and the 2D extrapolation is $4.0\times10^{8}$ cm$^{-2}$. The phase-error condition for a 1σ shift smaller than the full width is $\sigma_\phi<2\arccos(1-\delta_E)=0.635$ rad; requiring a 1σ shift smaller than half the width gives $\sigma_\phi<0.317$ rad. This condition is independent of $p$ because both $\Delta x$ and $w$ scale linearly with $p$.

![Figure 4. (a) Activated width $w$ versus field period $p$ for several threshold depths $\delta_E$. (b) Position error normalized by the activated linewidth, $\Delta x/w$, versus phase error $\sigma_\phi$ for $p=100$ nm and $\delta_E=0.01,0.05,0.2$. Source file: `figures/fig2_field_threshold.png`.](figures/fig2_field_threshold.png)

**Table 6. Field-addressing examples ($\delta_E=0.05$). The line density is $1/p$; the areal density $1/p^2$ is a 2D extrapolation with a second orthogonal period.**

| $p$ (nm) | free-space $\lambda=2p$ (nm) | $w$ (nm) | $1/p$ (cm$^{-1}$) | $1/p^2$ (cm$^{-2}$, 2D extrap.) | $G_{\max}/E_a$ (nm$^{-1}$) |
|---:|---:|---:|---:|---:|---:|
| 100 | 200 | 10.1 | $1.0\times10^{5}$ | $1.0\times10^{10}$ | 0.0628 |
| 500 | 1000 | 50.5 | $2.0\times10^{4}$ | $4.0\times10^{8}$ | 0.0126 |
| 1000 | 2000 | 101.1 | $1.0\times10^{4}$ | $1.0\times10^{8}$ | 0.00628 |

![Figure 5. (a) 2D-extrapolated areal address density $1/p^2$ versus field period. (b) Normalized maximum gradient versus period. The top axis in (a) gives the free-space wavelength for $n=1$. Source file: `figures/fig4_wavelength_density.png`.](figures/fig4_wavelength_density.png)

Figure 5 summarizes the period dependence of address density and maximum gradient. The key negative result is that longer wavelength is not "more precise." A longer period gives a larger activation width and a lower address density; it does not give a smaller feature. The 100 nm-period example gives an activation width of about 10 nm, but the *pitch* is 100 nm, not 10 nm. The 2D-extrapolated areal density at a 100 nm period is 10$^{10}$ cm$^{-2}$; a 10 nm pitch would require 10$^{12}$ cm$^{-2}$. The model therefore does not reach the pitch scale that motivates advanced lithography, and the paper does not claim it does.

The 200 nm wavelength in Table 6 is a free-space mapping for $n=1$ and corresponds to $p=100$ nm; the period is 100 nm, not 200 nm. It is not a statement that 200 nm light is safe for DNA. If the second gate requires direct absorption by DNA, a longer wavelength or a two-photon process would be needed, and the corresponding period would be larger and the density lower. The scaling equations remain valid; the chemistry must be chosen separately.

### 3.6 Yield, redundancy, and the base-cost problem

Figure 6 and Table 7 show the yield consequences. With $Y_{\rm base}=0.9$ and $Y_{\rm module}=1$ as illustrative values, a device with $N=100$ sites and $g=0.20$ at $t=60$ s has $q=0.7955$ and $Y\approx1.0\times10^{-10}$. Increasing the capture time to 300 s raises $q$ to 0.99964 and $Y$ to about 0.87. At $g=0.30$ and 60 s, $q=0.9975$ and $Y\approx0.70$. Redundancy can also rescue a low $q$: at $q=0.7955$, $r=3$ gives $Q_3\approx0.9914$ and $Y\approx0.38$, but at the cost of three times the modules and process steps. The yield is exponentially sensitive to $N$; a per-site success of 0.99 is not enough for 100 sites without redundancy.

![Figure 6. (a) Device yield versus number of sites $N$ for three per-site success probabilities taken from the model at 60 s and 10 nM. (b) Yield at $N=100$ versus redundant attempts per site $r$ for the same $q$ values. Source file: `figures/fig3_yield_redundancy.png`.](figures/fig3_yield_redundancy.png)

**Table 7. Yield and redundancy at $N=100$ ($Y_{\rm base}=0.9$, $Y_{\rm module}=1$, illustrative).**

| $g$ | $q(60\ {\rm s})$ | $Y$ ($r=1$) | $Y$ ($r=2$) | $Y$ ($r=3$) |
|---:|---:|---:|---:|---:|
| 0.20 | 0.7955 | $1.0\times10^{-10}$ | $1.3\times10^{-2}$ | 0.381 |
| 0.25 | 0.9633 | $2.1\times10^{-2}$ | 0.786 | 0.896 |
| 0.30 | 0.9975 | 0.703 | 0.899 | 0.900 |

The base itself is a fabrication problem, not a free component. A base array with a 100 nm period and one address per period has $10^{10}$ addresses per cm$^2$; making that array, and making it with acceptable yield, is a separate challenge. The model treats $Y_{\rm base}$ and $C_{\rm base}$ as parameters. It does not model how the base is made, how it is aligned to the field pattern, or how its defects correlate across sites. If the base is a large DNA origami array, its own assembly yield may dominate the device yield; if it is a lithographic template, its cost and defect density must be included. The three cost cases in Equations (19)–(21) make this explicit. "The base is reusable" is not a cost argument unless the base is a physical master that is replicated; if every device carries its own base, the base cost is paid every time.

## 4. Discussion

### 4.1 Design rules

The model supports the following design rules, all conditional on its assumptions:

1. **Break the symmetry deliberately.** A strictly C3-symmetric module cannot label its three arms. A key arm on the module and a matching key socket on the base are the minimal symmetry-breaking pair. An asymmetric base alone is not enough if the arms are identical.
2. **Choose $\kappa\gtrsim2$ for orientation fidelity.** For this three-socket geometry, the wrong orientation is minimax-excluded for $\kappa>\sqrt{3}$; at $\kappa=2$ the optimized residual is $1.155\delta$, and no wrong captures appear in 1,000,000 samples. At $\kappa=1.5$ about 3.6% of captures are wrong; at $\kappa=1$ about a third. Real shapes and chemistry may shift this threshold.
3. **Budget the key arm with tolerance.** For fixed $\kappa=2$, $p_{\rm correct}\propto g^3$ and $\varepsilon=2g$. A higher tolerance is not free: it requires a longer key arm. If the key cannot be lengthened, the fixed-$\varepsilon$ curve shows the loss of orientation fidelity.
4. **Treat angle error as a multiplicative loss.** The factor $p_{\rm angle}={\rm erf}(g_\theta/\sqrt2\sigma_\theta)$ with $g_\theta=g/(1+\varepsilon)$ is a first approximation. For $\sigma_\theta=0.15$ rad, $g=0.2$ gives $g_\theta=0.143$ and $p_{\rm angle}=0.659$; $g=0.3$ gives $g_\theta=0.188$ and $p_{\rm angle}=0.789$. A rough target is $g_\theta\gtrsim2\sigma_\theta$.
5. **Do not confuse capture speed with fidelity.** Lower $\kappa$ increases the total capture probability by opening wrong channels. A design optimized for total rate can be dominated by wrong orientations.
6. **Transport is fast; selectivity is slow.** At 10 nM, the encounter rate is about 49.9 s$^{-1}$ per site. The minute-to-hour capture times come from the small correct-capture probability, not from diffusion to the target. Brownian motion is a parallel transporter, not the main bottleneck.
7. **Field period trades width against density.** $w\approx(p/\pi)\sqrt{2\delta_E}$ and the 2D-extrapolated areal address density is $\rho=1/p^2$. A 100 nm period gives a 10 nm activation width and $10^{10}$ cm$^{-2}$; a 500 nm period gives 50 nm and $4\times10^{8}$ cm$^{-2}$. The 100 nm case is not a 10 nm pitch. Phase tolerance is set by $\delta_E$, not by $p$ for the 1σ condition.
8. **Use a peak-referenced threshold, not a gradient threshold.** The maximum gradient is $2\pi E_a/p$; longer periods make a fixed gradient threshold weaker. A threshold referenced to the peak–valley contrast depends on $\delta_E$ instead.
9. **Yield is exponential in $N$, not linear in $q$.** At $N=100$, a per-site success of 0.99 still leaves only a modest device yield; redundancy or longer capture time is required. Redundancy multiplies module use and process steps.
10. **Keep the cost categories separate.** A per-device base, a physical master that is replicated, and a design-only reuse are three different cost models. Do not claim "reusable" without specifying which one.
11. **Do not equate 200 nm with DNA safety.** The 200 nm number is a field-wavelength example. Direct DNA photochemistry in the deep UV would require a different trigger chemistry and probably a longer wavelength or two-photon scheme.
12. **The model is a design-space tool, not a device demonstration.** Its numbers are hypotheses to be tested; its value is in the trade-offs and negative results.

### 4.2 Falsifiable predictions

The model makes predictions that can be tested with single-site experiments before a full device is built:

- **Scaling of correct capture with tolerance.** At fixed $\kappa=2$, measure $p_{\rm correct}$ as a function of $g=\delta/L$ over the range 0.04–0.20. The model predicts $p_{\rm correct}\propto g^3$ (with the caveat that the key arm must lengthen as $\varepsilon=2g$).
- **Selectivity transition.** At fixed $g=0.1$, measure the fraction of correctly oriented captures as a function of $\kappa=\varepsilon L/\delta$. The model predicts a transition near $\kappa\approx2$, from substantial wrong orientation below 2 to negligible wrong orientation above 2.
- **Capture-time scaling.** Measure $t_{95}$ versus concentration and tolerance at a fixed module geometry. The model predicts the minute-to-hour range at 10 nM and the approximate $1/C$ scaling of capture time.
- **Field-width scaling.** Measure the activated width $w$ versus period $p$ and threshold depth $\delta_E$. The model predicts $w\propto p\sqrt{\delta_E}$ for small $\delta_E$.
- **Phase-error shift.** Measure the position shift of an activated feature versus phase error. The model predicts $\Delta x=p\sigma_\phi/(2\pi)$.

A falsification of any of these scalings would require changing the geometric or kinetic part of the model, not merely refitting a single parameter. In particular, if the measured $p_{\rm correct}$ does not scale as $g^3$, the rigid-body capture model is wrong; if the selectivity transition is much broader than predicted, the single-key geometry is insufficient and additional shape or chemical selectivity is needed. This is the sense in which the model is testable without a full device.

### 4.3 Relation to existing work

The ingredients of the architecture are not new. DNA origami provides programmable geometry and addressability [9], and applications now range from nanostructures to functional materials and devices [8]. Dynamic DNA systems respond to electric, magnetic, optical, and chemical inputs [2,7], and field-controlled assembly on surfaces has been demonstrated [4]. The manufacturing literature is explicit about the cost and yield challenges of large DNA origami [1,3]; microfluidic and process integration are being explored as routes to scalability [3]. Simulation and modeling also have established practices and tools [5,6]. Our contribution is not to claim that any of these ingredients is new, but to couple them in a minimal design-space model that makes the trade-offs explicit. In particular, the negative results—C3 symmetry is insufficient, total capture rate can be misleading, fixed key length limits tolerance, and the base is not free—are the parts most likely to be useful before experimental effort is committed.

The model also differs from a device paper in what it claims. It does not claim a new lithographic resolution, a new self-assembly mechanism, or a complete chemical implementation. It claims that, under a small set of explicit assumptions, the architecture has a computable design window and a set of testable predictions. That is a narrower claim, but it is one that a pre-experimental study can support.

### 4.4 Limitations and future work

The model has ten limitations that should be read as part of the result:

1. **No experimental data.** All numbers are model outputs. No claim of feasibility, yield, or manufacturability is made.
2. **No atomistic or coarse-grained DNA simulation.** The module is a rigid body. DNA bending, base stacking, ionic effects, and folding paths are absent. The model is a design-space model at the geometric and kinetic level, not a molecular simulation.
3. **No chemical gate kinetics.** The first and second gates are treated as ideal binary switches. Protecting-group efficiency, reaction rates, side reactions, and DNA damage are not modeled.
4. **No hydrodynamics or surface effects.** The capture model uses a Smoluchowski encounter rate and assumes a dilute, well-mixed bath. Flow, depletion, surface blocking, non-specific adsorption, and crowding are absent. The value $p_{\rm no\text{-}cross}=0.98$ is a placeholder.
5. **The geometry is highly simplified.** The module is a planar rigid three-arm star, the sockets are points, and only cyclic orientations are considered. Real socket shapes, compliance, and three-dimensional orientations would change the capture probabilities.
6. **The angle-error factor is factorized.** $p_{\rm angle}$ multiplies an ideal-shape Monte Carlo; shape error and orientation are not sampled jointly. This may over- or underestimate the loss. A joint Monte Carlo is a natural next step.
7. **The field model is one-dimensional and global.** It assumes a sinusoidal field, a single threshold, and an infinite plane. The field activates all peaks in parallel; it does not provide random-access addressing of one site at a time. Near-fields, polarization, detector point-spread functions, non-sinusoidal waveforms, nonlinear threshold materials, thermal effects, and finite field uniformity are not modeled.
8. **The yield model assumes independent sites.** It does not include spatial correlations, base defects, field non-uniformity, or batch-to-batch variation. The values $Y_{\rm base}=0.9$ and $Y_{\rm module}=1$ are illustrative, not calibrated.
9. **The cost model has no numbers.** It provides bookkeeping categories, not a cost estimate. The base array may dominate the cost and is not modeled.
10. **There is only one module type.** Multi-type assembly would require orthogonal activation and connection chemistries. That is deliberately outside the scope of this paper; it would reintroduce the manufacturing burden that the single-type design tries to avoid.

Future work should proceed in the order of the falsifiable predictions: first, a single-site experiment with a rigid module and an asymmetric base to measure $p_{\rm correct}(g)$ and $f_{\rm correct}(\kappa)$; second, a field-width and phase-error experiment; third, a joint shape-error Monte Carlo and a more realistic socket geometry; fourth, a base-fabrication and cost study. Only after those steps would a multi-site device and a multi-type extension be meaningful. A full atomistic or coarse-grained simulation could be used to refine the module geometry, but it would not replace the need for single-site capture measurements.

## 5. Conclusion

We analyzed a minimal dual-gated passive scaffold in which a single-type three-arm module carries a geometric key, an asymmetric base selects orientation, a global first gate releases the anchor, and a thresholded field opens the connection gate. The model is deliberately small: rigid geometry, diffusion-limited capture, a one-dimensional field, and independent-site yield. Within those assumptions, several results stand out. A strictly C3-symmetric module cannot orient; the minimal choice is a key arm and matching socket. The correct-capture probability per local placement scales approximately as $g^3$ at fixed key selectivity $\kappa=2$, but maintaining $\kappa=2$ requires a longer key arm as tolerance grows. Fixing the key length instead exposes a tolerance–selectivity trade-off: higher $g$ increases total capture but lowers the correct fraction. At 10 nM, per-site capture times range from hours to minutes over the accessible tolerance range; transport is not the bottleneck. A field period $p$ gives an activation width $w\approx(p/\pi)\sqrt{2\delta_E}$ and a 2D-extrapolated areal address density $1/p^2$; longer wavelength is coarser and sparser, not more precise, and the 100 nm-period case is not a 10 nm pitch. Yield is exponential in the number of sites and requires either high per-site success or redundancy. The base is not free: design reuse, physical master reuse, and per-device base cost are different problems.

These results are not a claim of a working device. They are a design-space analysis and a set of falsifiable predictions. The most useful next step is a single-site capture experiment, not a larger simulation. If the predicted scalings hold, the architecture deserves a fuller study; if they fail, the model should be changed rather than fitted. That is the standard this preprint asks to be judged by.

## 6. Code, data, and reproducibility

- **Code:** `model.py` (geometry, capture kinetics, field model, yield, figures); `make_fig0_architecture.py` (Scheme 1).
- **Run:** `python model.py --n 1000000` with Python 3.12.14, NumPy 2.5.5, Matplotlib 3.11.2.
- **Tables:** `results/capture_geometry.csv`, `results/key_selectivity.csv`, `results/fixed_eps_tradeoff.csv`, `results/design_window.csv`, `results/design_window_time.csv`.
- **Figures:** Scheme 1 = `figures/fig0_architecture.png`; Fig. 1 = `figures/fig1_capture_geometry.png`; Fig. 2 = `figures/fig6_fixed_eps.png`; Fig. 3 = `figures/fig5_time_tolerance.png`; Fig. 4 = `figures/fig2_field_threshold.png`; Fig. 5 = `figures/fig4_wavelength_density.png`; Fig. 6 = `figures/fig3_yield_redundancy.png`.
- **Reproducibility:** all Monte Carlo points use fixed seeds; the exact seed values are in `model.py`. The smallest correct-capture count is about 900 and the rarest wrong-capture count is 89; the quoted smaller probabilities should be read as a few percent, not to the last digit.

A version of this draft and the code will be deposited on a preprint server and archived with a DOI. The current file is a working draft; it is not peer reviewed.

## 7. Declarations

**Author contributions.** The author conceived the study, checked the model and results, and is responsible for the content. AI assistance is disclosed below.

**Competing interests.** None declared.

**Funding.** None.

**License.** CC BY 4.0.

**AI-use statement.** An AI assistant was used for code generation, numerical checks, figure generation, and language editing. The author reviewed the outputs and is responsible for the final content. The model, assumptions, and limitations are stated explicitly so that readers can judge them independently.

**Acknowledgments.** The author used an AI assistant (DeepSeek) for drafting, calculations, code, and language editing. The author is responsible for all content.

## 8. References

[1] A. K. Yadav, D. Verma, D. Bhatia. From Blueprint to Breakthrough: How Far Can We Fold DNA Origami for Nano-Enabled Technologies? *JACS Au* **2026**, *6*, 3572–3604. DOI: 10.1021/jacsau.5c01315.

[2] D. Duke, S. Sterling, T. Teng, A. Altunina, I. V. Martynenko, Y. Ke, C. E. Castro, G. Arya. Dynamic DNA superstructures with emergent functions. *Nanoscale Horizons* **2025**, *10*, 2828–2840. DOI: 10.1039/D5NH00436E.

[3] A. Shah, A. Nayak, G. Ramirez-Alvarado, G. Sun, D. Mathur, S. Sensale. From bench to chip: microfluidic integration for scalable DNA origami manufacturing and actuation. *Nanotechnology* **2026**, *37*, 332001. DOI: 10.1088/1361-6528/ae93be.

[4] A. Omoboye, B. K. Pothineni, G. Grundmeier, Z. She, A. Keller. Surface potential-dependent assembly of DNA origami lattices at SiO$_2$ surfaces. *RSC Applied Interfaces* **2025**, *2*, 1424–1434. DOI: 10.1039/D5LF00169B.

[5] S. Haggenmueller, M. Matthies, M. Sample, P. Šulc. How We Simulate DNA Origami. *Small Methods* **2025**, *9*, e2401526. DOI: 10.1002/smtd.202401526.

[6] C. Chipot, J. Gao, B. Roux, A. A. Hassanali, B. Kirchner, J.-E. Shea. Good Practices for Simulation Studies Published in The Journal of Physical Chemistry B. *J. Phys. Chem. B* **2026**, *130*, 6021–6023. DOI: 10.1021/acs.jpcb.6c02914.

[7] R. Li, A. S. Madhvacharyula, Y. Du, H. K. Adepu, J. H. Choi. Mechanics of dynamic and deformable DNA nanostructures. *Chemical Science* **2023**, *14*, 8018–8046. DOI: 10.1039/D3SC01793A.

[8] L. Xiao, X. Hu, Z. Zhou, X. Xie, S. Huang, M. Ji, A. Xu, Y. Tian. Diverse applications of DNA origami as a cross-disciplinary tool. *Nanoscale* **2025**, *17*, 10411–10432. DOI: 10.1039/D4NR04490H.

[9] P. W. K. Rothemund. Folding DNA to create nanoscale shapes and patterns. *Nature* **2006**, *440*, 297–302. DOI: 10.1038/nature04586.

[10] H. C. Berg. *Random Walks in Biology*. Princeton University Press, 1993.

[11] S. Zhou, Y. Wang, D. He, N. Cui, Z. Wei, D. Ye, W. Fang, S. Jia. Suppression of Aggregation Enhances Placement Fidelity of Asymmetrical Right Triangle DNA Origami. *JACS Au* **2026**, *6*, 3414–3421. DOI: 10.1021/jacsau.6c00423.

[12] A. V. Shnitko et al. DNA Self-Assembly on Lithographic Patterns: Fabrication Methods. *Small Methods* **2026**, *10*, e01709. DOI: 10.1002/smtd.202501709.

[13] T. Gerling, K. F. Wagenbauer, A. M. Neuner, H. Dietz. Dynamic DNA devices and assemblies formed by shape-complementary, non-base pairing 3D components. *Science* **2015**, *347*, 1446–1452. DOI: 10.1126/science.aaa5372.

[14] R. Saha, D. Hayakawa, T. E. Videbæk, M. Price, W.-S. Wei, J. Pombo, D. Duke, G. Arya, G. M. Grason, W. B. Rogers, S. Fraden. Modular programming of interaction and geometric specificity enables assembly of complex DNA origami nanostructures. *Nature Communications* **2025**, *16*, 11392. DOI: 10.1038/s41467-025-66195-9.

[15] A.-K. Pumm et al. A DNA origami rotary ratchet motor. *Nature* **2022**, *607*, 492–498. DOI: 10.1038/s41586-022-04910-y.

[16] M. C. Hübl, T. E. Videbæk, D. Hayakawa, W. B. Rogers, C. P. Goodrich. A polyhedral structure controls programmable self-assembly. *Nature Physics* **2026**, *22*, 294–301. DOI: 10.1038/s41567-025-03120-3.

[17] F. Praetorius, B. Kick, K. L. Behler, M. N. Honemann, D. Weuster-Botz, H. Dietz. Biotechnological mass production of DNA origami. *Nature* **2017**, *552*, 84–87. DOI: 10.1038/nature24650.

[18] C. M. A. Journot, V. Ramakrishna, M. I. Wallace, A. J. Turberfield. Modifying Membrane Morphology and Interactions with DNA Origami Clathrin-Mimic Networks. *ACS Nano* **2019**, *13*, 9973–9979. DOI: 10.1021/acsnano.8b07734.

[19] A. Michelson et al. Scalable fabrication of chip-integrated 3D-nanostructured electronic devices via DNA-programmable assembly. *Science Advances* **2025**, *11*, eadt5620. DOI: 10.1126/sciadv.adt5620.
