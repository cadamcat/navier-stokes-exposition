#!/usr/bin/env python3
"""Exact checks for the discretely self-similar ansatz and for constants printed in the unforced preprint.

They verify scaling algebra, a polynomial instance of the change of variables, two elementary radial
integrals, and the preprint's consequences (p. 70) of the constants it prints. They say nothing about the
existence of a profile or of a certificate.
Usage: check_selfsimilar.py > selfsimilar.json ; check_selfsimilar.py --self-test
"""
import json
import sys
import sympy as s

R = s.Rational
checks = []


def equal(name, value, expected=0):
    if s.simplify(value - expected) != 0:
        raise AssertionError(f'{name}: {s.simplify(value)} is not {expected}')
    checks.append({'name': name, 'result': 'exact', 'value': str(s.simplify(expected if expected != 0 else value))})


def holds(name, statement, value):
    if not bool(statement):
        raise AssertionError(name)
    checks.append({'name': name, 'result': 'exact inequality', 'value': value})


def exponents(speed=-R(1, 2)):
    """Powers of tau = T - t on the core |x| < tau^(1/2) for u = tau^speed W(x / tau^(1/2))."""
    length = R(1, 2)
    volume = 3 * length
    equal('speed_exponent', speed, -R(1, 2))
    equal('core_energy_exponent', 2 * speed + volume, R(1, 2))
    equal('gradient_L2_norm_exponent', (2 * (speed - length) + volume) / 2, -R(1, 4))
    equal('dissipation_exponent', 2 * (speed - length) + volume, -R(1, 2))
    equal('core_L3_norm_exponent', speed + volume / 3, 0)
    equal('core_L5_space_integral_exponent', 5 * speed + volume, -1)


x = s.symbols('x1:4', real=True)
t = s.symbols('t', positive=True)


def grad(f, c):
    return s.Matrix([s.diff(f, a) for a in c])


def lap(v, c):
    return v.applyfunc(lambda f: sum(s.diff(f, a, 2) for a in c))


def momentum(u, p, nu):
    """Left side minus right side of the unforced momentum equation."""
    return u.diff(t) + u.jacobian(x) * u - nu * lap(u, x) + grad(p, x)


def change_of_variables(linear=R(1, 2)):
    """The Navier-Stokes residual of tau^(-1/2) W(log(T/tau), x/tau^(1/2)) is tau^(-3/2) times the profile residual."""
    y = s.symbols('y1:4', real=True)
    sig, T, root = s.symbols('s T root', positive=True)
    W = s.Matrix([y[1] * y[2] + sig * y[0] ** 2, y[0] ** 2 * sig ** 2 - y[2], y[0] * y[1] - 2 * sig * y[0] * y[2]])
    q = sig * y[0] * y[1] * y[2] + y[2] ** 2
    profile = (W.diff(sig) + linear * W + W.jacobian(y) * s.Matrix(y) / 2 - lap(W, y) + W.jacobian(y) * W + grad(q, y))
    at = {sig: s.log(T / (T - t)), **{y[i]: x[i] / s.sqrt(T - t) for i in range(3)}}
    u = W.subs(at, simultaneous=True) / s.sqrt(T - t)
    p = q.subs(at, simultaneous=True) / (T - t)
    difference = momentum(u, p, 1) - profile.subs(at, simultaneous=True) / (T - t) ** R(3, 2)
    for i in range(3):
        equal(f'profile_equation_component_{i + 1}', s.simplify(s.expand(difference[i].subs(t, T - root ** 2))))


def scalings():
    """Two symmetries used by the preprint, on a polynomial instance."""
    nu, L = s.symbols('nu L', positive=True)
    u = s.Matrix([x[1] * x[2] * t, x[0] ** 2 - t * x[2], t ** 2 * x[0] * x[1] ** 2])
    p = t * x[0] * x[2] + x[1] ** 3
    base = momentum(u, p, 1)
    later = {t: nu * t}
    viscous = momentum(nu * u.subs(later), nu ** 2 * p.subs(later), nu) - nu ** 2 * base.subs(later)
    shrink = {t: L ** 2 * t, **{a: L * a for a in x}}
    dilated = (momentum(L * u.subs(shrink, simultaneous=True), L ** 2 * p.subs(shrink, simultaneous=True), 1)
               - L ** 3 * base.subs(shrink, simultaneous=True))
    for i in range(3):
        equal(f'viscosity_scaling_component_{i + 1}', s.expand(viscous[i]))
        equal(f'dilation_component_{i + 1}', s.expand(dilated[i]))
    # power of mu gained by the L2 norm of the gradient under f -> mu^(1/2) f(mu^(1/2) x)
    equal('gradient_norm_power_of_mu', (2 * (R(1, 2) + R(1, 2)) - R(3, 2)) / 2, R(1, 4))


def radial_integrals():
    r, a = s.symbols('r a', positive=True)
    # |u| <= C (|x| + a)^(-1), a = tau^(1/2): energy and cube integral over the unit ball, without 4 pi C^2, 4 pi C^3
    holds('energy_integrand_at_most_one', s.simplify(1 - r ** 2 / (r + a) ** 2 - a * (2 * r + a) / (r + a) ** 2) == 0,
          '1 - r^2/(r+a)^2 = a(2r+a)/(r+a)^2 >= 0, so the integral over 0<r<1 is at most 1')
    F = s.log(r + a) + 2 * a / (r + a) - a ** 2 / (2 * (r + a) ** 2)
    equal('cube_integral_antiderivative', s.diff(F, r) - r ** 2 / (r + a) ** 3)
    total = s.simplify(F.subs(r, 1) - F.subs(r, 0))
    equal('cube_integral_grows_like_log', s.limit(total / s.log(1 / a), a, 0), 1)


def printed_constants():
    """Consequences on p. 70 of (7.15), (7.21), (7.25), (7.27) and (B.22) with w = 39/50."""
    w = R(39, 50)
    c1 = R(50, 3)                                      # (B.22) with c_M^2 >= 50/3
    c0 = s.sqrt(R(50, 3) * 400 * (1 + R(1, 2 ** 18)))  # (B.22)
    c2 = s.sqrt(1000 * R(50, 3))                       # (B.22)
    cw = (4 * s.pi * s.sqrt(w)) ** R(-1, 2)            # (7.15)
    cL = c1 + c0                                       # (7.21), theta >= 0
    M = 1 / (2 * cL * cw)                              # (7.25)
    eps = M * s.sqrt(w) / 2                            # (7.27), nonnegative terms dropped
    holds('c0_lower_bound', c0 > R('81.64'), f'c0 >= {s.N(c0, 8)} > 81.64')
    holds('c2_lower_bound', c2 > 129, f'c2 >= {s.N(c2, 8)} > 129')
    holds('cL_lower_bound', cL > R('98.3'), f'cL >= {s.N(cL, 8)} > 98.3')
    holds('M_upper_bound', M < R('0.01695'), f'M < {s.N(M, 6)} < 0.01695')
    holds('epsilon_upper_bound', eps < R('0.0075'), f'epsilon < {s.N(eps, 6)} < 0.0075')
    S = R('0.36')                                      # printed, rounded
    checks.append({'name': 'one_period', 'result': 'decimal, from the printed rounded period 0.36',
                   'value': f'time left x {s.N(s.exp(-S), 3)}, lengths x {s.N(s.exp(-S / 2), 3)}, '
                            f'free linear flow in the gradient norm x {s.N(s.exp(-S / 4), 3)}'})


def main():
    exponents(); change_of_variables(); scalings(); radial_integrals(); printed_constants()
    print(json.dumps({'scope': 'scaling algebra, one polynomial instance, two integrals, consequences of printed constants',
                      'sympy': s.__version__, 'checks': checks,
                      'not_checked': ['existence of a profile', 'existence or conditions of a certificate',
                                      'stability argument', 'any numerical computation of the authors']}, indent=1))


if __name__ == '__main__':
    if sys.argv[1:] == ['--self-test']:
        for name, corrupted in [('speed_exponent', lambda: exponents(speed=-R(1, 2) - R(1, 100))),
                                ('profile_equation_component_1', lambda: change_of_variables(linear=1))]:
            try:
                corrupted()
            except AssertionError as e:
                assert str(e).startswith(name), e
                print(f'PASS negative control: {name}')
            else:
                raise AssertionError(f'control not rejected: {name}')
    else:
        main()
