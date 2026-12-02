# Widening the packets distinguishes some wrong weights, not the arithmetic weight alone

At width $3/8$, the place terms certify positivity for every test even if the arithmetic weight $c_2=(\log 2)/\sqrt{2}\approx0.490129$ is **decreased by 5%**. On the other side, a [fixed smooth test](#a-certified-sign-change-on-the-same-test) is positive at $c_2$ and provably negative when the weight is **increased by 5%**. Deleting the prime also fails numerically, on a different test. Thus the size and sign of the coefficient matter, but the sign of the form on this support cannot determine the coefficient. No RH, zero evaluation, or external compact-window bound is used.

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

## A certified sign change on the same test

**Result.** At $w=3/8$, one explicit real smooth $h$ satisfies $0.0200<Q_{c_2}(h)/N<0.0204$ and $-0.0044<Q_{21c_2/20}(h)/N<-0.0041$. The [standalone certificate](../scripts/check_one_prime_witness.py) bounds the continuous functional, not the sampled matrix. It uses Arb interval arithmetic; it is not a Lean proof.

**Which test?** On the left packet put $z=2x/w-1$ and $f(x)=\exp(1-1/(1-z^2))\sum_{j=0}^{24} b_j L_j(z)$ for $|z|<1$, zero elsewhere. Here $L_j$ is the Legendre polynomial with $L_j(1)=1$, and the exact $b_j$ are `COEFF[j]` in the checker divided by $10^8$. Put $h(x)=f(x)+f(d+w-x)$.

To recover the coefficients from the finest scan, normalize the entire upper-crossing eigenvector to unit Euclidean norm, then split it into two blocks. For each block $v$, solve $Rb=v/\sqrt{w/768}$ with $R$ from the sampled bump-times-Legendre QR. After a common sign choice and reflection of the second block, both recovered coefficient vectors differed from the stored decimals by less than $6\times10^{-9}$ per entry. The certificate allows independent changes of $10^{-8}$ per entry in either packet. Neither this provenance nor an assumption that the witness is optimal is needed for the proof.

**What is integrated?** Let $S(t)$ be the sum of the two within-packet autocorrelations and $X(t)=\int f_L(x)f_R(x+t)\,dx$ the cross-correlation in local packet coordinates. Then $N=S(0)$, $C(d)=X(0)$ and, with $g,k,T$ as above,

$$G=(g+2T(w))N+2\int_0^w k(t)(N-S(t))\,dt-2\int_{-w}^w k(d+t)X(t)\,dt.$$

This is the energy identity with the self and cross pairs counted separately, including where the lag bands overlap. For the exact reflected witness, $P=2e^{-(d+w)/2}(\int h(x)e^{x/2}\,dx)^2$. Both weights use the same $P,G,N,C(d)$.

**Where the error bounds come from.** Write $A_0=2$, $A_1=100$, $A_2=40000$. The checker encloses $|f|,|f'|,|f''|$ below these constants on 4096 panels; derivatives are in the physical $x$ coordinate. At the two flat endpoints it bounds $e^{1-1/q}/q^k$ by monotonicity for $q=1-z^2\le 4/4096$ and $0\le k\le4$, never dividing by zero.

- At lag nodes spaced by $s=w/32768$, multiplying sample polynomials gives all trapezoidal correlation sums; reversing the sample order implements correlation rather than convolution. For each individual correlation the quadrature error is at most $ws^2(2A_0A_2+2A_1^2)/12$, by differentiating the product twice. Between nodes the linear interpolation error is at most $s^2 w A_1^2/8$: integrating by parts gives $|\int f_L(x)f_R''(x+t)dx|=|\int f_L'(x)f_R'(x+t)dx|\le w A_1^2$. The same bound applies to self pairs. The checker takes the hull of the endpoint enclosures plus these errors and multiplies it by the positive kernel mass $T(a)-T(b)$ on each lag cell $[a,b]$.
- In the first self-lag cell, use $0\le N-S(t)\le w\|f'\|_{\infty,\max}^2t^2$ by the translation difference bound for both packets (use the larger of their derivative bounds). Since $k(t)=e^{t/2}/(2\sinh t)\le e^{s/2}/(2t)$, the entire contribution lies between zero and $e^{s/2}w\|f'\|_{\infty,\max}^2s^2/2$. The pole moment uses the trapezoid bound too: the second derivative of its two weighted packet integrands in sum is bounded by $2e^{(d+w)/2}(A_2+A_1+A_0/4)$.
- To cover rounding of the witness itself, $|L_j|\le1$ gives a profile error $\epsilon=25\times10^{-8}$ and hence a pointwise product error $\epsilon(2A_0+\epsilon)$. Charge it over length $w$ per correlation and over $(2w)^2$ times the maximum pole kernel for $P$. For the first self-lag cell only, increase the derivative bound by $(2/w)(24^2+3)\epsilon$: Markov's polynomial inequality bounds the derivative of the polynomial error, and the bump has $z$-derivative bounded by $8/e<3$. These allowances do not require the rounded packets to be reflections.

From the repo root (`uv` isolates the checkers' pinned dependencies; the numerical probe uses the [repository requirements](../requirements.txt)):

```sh
uv run --script scripts/check_one_prime_witness.py
OPENBLAS_NUM_THREADS=2 uv run --script scripts/check_one_prime_widening.py
OPENBLAS_NUM_THREADS=2 python scripts/probe_one_prime_widening.py
```

**Decision for [#30](https://github.com/idolum-ai/riemann-venue/issues/30).** The $+5\%$ perturbation is ruled out, not merely outside the inner bound. The $-5\%$ perturbation is proved safe for every test on this support. This proves discrimination without uniqueness. The zero-weight witness and the precise endpoints of the finite search remain numerical.
