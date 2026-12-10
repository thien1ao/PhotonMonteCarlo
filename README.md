# Monte Carlo Simulation of Photon Transport

![Title](Images/Title.png)

This repository contains an implementation of the algorithm presented in the Scratchapixel lesson [Monte Carlo Simulation](https://www.scratchapixel.com/lessons/mathematics-physics-for-computer-graphics/monte-carlo-methods-in-practice/monte-carlo-simulation.html).

Note that this README provides only a brief overview of the main steps, while a more detailed explanation can be found in the original lesson.

## Key Features

- Implemented the Monte Carlo simulation with free path sampling, photon weights, Russian roulette and Henyey–Greenstein scattering.
- Vectorized the simulation with NumPy.
- Recreated the experiment showing the influence of slab thickness.
- Visualized the results using Matplotlib.

## Base Configuration
| Parameter | Default | Description |
|---|---:|---|
| `photons` | 100000 | Number of photon per simulation |
| `width` | 512 | Detector width in pixels |
| `height` | 512 | Detector height in pixels |
| `sigma_a` | 1.0 | Absorption coefficient |
| `sigma_s` | 1.0 | Scattering coefficient |
| `g` | 0.75 | Scattering anisotropy |
| `detector_size` | 1.0 | Physical width and height of the detector |
| `roulette_threshold` | 0.001 | Photon weight threshold |
| `roulette_survival` | 0.1 | Survival probability |

## Slab Thickness Grid
![Title](assets/thickness_grid.png)

## Multiple Simulation Pass

As discussed in the lesson, a single simulation of (N) photons often produces noisy results. To reduce statistical noise, the simulation can be repeated with independent random photon paths. The resulting detector images are then averaged:

$$
I_{\text{average}} = \frac{1}{M}\sum_{k=1}^{M} I_k
$$

The standard deviation of the noise decreases proportionally to $\frac{1}{\sqrt{M}}$. For example, averaging 16 independent passes reduces the noise by a factor of 4 compared to a single pass with the same number of photons.

![Progressive refinement](assets/passes_grid.png)

> Note that the images above use a logarithmic color scale to make the scattered photon distribution visible. For $\sigma_t$ = 2 and d = 0.1 , the Beer–Lambert law gives an unscattered fraction of $e^{-\sigma_t d}$ ≈ 82. These photons retain their original direction and reach the central detector pixel, which therefore dominates the image.

## Results

| Slab thickness $d$ | Transmittance $T$ | Reflectance $R_d$ | Absorption $1 - T - R_d$ |
|---:|---:|---:|---:|
| 0.0 | 1.000 | 0.000 | 0.000 |
| 0.1 | 0.897 | 0.005 | 0.098 |
| 1.0 | 0.305 | 0.018 | 0.677 |
| 2.0 | 0.084 | 0.019 | 0.897 |

