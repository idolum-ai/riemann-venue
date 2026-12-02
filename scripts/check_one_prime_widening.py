# /// script
# dependencies = ["numpy==2.4.6", "python-flint==0.8.0"]
# ///
"""All-test inner intervals in notes/one-prime-widening.md (not a Lean proof)."""

import numpy as np
from flint import arb, ctx


# Integer quadratic forms in units of 1/S. Transcendentals use intervals;
# all object-array entries used in the certificate are Python integers.
S = 10**8


def lower(x):
    y = x * S
    a = int(y.lower().floor().unique_fmpz())
    if not (y >= a and y <= a + 3):
        raise ArithmeticError('coefficient enclosure too wide')
    return a


def tail(t):
    z = (-t / 2).exp()
    return z.atanh() + z.atan()


def cell_bound(width, n):
    d, step = arb(2).log(), arb(width) / n
    g = -arb.const_euler() - arb.pi() / 2 - 3 * d - arb.pi().log()
    # Hold the symmetric midpoint pole kernel constant on each cell pair.
    # Its pointwise error is <= step, plus <= 3/S per *scaled* entry.
    exterior = []
    for i in range(n):
        r = (i + 1) * step
        v = tail(r) + tail((n - i) * step) - tail(d - r) + tail(d + width - r)
        exterior.append(lower(g + v - 2 * width * step) - 6 * n)

    def pair(distance):
        t = distance + step
        k = lower(step * (-t / 2).exp() / (1 - (-2 * t).exp()))
        p = lower(2 * step * (distance / 2).cosh())
        if k < 0:
            raise ArithmeticError('negative square weight')
        return k, p

    # Only O(n) distinct distance enclosures, even for the unaligned shift d.
    same = [pair(i * step) for i in range(n)]
    across = [pair(d + i * step) for i in range(1 - n, n)]
    offset = np.arange(n)[None, :] - np.arange(n)[:, None]
    matrices = []
    for component in (0, 1):
        a = np.array([p[component] for p in same], dtype=object)[abs(offset)]
        b = np.array([p[component] for p in across], dtype=object)[offset + n - 1]
        matrices.append(np.block([[a, b], [b.T, a]]))
    k, pole = matrices
    diag = np.array(exterior + exterior[::-1], dtype=object) + k.sum(axis=1)
    return np.diag(diag) - k + pole, diag


def check(form, diag, weight, margin):
    # weight and margin are exact integers in units of 1/S.
    if min(diag) - abs(weight) < margin:
        raise ArithmeticError('uncontrolled within-cell fluctuations')
    m = form.copy()
    n = len(m) // 2
    i = np.arange(n)
    m[i, n+i] -= weight
    m[n+i, i] -= weight
    m[np.diag_indices(2*n)] -= margin

    # Float Cholesky only proposes L. Accept solely by exact diagonal
    # dominance of R = m/S - L Lᵀ/B². Python ints cannot overflow here.
    B = 10**10
    proposal = np.linalg.cholesky(m.astype(float) / S - 1e-6 * np.eye(2*n))
    L = np.frompyfunc(lambda x: int(round(B * x)), 1, 1)(proposal)
    residual = m * (B**2 // S) - L @ L.T
    if min(2 * residual.diagonal() - abs(residual).sum(axis=1)) <= 0:
        raise ArithmeticError('residual not strictly diagonally dominant')


if __name__ == '__main__':
    ctx.prec = 120
    # Columns: width (exact dyadic), cells/packet, endpoints and margin in thousandths.
    c2 = arb(2).log() / arb(2).sqrt()
    if not abs(c2 * 100000 - 49013) < 1:
        raise ArithmeticError('canonical weight not enclosed')
    for w, n, lo, hi, margin in [(1/32, 32, -1900, 2000, 1500),
                                 (1/8, 64, -620, 900, 410),
                                 (1/4, 128, -15, 570, 80),
                                 (3/8, 256, 315, 493, 3)]:
        form, diag = cell_bound(w, n)
        for c in (lo, hi):
            check(form, diag, c * (S // 1000), 0)
        # |2 C(d)| <= N absorbs the canonical weight rounding.
        check(form, diag, 49013 * (S // 100000), margin * (S // 1000) + S // 100000)
        print(f'w={w:g}: safe [{lo/1000:g}, {hi/1000:g}], canonical Q/N >= {margin/1000:g}')
