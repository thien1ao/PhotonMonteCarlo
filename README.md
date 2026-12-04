# Monte Carlo Simulation of Photon Transport

This project implements the algorithm from the Scratchapixel lesson [Monte Carlo Simulation](https://www.scratchapixel.com/lessons/mathematics-physics-for-computer-graphics/monte-carlo-methods-in-practice/monte-carlo-simulation.html) (part of *Monte Carlo Methods in Practice*), rewritten in Python with NumPy.

![Transmitted photons for different slab thicknesses](assets/thickness_grid.png)

## What was done

1. **Implemented the lesson's algorithm**: free path sampling, photon weights, Russian roulette, Henyey–Greenstein scattering (see [Algorithm](#algorithm)).
2. **Reimplemented in Python using NumPy arrays** Instead of a loop over photons, all photons are traced simultaneously using NumPy arrays. Photons that escape the slab are terminated by Russian roulette.
3. **Reproduced the lesson's experiments:**
   - spatial distribution of transmitted photon weights,
   - increasing values of $d$ (the thickness of the slab) from $0$ to $2$ (`plot_thickness.py`),
   - multiple simulation passes: averaging the results of Monte Carlo approximations (`plot_passes.py`).

## Configuration

| Parameter | Default | Description |
|---|---:|---|
| `photons` | 100000 | Number of photon packets per simulation |
| `width` | 512 | Detector width in pixels |
| `height` | 512 | Detector height in pixels |
| `sigma_a` | 1.0 | Absorption coefficient $\sigma_a$ |
| `sigma_s` | 1.0 | Scattering coefficient $\sigma_s$ |
| `g` | 0.75 | Scattering anisotropy, $-1 < g < 1$ ($0$ = isotropic) |
| `detector_size` | 1.0 | Physical width and height of the detector |
| `roulette_threshold` | 0.001 | Photon weight threshold below which Russian roulette is applied |
| `roulette_survival` | 0.1 | Survival probability in Russian roulette |



## Multiple Simulation Passes

As discussed in the lesson, a single simulation of $N$ photons is generally insufficient to produce visually smooth, low-noise results. To reduce statistical noise, the simulation can be repeated multiple times using independent random photon paths. The resulting detector images are then averaged:

$$I_{\text{average}} = \frac{1}{M}\sum_{k=1}^{M} I_k$$

The standard deviation of statistical noise decreases as $\frac{1}{M}$. For example, averaging 16 independent passes reduces the noise by a factor of 4 compared to a single pass with the same number of photons.

![Progressive refinement](assets/passes_grid.png)

:exclamation: The images above use a logarithmic colour scale to make the scattered photon distribution visible. For $\sigma_t = 2$ and $d = 0.1$, the Beer–Lambert law gives an unscattered fraction of $e^{-\sigma_t d} \approx 82\%$. These photons keep their direction and strike the central detector pixel, which therefore dominates the image. On a linear scale, the scattered photons would be nearly invisible.

## Results

| Slab thickness $d$ | Transmittance $T$ | Reflectance $R_d$ | Absorbed $1 - T - R_d$ |
|---:|---:|---:|---:|
| 0.0 | 1.000 | 0.000 | 0.000 |
| 0.1 | 0.897 | 0.005 | 0.098 |
| 1.0 | 0.305 | 0.018 | 0.677 |
| 2.0 | 0.084 | 0.019 | 0.897 |
