# /// script
# dependencies = ["python-flint==0.8.0"]
# ///
"""Certify the fixed, rationalized +5% witness in notes/one-prime-widening.md."""

from flint import arb, arb_poly, ctx, fmpq_poly


# Left packet of the finest upper-crossing test, in the Legendre basis, ×10^8.
# The right packet uses the reflected profile. No eigenvector enters the proof.
COEFF = (13028149395, 6510633718, 60748101444, 13726357030, 95692358485,
         18042840493, 112143410210, 18993262928, 110117616682, 17065014231,
         94073229811, 13365949557, 70786810401, 9155287536, 46882313776,
         5434360993, 27024885730, 2732206363, 13236203936, 1112428425,
         5262049550, 334142143, 1545892774, 57556262, 260741229)


def bound_derivatives(poly, w):
    # Prove uniform bounds in the physical x coordinate, including the flat ends.
    a0, a1, a2 = 2, 100, 40000
    panels = 4096
    radius = arb(1) / panels
    for j in range(panels):
        mid = (2*j + 1) * radius - 1
        local = poly(arb_poly([mid, radius]))  # z = mid + radius*u
        unit = arb(0, 1)
        p, dp, ddp = (local(unit), local.derivative()(unit) / radius,
                      local.derivative().derivative()(unit) / radius**2)
        z = mid + radius * unit
        if j in (0, panels-1):
            # 0 <= q=1-z² <= b < 1/4. exp(1-1/q)/q^k increases for k<=4.
            b = 4 * radius
            e0 = e2 = e3 = e4 = arb(0, (1 - 1/b).exp() / b**4)
        else:
            inv_q = 1 / (1 - z*z)
            e0 = (1 - inv_q).exp()
            e2, e3, e4 = (e0 * inv_q**k for k in (2, 3, 4))
        b1 = -2*z*e2
        b2 = -2*e2 - 8*z*z*e3 + 4*z*z*e4
        if not (abs(e0*p) < a0 and abs(e0*dp + b1*p)*2/w < a1
                and abs(e0*ddp + 2*b1*dp + b2*p)*(2/w)**2 < a2):
            raise ArithmeticError(f'derivative enclosure failed on panel {j}')
    return a0, a1, a2


def tail(t):
    z = (-t / 2).exp()
    return z.atanh() + z.atan()


def enclose(n):
    w, d = arb(3)/8, arb(2).log()
    s = w/n
    poly = arb_poly(sum(c*fmpq_poly.legendre_p(i) for i, c in enumerate(COEFF)) / 10**8)
    a0, a1, a2 = bound_derivatives(poly, w)
    samples = [arb(0)]
    for j in range(1, n):
        z = arb(2*j)/n - 1
        samples.append((1 - 1/(1-z*z)).exp() * poly(z))
    samples.append(arb(0))
    f, rev = arb_poly(samples), arb_poly(samples[::-1])
    same, cross = f*rev, rev*rev  # coefficient n+j = sum_i f_i g_{i+j}
    # Independent coefficient rounding of <= 1e-8 in either packet. |P_j| <= 1.
    eps = arb(len(COEFF)) / 10**8
    product_error = eps * (2*a0 + eps)
    # Trapezoid and coefficient errors for one correlation, then lag interpolation.
    quad = arb(0, w*s*s*(2*a0*a2 + 2*a1*a1)/12 + w*product_error)
    interp = arb(0, w*a1*a1*s*s/8)
    norm = 2 * (s*same[n] + quad)
    overlap = 2 * (s*cross[n] + quad)

    moment = s * sum(y*((i*s/2).exp() + ((d+w-i*s)/2).exp()) for i, y in enumerate(samples))
    moment += arb(0, w*s*s/12 * 2*((d+w)/2).exp() * (a2 + a1 + arb(a0)/4))
    pole = 2 * (-(d+w)/2).exp() * moment**2  # exact center witness is symmetric
    pole += arb(0, 2*((d+w)/2).cosh() * (2*w)**2 * product_error)

    g = -arb.const_euler() - arb.pi()/2 - 3*d - arb.pi().log()
    gamma = (g + 2*tail(w)) * norm
    # Derivative of the perturbation: Markov's polynomial bound and |b'| < 3.
    slope = a1 + (2/w) * ((len(COEFF)-1)**2 + 3) * eps
    # First lag cell: 0 <= N-S(t) <= w*slope²*t². No singular evaluation.
    gamma += arb(0).union((s/2).exp() * w*slope**2*s*s/2)
    prev = tail(s)
    for j in range(1, n):
        end = tail((j+1)*s)
        corr = s * same[n+j].union(same[n+j+1]) + quad + interp
        gamma += 2 * (prev - end) * (norm - 2*corr)
        prev = end
    prev = tail(d-w)
    for j in range(-n, n):
        end = tail(d+(j+1)*s)
        corr = s * cross[n+j].union(cross[n+j+1]) + quad + interp
        gamma -= 2 * (prev - end) * corr
        prev = end

    if not norm > 0:
        raise ArithmeticError('witness norm not separated from zero')
    c2 = d / arb(2).sqrt()
    return ((pole + gamma - c2*overlap) / norm,
            (pole + gamma - 21*c2*overlap/20) / norm)


if __name__ == '__main__':
    ctx.prec = 128
    canonical, raised = enclose(32768)
    if not (200 < 10000*canonical < 204 and -44 < 10000*raised < -41):
        raise ArithmeticError(f'enclosures not certified: {canonical}, {raised}')
    print('Certified: 0.0200 < Q(c₂)/N < 0.0204; -0.0044 < Q(21c₂/20)/N < -0.0041')
