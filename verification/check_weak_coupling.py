#!/usr/bin/env python3
"""Exact matched-current expansion for a weakly coupled clock level."""

import argparse
import json
from pathlib import Path

import numpy as np
import sympy as sp

from verify_signed_restart import (
    H_AB, H_AC, H_BC_REAL, H_BC_IMAG, PORT_A, PORT_B, count_response, generator, qubit,
)


PA, PB = sp.eye(9)[:, 0], sp.eye(9)[:, 1]
TRACE = sp.Matrix([[1, 1, 1, 0, 0, 0, 0, 0, 0]])
PLUS, MINUS = PA * PB.T, PB * PA.T
RESET = PA * TRACE - sp.eye(9)
LOSS_A = sp.diag(*(sp.Rational(str(entry)) for entry in PORT_A.diagonal()))
LOSS_B = sp.diag(*(sp.Rational(str(entry)) for entry in PORT_B.diagonal()))
COUPLING = sp.Rational(17, 20)


def qubit_diffusion_slope(j, r, gamma):
    """Derivative of the optimized qubit's variance rate with respect to j."""
    strength = 1 + r + gamma
    coherence_decay = (1 + r) / 2 + gamma
    drift = 1 - r
    restart_reverse = gamma * r
    delta = drift - 2 * j
    numerator = (
        (1 + r) * strength
        - 4 * j * delta
        - 2 * (restart_reverse - 2 * j**2)
        - 2 * ((2 * strength * j + restart_reverse) * delta
               - 2 * (strength * j + restart_reverse) * j) / coherence_decay
    )
    return numerator / (strength * drift + 2 * restart_reverse)


def cancel_matrix(matrix):
    return matrix.applyfunc(sp.cancel)


def weak_coupling(r, gamma, direction, baseline=COUPLING):
    """Expansion for H_ab=baseline, H_ac=eps, H_bc=3*eps*direction.

    The direction is 1, I, or -I. The coefficients multiply eps**2.
    For the Fano result the comparator's current is matched at each eps.
    Imposing a fixed target j instead gives the same Fano coefficient
    and requires the returned second-order adjustment to H_ab.
    """
    coherent = baseline * sp.Matrix(H_AB)
    perturbation = (
        sp.Matrix(H_AC)
        + 3 * sp.re(direction) * sp.Matrix(H_BC_REAL)
        + 3 * sp.im(direction) * sp.Matrix(H_BC_IMAG)
    )
    generator = coherent + PLUS + r * MINUS - LOSS_B - r * LOSS_A + gamma * RESET
    bordered = generator + PA * TRACE
    first, second = PLUS - r * MINUS, PLUS + r * MINUS

    # At eps=0 the population and port-coherence block decouples from the
    # spectator coherences. The perturbation exchanges the two blocks.
    clock = slice(0, 5)
    cross = slice(5, 9)
    inverse_clock = cancel_matrix(bordered[clock, clock].inv(method="DM"))
    inverse_cross = cancel_matrix(bordered[cross, cross].inv(method="DM"))
    into_cross = perturbation[cross, clock]
    into_clock = perturbation[clock, cross]
    trace = TRACE[:, clock]
    first, second = first[clock, clock], second[clock, clock]

    p0 = cancel_matrix(inverse_clock * PA[clock, :])
    p1 = cancel_matrix(-inverse_cross * into_cross * p0)
    p2 = cancel_matrix(-inverse_clock * into_clock * p1)
    j0 = sp.cancel((trace * first * p0)[0])
    j2 = sp.cancel((trace * first * p2)[0])

    x0 = cancel_matrix(inverse_clock * (j0 * p0 - first * p0))
    x1 = cancel_matrix(inverse_cross * (j0 * p1 - into_cross * x0))
    x2 = cancel_matrix(inverse_clock * (j0 * p2 + j2 * p0 - first * p2 - into_clock * x1))
    d2 = sp.cancel((trace * (second * p2 + 2 * first * x2))[0])

    h = (1 + r) / 2 + gamma
    jd = (1 - r - 2 * j0) / (1 + r + gamma + 4 * baseline**2 / h)
    jd *= 4 * baseline / h
    return {
        "base_current": j0,
        "current_coefficient": j2,
        "fixed_current_ab_coefficient": sp.cancel(-j2 / jd),
        "normalized_fano_coefficient": sp.cancel(
            (d2 - qubit_diffusion_slope(j0, r, gamma) * j2) / (10 * j0)
        ),
    }


def exact_anchor():
    r, gamma = sp.Rational(4, 5), sp.Rational(1, 25)
    expected = {
        "forward_loop": (sp.I, -353083152160727496713750),
        "real_coupling": (sp.S.One, -158641940737458484463750),
        "reverse_loop": (-sp.I, 35799270685810527786250),
    }
    denominator = 11221383932986732862493
    out = {}
    for name, (direction, numerator) in expected.items():
        result = weak_coupling(r, gamma, direction)
        assert result["base_current"] == sp.Rational(6473, 115490)
        assert result["normalized_fano_coefficient"] == sp.Rational(numerator, denominator)
        out[name] = result
    assert out["forward_loop"]["fixed_current_ab_coefficient"] == sp.Rational(
        17191034455, 276163164
    )
    forward = out["forward_loop"]["normalized_fano_coefficient"]
    reverse = out["reverse_loop"]["normalized_fano_coefficient"]
    intercept, slope = (forward + reverse) / 2, (forward - reverse) / 2
    assert intercept == out["real_coupling"]["normalized_fano_coefficient"]
    epsilon = 1e-4
    for sine in (-1., -.6, 0., .3, 1.):
        r_value, gamma_value = float(r), float(gamma)
        matrix = generator(r_value, gamma_value, sine, float(COUPLING), epsilon, 3 * epsilon)
        j, d3 = count_response(r_value, matrix)
        d2, _ = qubit(j, r_value, gamma_value)
        coefficient = (d3 - d2) / (10 * j * epsilon**2)
        np.testing.assert_allclose(coefficient, float(intercept) + sine * float(slope), rtol=1e-4)
    return {
        **{name: {field: str(value) for field, value in result.items()}
           for name, result in out.items()},
        "phase_intercept": str(intercept),
        "phase_slope": str(slope),
        "gain_if_sine_above": str(-intercept / slope),
    }


def root_bracket(expression, x, lo, hi):
    """Rational interval enclosing the only root in the selected range."""
    poly = sp.Poly(sp.numer(expression), x)
    (interval, multiplicity), = poly.intervals(inf=lo, sup=hi, eps=sp.Rational(1, 10**13))
    assert multiplicity == 1
    return [str(endpoint) for endpoint in interval]


def certified_weak_slices():
    r, gamma = sp.symbols("r gamma", real=True)
    records = {}
    for axis, rr, gg, current_upper, probe in (
        (r, r, sp.Rational(1, 25), 1, sp.Rational(1, 2)),
        (gamma, sp.Rational(4, 5), gamma, sp.Rational(1, 2), sp.Rational(1, 100)),
    ):
        forward = weak_coupling(rr, gg, sp.I)
        reverse = weak_coupling(rr, gg, -sp.I)
        plus = forward["normalized_fano_coefficient"]
        minus = reverse["normalized_fano_coefficient"]
        real = sp.cancel((plus + minus) / 2)
        current = forward["base_current"]
        j_root = root_bracket(current, axis, 0, current_upper)
        comparison_upper = sp.Rational(j_root[1])
        onsets = {}
        for name, expression in (("forward_loop", plus), ("real_coupling", real),
                                 ("reverse_loop", minus)):
            bracket = root_bracket(expression, axis, 0, comparison_upper)
            assert probe < sp.Rational(bracket[0])
            assert expression.subs(axis, probe) > 0
            after_onset = (sp.Rational(bracket[1]) + sp.Rational(j_root[0])) / 2
            assert expression.subs(axis, after_onset) < 0
            onsets[name] = bracket
        records[str(axis)] = {
            "positive_current_upper_bracket": j_root,
            "gain_onset_brackets": onsets,
        }
    return records


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Write JSON checks to this path")
    parser.add_argument("--anchor-only", action="store_true", help="Skip symbolic slice isolation")
    args = parser.parse_args()
    result = {"anchor": exact_anchor()}
    if not args.anchor_only:
        result["certified_slices"] = certified_weak_slices()
    serialized = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.write_text(serialized, encoding="utf-8")
    print(serialized, end="")


if __name__ == "__main__":
    main()
