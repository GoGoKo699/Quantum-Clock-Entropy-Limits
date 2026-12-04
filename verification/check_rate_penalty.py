"""Check the qutrit precision penalty in units with forward rate one."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
from scipy.linalg import solve

from check_frontier import (
    port_generators,
    rate_ceiling,
    resonant_at_rate,
    resonant_fano,
    stationary_density,
)
from run_checks import block_moments, cumulants, require, vec


SEED = 481
REVERSE_RATIO = 0.5
BUDGET = 1.0


def check_qutrit(hamiltonian: np.ndarray, ratio: float, budget: float) -> dict:
    model = port_generators(hamiltonian, ratio)
    rho = stationary_density(model)
    pa, pb, pc = np.diag(rho).real
    tilt = cumulants(model)
    block = block_moments(model)
    current, fano = tilt["current"], tilt["fano"]
    j3 = rate_ceiling(3, ratio, budget)
    kappa = (1 + ratio) / (4 * budget**2)
    rate_gap = j3 - current
    relative_gap = rate_gap / j3
    extra_population = pc - ratio * pa
    purity_slack = pa - pb - kappa * current
    h_squared = float(np.linalg.norm(hamiltonian[:2, 2])**2)
    h_bound = 16 * budget**4 / current**2 * relative_gap * (
        1 + current * (1 - ratio) / (ratio * (1 + 2 * ratio))
    )

    require(0 < current < j3, "Positive active qutrit rate below the ceiling")
    require(abs(current - (pb - ratio * pa)) < 1e-9, "Population current identity")
    require(extra_population >= -1e-8 and purity_slack >= -1e-8, "Nonnegative deficits")
    deficit_error = abs(relative_gap - extra_population
                        - (1 + 2 * ratio) * purity_slack / (1 - ratio))
    require(deficit_error < 1e-8, "Rate and occupation deficit identity")
    require(h_squared <= h_bound * (1 + 1e-7), "Spectator coupling bound")

    killed = model["full"] - model["plus"]
    integrated = solve(-killed, vec(model["pa"])).reshape((3, 3), order="F")
    mean_time = block["mean_time"]
    require(abs(integrated[2, 2].real / mean_time - pc) < 1e-8,
            "Regenerative spectator occupation")
    second_time_bound = ratio * mean_time * pc**2 / (4 * h_squared)
    fano_bound = current * ratio * pc**2 / (4 * h_squared) - 1 / current
    require(block["second_time"] >= second_time_bound * (1 - 1e-7),
            "Waiting-time second moment bound")
    require(fano >= fano_bound - 1e-8, "Spectator Fano bound")
    require(abs(block["current"] - current) < 1e-8, "Independent current agreement")
    fano_disagreement = abs(block["fano"] - fano) / max(1, abs(fano))
    require(fano_disagreement < 1e-7, "Independent Fano agreement")
    return dict(current=current, rate_gap=rate_gap, fano=fano,
                rate_gap_times_fano=rate_gap * fano, spectator_population=float(pc),
                deficit_error=float(deficit_error),
                coupling_bound_ratio=h_squared / h_bound,
                second_moment_bound_ratio=second_time_bound / block["second_time"],
                relative_fano_disagreement=fano_disagreement)


def check_complex_samples() -> dict:
    rng = np.random.default_rng(SEED)
    rows = []
    for ratio in (0.15, 0.5, 0.8):
        for budget in (0.3, 1.0, 2.0):
            for _ in range(12):
                sample = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
                hamiltonian = sample + sample.conj().T
                smallest, largest = np.linalg.eigvalsh(hamiltonian)[[0, -1]]
                hamiltonian -= np.eye(3) * (smallest + largest) / 2
                hamiltonian *= 2 * budget / (largest - smallest)
                rows.append(check_qutrit(hamiltonian, ratio, budget))
    return dict(cases=len(rows), maximum_deficit_error=max(row["deficit_error"] for row in rows),
                maximum_coupling_bound_ratio=max(row["coupling_bound_ratio"] for row in rows),
                maximum_second_moment_bound_ratio=max(row["second_moment_bound_ratio"] for row in rows),
                maximum_fano_disagreement=max(row["relative_fano_disagreement"] for row in rows))


def check_extended_interval() -> dict:
    ratio, budget = REVERSE_RATIO, BUDGET
    j2, j3, j4 = (rate_ceiling(d, ratio, budget) for d in (2, 3, 4))
    kappa = (1 + ratio) / (4 * budget**2)
    j0 = (j3 + j4) / 2
    coupling_coefficient = 16 * budget**4 / j0**2 * (
        1 + j3 * (1 - ratio) / (ratio * (1 + 2 * ratio))
    )
    population_floor = ratio * j0 * (1 + kappa) / (1 - ratio)
    coefficient = j0 * ratio * population_floor**2 / (4 * coupling_coefficient)
    upper_fano = (1 + ratio) / (1 - ratio)
    width = j3 * min(1 - j0 / j3, coefficient / (upper_fano + 1 / j0))
    target = j3 - width / 2
    comparator = resonant_at_rate(target, ratio)
    result = cumulants(port_generators(comparator, ratio))
    lower_fano = coefficient * j3 / (j3 - target) - 1 / j0
    require(j0 <= j3 - width < target < j3 < j2, "Certified interval extends below J3")
    require(np.linalg.norm(comparator, 2) <= budget, "Feasible resonant comparator")
    require(abs(result["current"] - target) < 1e-9, "Exact extended-interval current")
    require(abs(result["fano"] - resonant_fano(target, ratio)) < 1e-9,
            "Same qubit formula in the extended interval")
    require(lower_fano > upper_fano > result["fano"], "Certified same-rate exclusion")
    return dict(qubit_rate_ceiling=j2, qutrit_rate_ceiling=j3, four_level_rate_ceiling=j4,
                certified_width=width, tested_rate=target, tested_qubit_fano=result["fano"],
                certified_qutrit_fano_lower_bound=lower_fano)


def check_matching_family(interval: dict) -> list[dict]:
    ratio, budget = REVERSE_RATIO, BUDGET
    a0, b0 = ratio / 2, 0.5
    rows = []
    for t in (0.1, 0.05, 0.02, 0.005, 0.0002):
        g = np.sqrt((budget**2 - t**2 * b0**2) / (1 + t**2))
        hamiltonian = np.array([[0, g, t * g], [g, 0, 1j * t * b0],
                                [t * g, -1j * t * b0, 0]])
        model = port_generators(hamiltonian, ratio)
        integrated = solve(-model["no_count"], vec(model["pa"]))
        closed_form = g**2 * t**2 / (
            2 * ((a0 + b0) * (a0 * b0 + g**2) + t**2 * (a0 * g**2 + b0**3))
        )
        require(np.allclose(np.linalg.eigvalsh(hamiltonian), (-budget, 0, budget), atol=1e-12),
                "Matching family saturates the centered norm")
        require(abs(integrated[-1].real - closed_form) < 1e-10,
                "No-tick integrated spectator population")
        row = check_qutrit(hamiltonian, ratio, budget)
        rows.append(dict(t=t, no_tick_spectator_population=float(integrated[-1].real),
                         rate_gap_over_t_squared=row["rate_gap"] / t**2, **row))

    require(all(a["rate_gap"] > b["rate_gap"] for a, b in zip(rows, rows[1:])),
            "Approach to qutrit rate ceiling")
    require(all(a["fano"] < b["fano"] for a, b in zip(rows, rows[1:])),
            "Growing qutrit variance penalty")
    for key in ("rate_gap_over_t_squared", "rate_gap_times_fano"):
        require(abs(rows[-1][key] / rows[-2][key] - 1) < 0.01,
                "Numerical approach to a nonzero leading scale")
    require(rows[-1]["rate_gap"] < interval["certified_width"],
            "Matching family enters the proven qubit interval")
    return rows


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_name("rate_penalty_results.json"))
    args = parser.parse_args()
    interval = check_extended_interval()
    result = dict(status="passed", seed=SEED, forward_rate=1, reverse_ratio=REVERSE_RATIO,
                  budget=BUDGET, complex_qutrits=check_complex_samples(),
                  extended_interval=interval, matching_family=check_matching_family(interval))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    output = json.dumps(result, indent=2) + "\n"
    args.output.write_text(output)
    print(output, end="")


if __name__ == "__main__":
    main()
