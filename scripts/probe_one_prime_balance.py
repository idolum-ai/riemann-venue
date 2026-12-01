"""Place-side numerical check for notes/one-prime-balance.md (not a certificate)."""

import numpy as np
from scipy.special import digamma


def probe(period, cells):
    width, shift = 1 / 32, np.log(2)
    dt = width / cells
    t = np.arange(1, cells) * dt
    f = np.exp(1 - 1 / (1 - (2 * t / width - 1) ** 2))
    energy = dt * (f @ f)
    moment_product = (dt * (f @ np.exp(t / 2))) * (dt * (f @ np.exp(-t / 2)))

    # Angular frequency; the first omitted zero sample is f(0). Its phase
    # does not affect the squared modulus. Evaluate the second shift exactly,
    # rather than rounding log(2) to a grid point.
    n = round(period / dt)
    u = 2 * np.pi * np.fft.rfftfreq(n, dt)
    mass = abs(dt * np.fft.rfft(f, n=n)) ** 2 / period
    mass[1:-1] *= 2
    gamma_symbol = digamma(0.25 + 0.5j * u).real - np.log(np.pi)
    print(f"period={period}, cells/packet={cells} (all entries divided by norm squared)")
    print("   b       pole     2*Gamma   prime(2)          Q      Q(c=8)")
    for b in (0, 1, -1, 0.5):
        norm = (1 + b**2) * energy
        density = mass * abs(1 + b * np.exp(-1j * u * shift)) ** 2 / norm
        if not np.isclose(density.sum(), 1, atol=1e-9, rtol=0):
            raise ArithmeticError("Fourier mass disagrees with physical-space norm")
        gamma = density @ gamma_symbol
        pole = 2 * moment_product * (1 + b * np.exp(shift / 2)) * (1 + b * np.exp(-shift / 2)) / norm
        overlap = 2 * b * energy / norm
        prime = (shift / np.sqrt(2)) * overlap
        print(f"{b:4g} {pole:10.6f} {gamma:11.6f} {prime:10.6f}"
              f" {pole + gamma - prime:10.6f} {pole + gamma - 8 * overlap:11.6f}")


if __name__ == "__main__":
    probe(32, 128)
    probe(64, 256)
