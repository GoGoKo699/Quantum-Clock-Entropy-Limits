"""Check the finite-affinity signed-clock frontier against full dynamics."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
from scipy.linalg import solve

from run_checks import block_moments, cumulants, generators, require


SEED = 381
BIASES = (0.03, 0.2, 0.6, 0.9)
BUDGETS = (0.1, 0.5, 1.0, 3.0)
TOLERANCE = 1e-9


def rate_ceiling(dimension: int, reverse_ratio: float, budget: float) -> float:
    """Dimension-resolved rate bound in units with forward rate one."""
    kappa = (1 + reverse_ratio) / (4 * budget**2)
    return (1 - reverse_ratio) / (
        2 + (1 + reverse_ratio) * kappa
        + (dimension - 2) * reverse_ratio * (1 + kappa)
    )


def port_generators(hamiltonian: np.ndarray, reverse_ratio: float) -> dict:
    a, b = np.eye(len(hamiltonian))[:, :2].T
    return generators(hamiltonian, reverse_ratio, a, b)


def stationary_density(model: dict) -> np.ndarray:
    """Read the stationary kernel from a trace-constrained linear solve."""
    dimension = model["d"]
    constrained = model["full"].copy()
    trace = model["trace"]
    constrained[0] = trace
    rhs = np.zeros(dimension**2)
    rhs[0] = 1
    density = solve(constrained, rhs).reshape((dimension, dimension), order="F")
    return (density + density.conj().T) / 2


def check_dimension_bounds() -> dict:
    rng = np.random.default_rng(SEED)
    cases = 0
    max_ratio = {}
    min_floor_slack = np.inf
    for dimension in (2, 3, 4, 5, 8):
        max_ratio[dimension] = 0.0
        for reverse_ratio in BIASES:
            for budget in BUDGETS:
                for _ in range(10):
                    sample = rng.normal(size=(dimension, dimension)) + 1j * rng.normal(
                        size=(dimension, dimension)
                    )
                    hamiltonian = sample + sample.conj().T
                    smallest, largest = np.linalg.eigvalsh(hamiltonian)[[0, -1]]
                    hamiltonian -= np.eye(dimension) * (smallest + largest) / 2
                    hamiltonian *= 2 * budget / (largest - smallest)

                    density = stationary_density(port_generators(hamiltonian, reverse_ratio))
                    pa, pb = np.diag(density).real[:2]
                    current = pb - reverse_ratio * pa
                    floor_slack = np.linalg.eigvalsh(density)[0] - reverse_ratio * pa
                    ratio = current / rate_ceiling(dimension, reverse_ratio, budget)
                    require(0 < ratio <= 1 + TOLERANCE, "Dimension-resolved rate bound")
                    require(floor_slack >= -TOLERANCE, "Stationary spectral floor")
                    max_ratio[dimension] = max(max_ratio[dimension], float(ratio))
                    min_floor_slack = min(min_floor_slack, float(floor_slack))
                    cases += 1
    return dict(cases=cases, maximum_rate_to_bound=max_ratio,
                minimum_spectral_floor_slack=min_floor_slack)


def resonant_fano(current: float, reverse_ratio: float) -> float:
    u = 2 * current / (1 - reverse_ratio)
    return (1 + reverse_ratio) / (1 - reverse_ratio) - (
        3 * (1 - reverse_ratio) / (1 + reverse_ratio) * u * (1 - u)
    )


def resonant_at_rate(current: float, reverse_ratio: float) -> np.ndarray:
    """Invert the proposed resonant rate law, then test via full dynamics."""
    u = 2 * current / (1 - reverse_ratio)
    coupling = (1 + reverse_ratio) * np.sqrt(u / (1 - u)) / np.sqrt(8)
    return np.array([[0.0, coupling], [coupling, 0.0]])


def check_qubit_frontier() -> dict:
    cases = 0
    max_fano_error = 0.0
    max_block_error = 0.0
    min_detuning_penalty = np.inf
    for reverse_ratio in BIASES:
        for budget in BUDGETS:
            upper = rate_ceiling(2, reverse_ratio, budget)
            lower = rate_ceiling(3, reverse_ratio, budget)
            require(lower < upper, "Strict two-level rate interval")
            for position in (0.1, 0.5, 0.9, 1.0):
                target = lower + position * (upper - lower)
                resonant = resonant_at_rate(target, reverse_ratio)
                require(np.linalg.norm(resonant, 2) <= budget + TOLERANCE, "Coherent budget")
                model = port_generators(resonant, reverse_ratio)
                result = cumulants(model)
                block = block_moments(model)
                fano_error = abs(result["fano"] - resonant_fano(target, reverse_ratio))
                block_error = abs(result["fano"] - block["fano"])
                require(abs(result["current"] - target) < TOLERANCE, "Exact target rate")
                require(abs(block["current"] - target) < TOLERANCE, "Renewal target rate")
                require(fano_error < TOLERANCE, "Exact frontier Fano factor")
                require(block_error < TOLERANCE, "Independent block fluctuation check")
                require(result["fano"] >= target**2 / (1 - reverse_ratio) - TOLERANCE,
                        "Signed hazard bound")
                max_fano_error = max(max_fano_error, fano_error)
                max_block_error = max(max_block_error, block_error)
                cases += 1

                if position < 1:
                    coupling = resonant[0, 1]
                    h = (1 + reverse_ratio) / 2
                    room = (budget**2 - coupling**2) / (coupling**2 / h**2 + 0.25)
                    detuning = np.sqrt(room) / 2
                    off_diagonal = coupling * np.sqrt(1 + (detuning / h)**2)
                    detuned = np.array([[detuning / 2, off_diagonal],
                                        [off_diagonal, -detuning / 2]])
                    require(np.linalg.norm(detuned, 2) <= budget + TOLERANCE, "Matched budget")
                    other = cumulants(port_generators(detuned, reverse_ratio))
                    require(abs(other["current"] - target) < TOLERANCE, "Matched detuned rate")
                    penalty = other["fano"] - result["fano"]
                    require(penalty > 0, "Positive matched-rate detuning penalty")
                    min_detuning_penalty = min(min_detuning_penalty, penalty)
    return dict(resonant_cases=cases, detuned_comparisons=3 * cases // 4,
                maximum_frontier_fano_error=max_fano_error,
                maximum_independent_block_fano_error=max_block_error,
                minimum_detuning_fano_penalty=min_detuning_penalty)


def check_weakly_coupled_level() -> list[dict]:
    """One extra active level keeps nonzero stationary weight as coupling vanishes."""
    reverse_ratio = 0.25
    budget = 1.0
    rows = []
    for link in (0.3, 0.03, 0.003):
        terminal = np.sqrt(budget**2 - link**2)
        hamiltonian = np.array([[0.0, terminal, 0.0], [terminal, 0.0, link],
                                [0.0, link, 0.0]])
        density = stationary_density(port_generators(hamiltonian, reverse_ratio))
        pa, pb, spectator = np.diag(density).real
        current = pb - reverse_ratio * pa
        require(spectator >= reverse_ratio * pa - TOLERANCE, "Third-level occupation floor")
        require(current <= rate_ceiling(3, reverse_ratio, budget) + TOLERANCE,
                "Weakly coupled third level must obey three-level cap")
        rows.append(dict(coupling=link, current=float(current), occupation=float(spectator)))
    return rows


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_name("frontier_results.json"))
    args = parser.parse_args()
    result = dict(status="passed", seed=SEED, dimensions=check_dimension_bounds(),
                  qubits=check_qubit_frontier(), coupled_level=check_weakly_coupled_level())
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(args.output.read_text(), end="")


if __name__ == "__main__":
    main()
