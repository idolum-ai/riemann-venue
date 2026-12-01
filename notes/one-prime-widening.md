# Widening the packets distinguishes some wrong weights, not the arithmetic weight alone

At width $3/8$, the place terms certify positivity even if the arithmetic weight $c_2=(\log 2)/\sqrt{2}\approx0.490129$ is **decreased by 5%**. On the other side, a single smooth test goes from positive at $c_2$ to numerically negative when the weight is **increased by 5%**. Deleting the prime also fails numerically, on a different test. Thus the size and sign of the coefficient matter, but the sign of the form on this support cannot determine the coefficient. No RH, zero evaluation, or external compact-window bound is used.

As in the [pilot](one-prime-balance.md), write $C(t)=\int h(x)h(x+t)\,dx$, $N=C(0)>0$, and $d=\log 2$. Allow **all** real smooth $h$ supported on $E_w=[0,w]\cup[d,d+w]$. In every row $w<d$ and $d+w<\log 3$: only $2^1$ contributes. We change its weight $c$, not the test, in $Q_c=P+G-2cC(d)$; $G$ includes the factor two in front of the Gamma pairing. At $3/8>d/2$ the *lag* regions overlap, but the *packets* remain disjoint.

| Packet width | Weights proved safe for every test | Weights surviving the tests tried (approx.) | Canonical $Q/N$: proved lower bound | Smallest tested $Q/N$ at $c_2$ |
|---:|---:|---:|---:|---:|
| 1/32 | [−1.900, 2.000] | [−2.048729, 2.115931] | 1.500 | 1.625802 |
| 1/8 | [−0.620, 0.900] | [−0.711734, 0.978290] | 0.410 | 0.488156 |
| 1/4 | [−0.015, 0.570] | [−0.085885, 0.609084] | 0.080 | 0.118913 |
| 3/8 | [0.315, 0.493] | [0.252346, 0.510372] | 0.003 | 0.020179 |

The inner endpoints are exact decimals, not optimized. The outer endpoints are **floating-point estimates of witness crossings**, not enclosures. For example, at $3/8$ we do not know from this experiment whether $0.500$ works for every test. A lower bound failing to certify it is not a negative test. Both the all-test family and the union of tested spaces grow with width, so the corresponding admissible intervals can only shrink.

## Why a finite inner check covers infinitely many smooth tests

Set $k(t)=e^{-t/2}/(1-e^{-2t})$ for $t>0$, and $g=\psi(1/4)-\log\pi=-\gamma-\pi/2-3\log 2-\log\pi$. Subtract the digamma identity at frequency zero from the [pilot integral](one-prime-balance.md). Since $2(N-C(t))=\int(h(x+t)-h(x))^2dx$,

$$G=gN+\tfrac12\iint_{\mathbb R^2} k(|x-y|)(h(x)-h(y))^2\,dx\,dy.$$

The remaining integrand is nonnegative; Tonelli applies. The translated difference has squared norm $O(t^2)$ near zero, and $k$ decays exponentially at infinity. This identity counts *pairs of points*, not disjoint lag bands.

Partition each packet into $n$ cells of length $s=w/n$ (respectively $n=32,64,128,256$). On cell $i$, with midpoint $m_i$, write $h=y_i/\sqrt{s}+u_i$ where $u_i$ has mean zero; put $e_i=\|u_i\|_2^2$. Thus $N=\sum_i(y_i^2+e_i)$. The following estimates define the matrices in the [inner checker](../scripts/check_one_prime_widening.py).

1. **Interior pairs.** Since $k$ decreases, take $K_{ij}\le s\,k(|m_i-m_j|+s)$, nonnegative. Integrating the square on cell pair $(i,j)$ contributes at least $K_{ij}[(y_i-y_j)^2+e_i+e_j]/2$, including for $i=j$. The row sum of $K$ therefore controls the fluctuations as well as the cell means.
2. **Pairs with one point outside.** Here $h$ is zero at that point. Put $T(t)=\int_t^\infty k(v)\,dv=\operatorname{atanh}(e^{-t/2})+\arctan(e^{-t/2})$. For a left-packet cell $[l,r]$, a lower bound for $\int_{E_w^c}k(|x-z|)\,dz$ at every interior $x$ is $V_i=T(r)+T(w-l)-[T(d-r)-T(d+w-r)]$. Indeed the first two terms bound the two tails outside the left packet from below, and the mass removed by the right packet is largest at $r$. Reflect for the right packet. The two orderings cancel the factor $1/2$ in the energy.
3. **Poles.** The signed pole kernel is $p(x-y)=2\cosh((x-y)/2)$. Its derivative has magnitude less than 1 on $[-d-w,d+w]$. Freezing it at the midpoints costs at most $s\|h\|_1^2\le 2wsN$. Its remaining contribution is the mean matrix with entries $s\,p(m_i-m_j)$; there is no assumption that the pole *form* is positive.
4. **Prime.** Translation by $d$ aligns the cells of the two packets. The prime term on the means is $-c\,y^tJy$, where $J$ swaps the two packets without reversing their cells. There are no mean/fluctuation cross terms. Cauchy–Schwarz gives a cost at most $|c|\sum_i e_i$ on the fluctuations. In particular $|2C(d)|\le N$ even when $w>d/2$.

For the rounding convention, set $S=10^8$. The checker encloses the coefficients with Arb ball arithmetic, rounds $K$ down and replaces each pole entry by $B_{ij}$ within $3/S$. The latter costs at most $(6n/S)\|y\|^2$ by the absolute row sum. Choose $a_i$ by rounding $g+V_i-2ws-6n/S$ down and adding $\sum_j K_{ij}$. The four estimates give the **all-test** bound

$$Q_c\ \ge\ y^t[\operatorname{diag}(a)-K+B-cJ]y+\sum_i (a_i-|c|)e_i.$$

To certify a margin $b$, the checker verifies both $\min_i a_i-|c|\ge b$ and positivity of the bracket matrix minus $bI$. Floating-point Cholesky only *proposes* a rational factor $L$. The acceptance test forms the residual after subtracting $LL^t$ in exact integer arithmetic after scaling, and requires positive diagonal entries exceeding the sum of the absolute off-diagonal entries in every row. This proves positivity independent of the quality of the proposed factor. Checking the two end weights suffices by affinity in $c$. For the separate canonical margin, the checker uses $0.49013$, reserves an extra $10^{-5}N$, and encloses $|c_2-0.49013|<10^{-5}$. This is a computer-assisted bound using interval elementary functions and integer arithmetic, **not** a Lean theorem.

## What the finite tests exclude

The [outer probe](../scripts/probe_one_prime_widening.py) multiplies the pilot's smooth bump by polynomials of degree at most 24, with independent real coefficients on each packet (50 dimensions). This includes equal, opposite, unequal, single and differently shaped packets. It computes the signed pole moments and angular-frequency digamma Gram matrix once per space; the second packet has Fourier phase $e^{-idu}$, not a shift rounded to grid points. In packet-orthonormal coordinates $J$ represents $2C(d)$. Thus the whole weight scan uses the **same** lines $Q_c/N=A-cD$, with $A=(P+G)/N$, $D=2C(d)/N$. For $D>0$ the test gives an upper crossing, for $D<0$ a lower one, and for $D=0$ it is insensitive to the weight.

With $M$ the positive definite *tested* matrix at $c_2$, solve $Jv=\mu Mv$. The two extremal crossings are $c_2+1/\mu_{\min}$ and $c_2+1/\mu_{\max}$. At each wider support intersect with all earlier tested intervals; do not discard earlier tests or assume their spans are contained in the new polynomial span. At width $3/8$ the extremizers give:

| Fixed endpoint test | $D$ | $Q_0/N$ | $Q_{0.95c_2}/N$ | $Q_{c_2}/N$ | $Q_{1.05c_2}/N$ | $Q_8/N$ |
|---|---:|---:|---:|---:|---:|---:|
| Lower crossing | −0.98030 | −0.247375 | +0.209075 | +0.233098 | +0.257122 | +7.595016 |
| Upper crossing | +0.99693 | +0.508807 | +0.044612 | +0.020181 | −0.004250 | −7.466658 |

**Numerical controls.** At degree 24 doubling both cells per packet (384 to 768) and Fourier period (about 32 to 64) moves every crossing by less than $2\times10^{-7}$. At degree 12 the widest interval was $[0.230493,0.513746]$: shape truncation matters more than the observed grid drift. The probe checks Parseval mass, and recomputes the two endpoint lines at each width by direct time-domain autocorrelation and Simpson quadrature. These checks are not rigorous error bars for the outer column.

From the repo root (`uv` installs the inner checker's pinned Arb binding in isolation; the outer probe uses the [repository requirements](../requirements.txt)):

```sh
OPENBLAS_NUM_THREADS=2 uv run --script scripts/check_one_prime_widening.py
OPENBLAS_NUM_THREADS=2 python scripts/probe_one_prime_widening.py
```

**Decision for [#30](https://github.com/idolum-ai/riemann-venue/issues/30).** Localization certifies a whole interval of incorrect coefficients, while the witnesses distinguish zero and a nearby upward perturbation. Before changing the prime support, the smallest useful follow-up is to certify the negative sign for **one fixed** $+5\%$ witness. That would turn the upper-side discrimination into a proof; it would not explain why divisibility selects exactly $c_2$.
