#!/usr/bin/env python3
"""Plot the fixed-magnitude triangle's signed-current comparison."""

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from matplotlib.patches import Patch
import numpy as np

from verify_signed_restart import count_response, generator, max_qubit_current, qubit


COLORS = ["#e8e9ed", "#f2d8b9", "#327c77", "#69619f"]
LABELS = ["Zero or negative current", "Matched qubit has lower variance",
          "Matched-rate qutrit gain", "Above qubit rate ceiling"]


def panel(r_values, gamma_values, sine):
    region = np.empty((len(gamma_values), len(r_values)), dtype=int)
    for row, gamma in enumerate(gamma_values):
        for column, r in enumerate(r_values):
            j, d3 = count_response(r, generator(r, gamma, sine))
            if j <= 0:
                region[row, column] = 0
            elif j > max_qubit_current(r, gamma):
                region[row, column] = 3
            else:
                d2, _ = qubit(j, r, gamma)
                region[row, column] = 2 if d3 < d2 else 1
    return region


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    r = np.linspace(.64, .999, 241)
    gamma = np.linspace(0, .4, 251)
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11})
    fig, axes = plt.subplots(1, 3, figsize=(12, 4.9), sharex=True, sharey=True)
    fig.subplots_adjust(left=.083, right=.98, bottom=.23, top=.78, wspace=.10)
    titles = [r"$\phi=-\pi/2$", r"$\phi=0$ or $\pi$", r"$\phi=+\pi/2$"]
    for ax, sine, title in zip(axes, (-1, 0, 1), titles):
        ax.pcolormesh(r, gamma, panel(r, gamma, sine), cmap=ListedColormap(COLORS),
                      vmin=-.5, vmax=3.5, shading="nearest", rasterized=True)
        ax.scatter([.8], [.04], s=48, marker="o", facecolors="none", edgecolors="white",
                   linewidths=1.6)
        ax.set_title(title, pad=9)
        ax.set_xlim(r[0], r[-1])
        ax.set_ylim(gamma[0], gamma[-1])
        ax.set_xticks([.65, .75, .85, .95])
        ax.set_yticks([0, .10, .20, .30, .40])
        ax.tick_params(length=3, color="#414650")
        for spine in ax.spines.values():
            spine.set_color("#b2b5bc")
    axes[0].set_ylabel(r"Hidden restart rate $\gamma/\Gamma$")
    fig.text(.53, .145, r"Reverse-to-forward jump ratio $r=e^{-\Sigma}$",
             ha="center", color="#282e36")
    fig.text(.083, .94, "Signed-clock gain for the fixed qutrit", fontsize=18,
             weight="bold", color="#1f2732")
    fig.text(.083, .875, "Fixed coupling magnitudes and unit jump and Hamiltonian budgets."
             " The white circle marks the requested parameters.", color="#48515d")
    fig.legend([Patch(facecolor=c, edgecolor="#bfc3c9") for c in COLORS], LABELS,
               loc="lower center", bbox_to_anchor=(.53, .025), ncol=4, frameon=False,
               columnspacing=1.5, fontsize=9.3)
    fig.savefig(args.output, dpi=200, facecolor="white")


if __name__ == "__main__":
    main()
