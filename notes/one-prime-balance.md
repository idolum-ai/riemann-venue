# One prime, two packets: a place-side lower bound

**Result (paper proof, not Lean).** Put $d=\log 2$ and $w=1/32$. For every real smooth $h$ supported in $[0,w]\cup[d,d+w]$, the repository's completed place value on its autocorrelation satisfies

$$
Q(h)\ \ge\ \bigl(\log(16/\pi)-\gamma-7/16-(\log 2)/\sqrt2\bigr)\,\|h\|_2^2.
$$

The constant is about **0.1230**. The two packets can have different shapes and either sign. This is not a bound for all tests in their enclosing interval. Small *occupied* width, not just the absence of the prime 3, does the work. No zeros, RH, or spectral identification enter the argument.

## Fix the normalization and isolate 2

Write $C(t)=\int h(x)h(x+t)\,dx$, $N=C(0)$, and $H(u)=\int h(x)e^{-iux}\,dx$. The [completed place formula](../RiemannVenue/Venue/BoundaryCompletedPlaceFunctional.lean) on $C$ has the following three terms:

$$
Q=P+G-2cC(d),\quad c=\frac{\log 2}{\sqrt2},\quad
P=\int (e^{t/2}+e^{-t/2})C(t)\,dt,\quad
G=\int \frac{|H(u)|^2}{2\pi}\bigl(\Re\psi(1/4+iu/2)-\log\pi\bigr)\,du.
$$

$G$ is **twice** the repo's Gamma pairing; $\psi=\Gamma'/\Gamma$. The angular-frequency normalization is the [self-convolution square law](../RiemannVenue/Venue/BoundarySmoothCosineLift.lean). On positive lags $C$ vanishes outside $[0,w]\cup[d-w,d+w]$. Since $d+w<\log3$, only $2^1$ survives; $2^2$ also lies outside. Each sign of $d$ contributes once. The coefficient is not fitted: at $n=2$ it is the [logarithmic derivative weight](../RiemannVenue/Weil/ExplicitFormula.lean) $-\partial_\sigma 2^{-\sigma}|_{\sigma=1/2}$ of the local divisibility response.

For all lags $|C(t)|\le N$. On the positive outer interval only a left-to-right pair contributes. Cauchy–Schwarz and $2ab\le a^2+b^2$ on the two packet norms give the sharper $|C(t)|\le N/2$. In particular the prime can cost **at most $cN$**, not $2cN$. Equal translated packets attain that cost.

## Bound the other two places without spectral input from zeta

The [digamma integral, DLMF 5.9.16](https://dlmf.nist.gov/5.9.E16), Fourier inversion of the autocorrelation, and the substitution $x=2t$ give

$$
G=-(\gamma+\log\pi)N + 2\int_0^\infty
\frac{e^{-2t}N-e^{-t/2}C(t)}{1-e^{-2t}}\,dt.
$$

For the interchange, keep the numerator together at zero: before integrating against $|H|^2$, it is $O((1+|u|)t)$ there, and $H$ is Schwartz. At infinity the integrand decays exponentially.

1. On $[0,w]$, the fraction is at least $-N$: use $e^{-t/2}C(t)\le N$. This costs at most $2wN$.
2. On $[w,\infty)$, the positive numerator term integrates, including its factor 2, to $-N\log(1-e^{-2w})\ge N\log(1/(2w))$. Only $[d-w,d+w]$ can subtract from it. There $1-e^{-2t}>1/2$ since $d-w>d/2$, and $|C(t)|\le N/2$. The subtraction costs at most $4wN$.
3. For the poles, $P=2(\int h(x)e^{x/2}dx)(\int h(y)e^{-y/2}dy)$ need not be positive. In the double integral $e^{(x-y)/2}\le e^{(d+w)/2}<2$; also $\|h\|_1^2\le 2wN$. Hence $P\ge-8wN$.

Together these give $P+G\ge [\log(1/(2w))-\gamma-\log\pi-14w]N$. Subtract the prime bound to obtain the result. Even the outward estimates $\log16>2.77$, $\log\pi<1.15$, $\gamma<0.58$ (e.g. $H_{256}-\log256<0.58$, with $H_n$ the harmonic number), and $c<0.50$ give a margin above $0.10$.

## Break the balance on the same test

Replace the weight $c$ by $c'$, leaving both other places fixed. The exact change is $-2(c'-c)C(d)$. For a nonzero real smooth packet $f$ supported on $[0,w]$, take $h=f+f(\cdot-d)$. Then $2C(d)=N$, so the sign switches exactly at $c'=(P+G)/N$. This supplies an actual family meeting the positive-overlap hypothesis in the [Lean perturbation theorem](../RiemannVenue/Venue/BoundaryPositivityReconnaissance.lean). Opposite packets reverse the slope; a single packet has zero slope.

**Computed check, not the proof.** `python scripts/probe_one_prime_balance.py` (with the pinned requirements) uses $f(t)=\exp(1-1/(1-(2t/w-1)^2))$ inside the packet and zero elsewhere. It evaluates the **frequency-side** digamma integral, not the time-domain estimate above. For $h=f+b f(\cdot-d)$, values divided by $N$ are:

| $b$ | pole | twice Gamma | prime (subtracted) | canonical $Q/N$ | $Q/N$ with weight 8 |
|---:|---:|---:|---:|---:|---:|
| 0 | 0.046289 | 2.197639 | 0 | 2.243928 | 2.243928 |
| 1 | 0.095385 | 2.175816 | 0.490129 | 1.781072 | −5.728799 |
| −1 | −0.002808 | 2.219462 | −0.490129 | 2.706783 | 10.216654 |
| 0.5 | 0.085566 | 2.180181 | 0.392103 | 1.873643 | −4.134253 |

Doubling both the Fourier period (32 to 64) and samples per packet (128 to 256) gives the same displayed digits. This is a floating-point check, not an interval enclosure.

**Decision.** The inequality passes the one-prime test, but does not single out the canonical weight: the estimate covers every $|c'|<\log(16/\pi)-\gamma-7/16\approx0.6131$. Divisibility supplies the weight; narrow support supplies the surplus. [Zhu's compact-window preprint](https://arxiv.org/abs/2608.24827) reports certified bounds on an entire, larger window; this is not a new support record. Before scaling to more primes, try widening the packets with $d+w<\log3$: can a bound keep the correlation between the Gamma integral and the prime overlap instead of charging their worst cases separately? If not, this pilot is evidence for localization, not a general arithmetic explanation.
