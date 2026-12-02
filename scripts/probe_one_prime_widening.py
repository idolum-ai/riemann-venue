"""Numerical outer intervals for the real two-packet family (not certificates)."""

import numpy as np
from numpy.polynomial.legendre import legvander
from scipy.integrate import simpson
from scipy.linalg import eigh
from scipy.special import digamma


WIDTHS = (1 / 32, 1 / 8, 1 / 4, 3 / 8)
D = np.log(2)
C2 = D / np.sqrt(2)


def packet_forms(width, cells, period, degree):
    # Independent coefficients in the two translates of the same smooth basis.
    # The QR only changes coordinates within each packet.
    dt = width / cells
    x = 2 * np.arange(cells) / cells - 1
    bump = np.zeros(cells)
    bump[1:] = np.exp(1 - 1 / (1 - x[1:] ** 2))
    f = np.linalg.qr(bump[:, None] * legvander(x, degree))[0].T / np.sqrt(dt)
    t = np.arange(cells) * dt
    plus, minus = [dt * (f @ np.exp(s * t / 2)) for s in (1, -1)]
    plus = np.r_[plus, np.exp(D / 2) * plus]
    minus = np.r_[minus, np.exp(-D / 2) * minus]
    pole = np.outer(plus, minus) + np.outer(minus, plus)

    n = 2 * round(period / (2 * dt))
    u = 2 * np.pi * np.fft.rfftfreq(n, dt)
    F = dt * np.fft.rfft(f, n=n)
    mass = np.full(len(u), 2 / (n * dt))
    mass[[0, -1]] /= 2
    phase = np.exp(1j * D * u)

    def gram(weights):
        same = ((F * weights) @ F.conj().T).real
        across = ((F * (weights * phase)) @ F.conj().T).real
        return np.block([[same, across], [across.T, same]])

    if not np.allclose(gram(mass), np.eye(len(plus)), rtol=0, atol=1e-8):
        raise ArithmeticError('packet mass disagrees with angular-frequency quadrature')
    gamma = gram(mass * (digamma(0.25 + 0.5j * u).real - np.log(np.pi)))
    eye = np.eye(degree + 1)
    zeros = np.zeros_like(eye)
    overlap = np.block([[zeros, eye], [eye, zeros]])  # 2 C(d), both signs
    return pole + gamma, overlap, f


def time_domain_line(left, right, dt):
    # Independent lag quadrature of (P+G)/N and 2C(d)/N on the same witness.
    n = len(left)
    t = np.arange(n + 1) * dt
    norm = dt * (left @ left + right @ right)
    h = np.r_[left, right]
    x = np.r_[t[:-1], D + t[:-1]]
    pole = 2 * dt**2 * (h @ np.exp(x / 2)) * (h @ np.exp(-x / 2))
    k = lambda z: np.exp(-z / 2) / (-np.expm1(-2 * z))
    same = dt * sum(np.correlate(p, p, 'full')[n-1:] for p in (left, right))
    loss = np.r_[0, k(t[1:]) * (norm - np.r_[same[1:], 0])]
    across = dt * np.r_[0, np.correlate(right, left, 'full'), 0]
    z = np.exp(-t[-1] / 2)
    gamma = (-np.euler_gamma - np.pi/2 - 3*D - np.log(np.pi)
             + 2 * (np.arctanh(z) + np.arctan(z))) * norm
    gamma += 2 * (simpson(loss, dx=dt) - simpson(k(D + np.arange(-n, n+1)*dt) * across, dx=dt))
    return (pole + gamma) / norm, 2 * dt * (left @ right) / norm


def probe(degree, cells, period):
    print(f'degree={degree}, cells/packet={cells}, Fourier period≈{period}')
    print('width      surviving c interval      min Q(c₂)/N    endpoint 2C(d)/N')
    lo, hi, margin = -np.inf, np.inf, np.inf
    for width in WIDTHS:
        places, overlap, basis = packet_forms(width, cells, period, degree)
        canonical = places - C2 * overlap
        # Positive definiteness of the *finite* canonical matrix is checked by
        # the generalized Hermitian eigensolver. No assumption about all tests.
        mu, vec = eigh(overlap, canonical)
        if not mu[0] < 0 < mu[-1]:
            raise ArithmeticError('expected witnesses with both overlap signs')
        endpoints = C2 + 1 / mu[[0, -1]]
        lines = []
        for i, endpoint in zip((0, -1), endpoints):
            v = vec[:, i] / np.linalg.norm(vec[:, i])
            a, b = v @ places @ v, v @ overlap @ v
            if not np.isclose(a - endpoint * b, 0, atol=1e-9):
                raise ArithmeticError('endpoint test does not attain its reported crossing')
            left, right = v.reshape(2, -1) @ basis
            time_line = time_domain_line(left, right, width / cells)
            if not np.allclose(time_line, [a, b], atol=5e-5, rtol=0):
                raise ArithmeticError(f'time vs frequency line: {time_line} vs {(a, b)}')
            lines.append((a, b))
        # Keep the union of all previously tested spaces; their admissible
        # intervals intersect. Do not claim to test cross-width linear spans.
        lo, hi = max(lo, endpoints[0]), min(hi, endpoints[1])
        margin = min(margin, eigh(canonical, eigvals_only=True)[0])
        print(f'{width:7.5f}   [{lo: .8f}, {hi: .8f}]   {margin:.8f}   {lines[0][1]:+.5f}, {lines[1][1]:+.5f}')
    print('widest endpoint tests: Q/N at c = 0, 0.95c₂, c₂, 1.05c₂, 8')
    for a, b in lines:
        print(' '.join(f'{a - c*b:+.6f}' for c in (0, .95*C2, C2, 1.05*C2, 8)))


if __name__ == '__main__':
    for settings in [(12, 384, 32), (24, 384, 32), (24, 768, 64)]:
        probe(*settings)
