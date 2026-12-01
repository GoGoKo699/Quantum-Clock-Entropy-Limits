#!/usr/bin/env python3
"""Signed clocks with hidden Poisson restart: exact checks and parameter sweep."""

import argparse
import json
from pathlib import Path

import numpy as np
from scipy.linalg import solve
from scipy.optimize import brentq
import sympy as sp


# Hermitian coordinates are aa, bb, cc, Re(ab), Im(ab), Re(ac), Im(ac),
# Re(bc), Im(bc). All intrinsic rates below are in units Gamma=1.
PA = np.eye(9)[0]
PB = np.eye(9)[1]
TRACE = np.r_[np.ones(3), np.zeros(6)]
PLUS = np.outer(PA, PB)
MINUS = np.outer(PB, PA)
RESET = np.outer(PA, TRACE) - np.eye(9)
PORT_A = np.diag([1, 0, 0, .5, .5, .5, .5, 0, 0])
PORT_B = np.diag([0, 1, 0, .5, .5, 0, 0, .5, .5])


def coherent_columns():
    """Construct the commutator matrix with exact integer basis coefficients."""
    basis = list(np.diag(row) for row in np.eye(3))
    for left, right in ((0, 1), (0, 2), (1, 2)):
        entry = np.zeros((3, 3), complex)
        entry[left, right] = 1
        basis.extend((entry + entry.T, 1j * (entry - entry.T)))
    columns = []
    for hamiltonian in basis[3:]:
        cols = []
        for rho in basis:
            response = -1j * (hamiltonian @ rho - rho @ hamiltonian)
            entries = list(response.diagonal().real)
            for left, right in ((0, 1), (0, 2), (1, 2)):
                entries.extend((response[left, right].real, response[left, right].imag))
            cols.append(entries)
        columns.append(np.asarray(cols, dtype=int).T)
    return columns


H_AB, _, H_AC, _, H_BC_REAL, H_BC_IMAG = coherent_columns()


def qubit(j, r, gamma):
    """Minimum variance rate at fixed positive j and the required g squared."""
    h = (1 + r) / 2 + gamma
    w = 1 - r
    k = (j * (1 + r + gamma) + gamma * r) / (w - 2 * j)
    c = 1 + r + gamma + 2 * k
    d = ((1 + r) * k + gamma * r - 2 * j * j
         - 2 * k * j * (w - 2 * j) / h) / c
    return d, h * k / 2


def max_qubit_current(r, gamma):
    h = (1 + r) / 2 + gamma
    k = 2 / h
    return ((1 - r) * k - r * gamma) / (1 + r + gamma + 2 * k)


def generator(r, gamma, sine, ab=.95, ac=.05, bc=.15):
    cosine = np.sqrt(max(0., 1 - sine * sine))
    coherent = ab * H_AB + ac * H_AC + bc * (cosine * H_BC_REAL + sine * H_BC_IMAG)
    return coherent - PORT_B - r * PORT_A + PLUS + r * MINUS + gamma * RESET


def count_response(r, generator_matrix):
    """Stationary density and Poisson response, both in Hermitian coordinates."""
    bordered = generator_matrix + np.outer(PA, TRACE)
    state = solve(bordered, PA, check_finite=False)
    first = PLUS - r * MINUS
    second = PLUS + r * MINUS
    j = TRACE @ first @ state
    response = solve(bordered, j * state - first @ state, check_finite=False)
    d = TRACE @ (second @ state + 2 * first @ response)
    return j, d


def renewal_response(r, generator_matrix):
    """Moments of the physical forward-to-forward block and its signed reward."""
    # A forward event terminates the block. Reverse events stay in the block
    # and increment M. The full hidden restart channel stays in the generator.
    inverse = -(generator_matrix - PLUS)
    reverse = r * MINUS
    response = solve(inverse, np.column_stack((PA, np.eye(9))))
    occupation = response[:, 0]
    resolvent = response[:, 1:]
    et = TRACE @ occupation
    et2 = 2 * TRACE @ resolvent @ occupation
    em = TRACE @ reverse @ occupation
    em2 = em + 2 * TRACE @ reverse @ resolvent @ reverse @ occupation
    etm = TRACE @ (resolvent @ reverse + reverse @ resolvent) @ occupation
    j = (1 - em) / et
    d = (1 - 2 * em + em2 - 2 * j * (et - etm) + j * j * et2) / et
    return j, d


def exact_generator(r, gamma, sine, cosine):
    rational = sp.Rational
    trace = sp.Matrix([[1, 1, 1, 0, 0, 0, 0, 0, 0]])
    pa, pb = sp.eye(9)[:, 0], sp.eye(9)[:, 1]
    plus, minus = pa * pb.T, pb * pa.T
    port_a = sp.diag(*(rational(str(x)) for x in PORT_A.diagonal()))
    port_b = sp.diag(*(rational(str(x)) for x in PORT_B.diagonal()))
    coherent = (rational(19, 20) * sp.Matrix(H_AB) + rational(1, 20) * sp.Matrix(H_AC)
                + rational(3, 20) * (cosine * sp.Matrix(H_BC_REAL)
                                      + sine * sp.Matrix(H_BC_IMAG)))
    bordered = coherent - port_b - r * port_a + plus + r * minus
    bordered += gamma * (pa * trace - sp.eye(9)) + pa * trace
    return bordered, pa, trace, plus, minus


def exact_response(r, gamma, sine, cosine):
    bordered, pa, trace, plus, minus = exact_generator(r, gamma, sine, cosine)
    state = bordered.inv() * pa
    first = plus - r * minus
    second = plus + r * minus
    j = (trace * first * state)[0]
    response = bordered.inv() * (j * state - first * state)
    d = (trace * (second * state + 2 * first * response))[0]
    return j, d


def exact_witness():
    r = sp.Rational(4, 5)
    gamma = sp.Rational(1, 25)
    j, d3 = exact_response(r, gamma, sp.S.One, sp.S.Zero)
    d2, g2 = qubit(j, r, gamma)
    assert j == sp.Rational(1690471, 30143105)
    assert g2 == sp.Rational(95763581, 132383950)
    assert d3 / j == sp.Rational(6467147094864647476469, 675828300563794652021)
    assert d2 / j == sp.Rational(785810511625177493773526, 77966010310495946674059)
    assert 0 < d3 < d2 and g2 < 1
    assert j > sp.Rational(20, 397)
    renewal = renewal_response(float(r), generator(float(r), float(gamma), 1))
    np.testing.assert_allclose(renewal, (float(j), float(d3)), rtol=1e-13, atol=1e-14)
    rr, gg = sp.Rational(19, 20), sp.Rational(1, 10)
    rate_only, _ = exact_response(rr, gg, sp.S.One, sp.S.Zero)
    ceiling = max_qubit_current(rr, gg)
    assert rate_only == sp.Rational(52883, 31215130)
    assert ceiling == -sp.Rational(17, 49630)
    return {key: str(value) for key, value in {
        "j": j, "qubit_g_squared": g2, "qubit_D": d2, "qutrit_D": d3,
        "qubit_F": d2 / j, "qutrit_F": d3 / j, "clean_J3": sp.Rational(20, 397),
        "qutrit_rate_when_qubits_have_no_positive_rate": rate_only,
        "nonpositive_qubit_ceiling_at_r_19_over_20_gamma_1_over_10": ceiling,
    }.items()}


def paired(r, gamma, sine):
    j, d3 = count_response(r, generator(r, gamma, sine))
    d2, g2 = qubit(j, r, gamma)
    return j, d2 - d3, g2


def roots(function, lo, hi, count=201):
    points = np.linspace(lo, hi, count)
    values = [function(x) for x in points]
    zeros = [brentq(function, a, b, xtol=1e-13)
             for a, b, fa, fb in zip(points[:-1], points[1:], values[:-1], values[1:])
             if fa * fb < 0]
    return zeros


def make_slices():
    slices = {}
    for varying, fixed, lo, hi in (("gamma", .8, 0., .16), ("r", .04, .015, .99)):
        for sine in (-1., 0., 1.):
            def params(x):
                return (fixed, x, sine) if varying == "gamma" else (x, fixed, sine)

            functions = {
                "zero_current": lambda x: paired(*params(x))[0],
                "qubit_budget": lambda x: paired(*params(x))[0] - max_qubit_current(*params(x)[:2]),
                "equal_variance": lambda x: paired(*params(x))[1],
            }
            slices[f"{varying}, sin={sine:+.0f}"] = {
                name: roots(fn, lo, hi) for name, fn in functions.items()
            }
    return slices


def polynomial_slice(axis, r, gamma, sine):
    """Return exact current, budget margin and variance gap along a rational slice.

    For a phase slice the substituted variable is sin(theta), and r and gamma
    must be rational. For r and gamma slices use sine=-1, 0, or 1.
    """
    q = sp.Rational
    x = sp.Symbol(axis)
    points = []
    for index in range(10):
        value = q(index, 9)
        if axis == "sine":
            t = 2 * value - 1
            c, s = (1 - t * t) / (1 + t * t), 2 * t / (1 + t * t)
            rr, gg, value = r, gamma, s
        else:
            rr, gg = (value, gamma) if axis == "r" else (r, value)
            c, s = sp.sqrt(1 - sine * sine), sine
        bordered, pa, trace, plus, minus = exact_generator(rr, gg, s, c)
        L = bordered - pa * trace
        p0 = L.charpoly().all_coeffs()
        p2 = (L + plus - rr * minus / 2).charpoly().all_coeffs()
        phalf = (L - plus / 2 + rr * minus).charpoly().all_coeffs()
        a = [p2[-i] - p0[-i] for i in (1, 2)]
        b = [phalf[-i] - p0[-i] for i in (1, 2)]
        scores = [p0[-2], 2 * p0[-3], 2 * (a[0] - b[0]) / 3,
                  2 * (a[1] - b[1]) / 3, 2 * (a[0] + b[0])]
        points.append((value, scores))
    determinant, second, tilt, mixed, tilt_second = (
        sp.interpolate([(value, coefficients[i]) for value, coefficients in points], x)
        for i in range(5)
    )
    j = sp.cancel(-tilt / determinant)
    d3 = sp.cancel(-(tilt_second + 2 * mixed * j + second * j * j) / determinant)
    rr, gg = (x, gamma) if axis == "r" else (r, x) if axis == "gamma" else (r, gamma)
    d2, _ = qubit(j, rr, gg)
    return x, j, sp.cancel(max_qubit_current(rr, gg) - j), sp.cancel(d2 - d3)


def isolate(expression, x, lo, hi):
    """Exact real-root isolation for an axis. Return display values of brackets."""
    numerator, denominator = sp.fraction(expression)
    precision = sp.Rational(1, 10**13)

    def brackets(polynomial):
        return [[float(a), float(b), count] for (a, b), count in
                sp.Poly(polynomial, x).intervals(inf=lo, sup=None if hi == sp.oo else hi,
                                                eps=precision)]

    return {"zero_brackets": brackets(numerator), "pole_brackets": brackets(denominator)}


def certified_slices():
    q = sp.Rational
    cases = [
        ("sine", q(4, 5), q(1, 25), 0, -1, 1),
        ("sine", q(4, 5), q(409, 20000), 0, -1, 1),
        ("sine", q(39, 40), q(1, 25), 0, -1, 1),
        ("gamma", q(9, 10), 0, sp.S.One, 0, sp.oo),
    ]
    for phase in map(sp.Integer, (-1, 0, 1)):
        cases.extend((("gamma", q(4, 5), 0, phase, 0, sp.oo),
                      ("r", 0, q(1, 25), phase, 0, 1)))
    records = {}
    for axis, r, gamma, sine, lo, hi in cases:
        x, current, budget, gain = polynomial_slice(axis, r, gamma, sine)
        key = f"{axis} (r={r}, gamma={gamma}, sine={sine})"
        records[key] = {}
        for name, fn in (("current", current), ("budget_margin", budget), ("gain", gain)):
            records[key][name] = isolate(fn, x, lo, hi)
            records[key][name]["sign_at_left_endpoint"] = int(sp.sign(fn.subs(x, lo)))
        if axis == "sine" and r == q(4, 5) and gamma == q(1, 25):
            derivative = sp.cancel(sp.diff(gain, x))
            records[key]["gain_derivative"] = isolate(derivative, x, lo, hi)
            records[key]["gain_derivative"]["sign_at_left_endpoint"] = int(
                sp.sign(derivative.subs(x, lo)))
        for probe in (sp.Rational(1, 20), sp.Rational(3, 7)):
            args = {"r": r, "gamma": gamma, "sine": sine}
            args[axis] = probe
            numerical = paired(*(float(args[name]) for name in ("r", "gamma", "sine")))
            for expected, approximate in zip((current, gain), numerical[:2]):
                np.testing.assert_allclose(float(expected.subs(x, probe)), approximate,
                                           rtol=1e-9, atol=1e-12)
    return records


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="write JSON output")
    parser.add_argument("--certify", action="store_true", help="isolate exact slice roots")
    args = parser.parse_args()
    result = {"exact_witness": exact_witness()}
    result["slices"] = certified_slices() if args.certify else make_slices()
    rendered = json.dumps(result, indent=2)
    if args.output:
        args.output.write_text(rendered + "\n")
    else:
        print(rendered)


if __name__ == "__main__":
    main()
