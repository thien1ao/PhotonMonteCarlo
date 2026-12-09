import os
import sys

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LogNorm

from config import Config
from photon import simulate

OUT_DIR = "assets"


def save(fig, filename):
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, filename)
    fig.savefig(path, dpi=100)
    print(f"saved {path}")


def make_norm(images):
    values = np.concatenate([img[img > 0] for img in images])
    return LogNorm(vmin=values.min(), vmax=np.percentile(values, 99.9), clip=True)


def draw_detector(ax, image, norm, detector_size):
    cmap = plt.get_cmap("hot").copy()
    cmap.set_bad("black")

    half = detector_size / 2
    im = ax.imshow(np.ma.masked_equal(image, 0), cmap=cmap, norm=norm, origin="lower",
                        extent=[-half, half, -half, half], interpolation_stage="rgba")

    ax.set_xticks([-half, 0, half])
    ax.set_yticks([-half, 0, half])
    return im


def plot_passes(thickness=1.0, n_passes=16, snapshots_at=(1, 2, 4, 8, 16)):
    config = Config()
    rng = np.random.default_rng()

    total_grid = np.zeros((config.height, config.width))
    total_T = 0.0
    total_Rd = 0.0
    snapshots = {}

    for n in range(1, n_passes + 1):
        result = simulate(thickness, config, rng)
        total_grid += result.grid
        total_T += result.transmittance
        total_Rd += result.reflectance
        print(f"pass {n:2d}: T = {total_T / n:.4f}  Rd = {total_Rd / n:.4f}")

        if n in snapshots_at:
            snapshots[n] = total_grid / n

    norm = make_norm([snapshots[snapshots_at[0]]])

    fig, axes = plt.subplots(1, len(snapshots), figsize=(4 * len(snapshots), 4.6), constrained_layout=True)

    for ax, (n, image) in zip(axes, snapshots.items()):
        im = draw_detector(ax, image, norm, config.detector_size)
        ax.set_title(f"{n} passes ({n * config.photons:,} photons)")
    fig.colorbar(im, ax=axes, shrink=0.8, label="photon weight")

    save(fig, "passes_grid.png")


def plot_thickness(thicknesses=None, rows=3, cols=7):
    if thicknesses is None:
        thicknesses = np.linspace(0.0, 2.0, rows * cols)

    config = Config()
    rng = np.random.default_rng()

    results = []
    for d in thicknesses:
        result = simulate(d, config, rng)
        print(f"d = {d:.2f}  Rd = {result.reflectance:.4f}  T = {result.transmittance:.4f}")
        results.append(result)

    norm = make_norm([r.grid for r in results])

    fig, axes = plt.subplots(rows, cols, figsize=(3 * cols, 3.2 * rows), constrained_layout=True)

    for ax, d, result in zip(axes.flat, thicknesses, results):
        im = draw_detector(ax, result.grid, norm, config.detector_size)
        ax.set_title(f"d = {d:.2f}")
    fig.colorbar(im, ax=axes, shrink=0.6, label="photon weight")
    fig.suptitle(f"Transmitted photons on the detector ({config.photons:,} photons per thickness)")

    save(fig, "thickness_grid.png")


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which in ("passes", "all"):
        plot_passes()
    if which in ("thickness", "all"):
        plot_thickness()
