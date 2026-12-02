# Can the divisibility square pay for the prime term?

**Not by adding a nonnegative remainder.** On the two packets from [#31](one-prime-widening.md), the simplest divisibility square can reproduce the prime-2 term exactly. But then the square alone is already larger than the entire completed value on a certified test. The sign of the completed value is not in doubt on this window. The question is whether divisibility explains how the two packets interact.

## What divisibility supplies

For a finitely supported real vector $v$ on the positive integers, the [incidence–totient factorization](../RiemannVenue/Kernels/GCD.lean) and [diagonal normalization](../RiemannVenue/Kernels/Positivity.lean) give

$$
\sum_{m,n} v_m\frac{\gcd(m,n)}{\sqrt{mn}}v_n
=\sum_{j\ge1}\varphi(j)\left|\sum_{j\mid m}\frac{v_m}{\sqrt m}\right|^2.
$$

On powers of $p$ the matrix entries are $a^{|i-j|}$, with $a=p^{-1/2}$. This also explains a **coefficient**, not the sign of the completed formula. At scale $a=p^{-\sigma}$ the Fourier series with those entries is the Poisson density $P_a$. Its [centered logarithm](../RiemannVenue/Venue/BoundaryLogPoissonBridge.lean) is

$$
\log P_a(0)-\log P_a(\theta)=2\sum_{r\ge1}\frac{a^r}{r}(1-\cos r\theta).
$$

Applying $-\partial_\sigma$ gives the weights $(\log p)a^r$; at $\sigma=1/2$ these are the prime-power weights. The score is **centered**: with $\theta=u\log p$, integrating $1-\cos(r\theta)$ against the autocorrelation's Fourier density gives $C(0)-C(r\log p)$, not $-C(r\log p)$. The [constant term must be removed at each finite truncation](../RiemannVenue/Venue/BoundaryCompletedTestIdeal.lean). Thus the positive Gram matrix and the positive centered score do not by themselves bound the [completed form](../RiemannVenue/Venue/BoundaryCompletedPlaceFunctional.lean).

## A coefficient-matched square overshoots at the canonical weight

Fix $d=\log 2$, $w=3/8$, $a=1/\sqrt2$, $c_2=da$. Take real smooth $f,g$ supported in $[0,w]$ (extended by zero) and set $h(x)=f(x)+g(x-d)$. Since $w<d$ and $d+w<\log 3$, the packets are disjoint and only $2^1$ contributes. Write $C(t)=\int h(x)h(x+t)\,dx$, $N=C(0)=\|f\|_2^2+\|g\|_2^2$, and $C(d)=\langle f,g\rangle$. In the [place conventions](one-prime-balance.md), $Q_c(h)=P(h)+G(h)-2cC(d)$, with $G$ **twice** the Gamma pairing.

Restrict the normalized gcd matrix to indices $1,2$. Evaluate it on $(f(x),-g(x))$ and integrate in $x$. The minus sign gives the prime subtraction its best chance: the two divisor coordinates give exactly

$$
D(f,g)=\|f-ag\|_2^2+\|ag\|_2^2=N-2a\langle f,g\rangle.
$$

To put the full prime term into this square with one common multiplier, that multiplier must be $c_2/a=d$. This leaves a unique remainder:

$$
Q_{c_2}(h)=dD(f,g)+R(h),\qquad R(h)=P(h)+G(h)-dN.
$$

**Counterexample to $R\ge0$.** Since $2\langle f,g\rangle\le N$, the matched square satisfies $dD/N\ge d(1-a)>0.20$ whenever $N>0$ (use $d>0.69$ and $1-a>0.29$). But the [fixed witness](one-prime-widening.md#a-certified-sign-change-on-the-same-test) has $0.0200<Q_{c_2}(h)/N<0.0204$. Hence $R(h)/N<-0.1796$. This uses the certified value at the **actual** weight, not the numerical optimizer or the negative value at a perturbed weight. It rules out this particular lower bound $Q_{c_2}\ge dD$, not all maps into a space of divisor coordinates.

## The mixed term a different construction must control

Let $A(f)=P(f)+G(f)$ for the single packet alone. Translating a packet leaves its autocorrelation unchanged, so the other diagonal entry is $A(g)$. For the interaction of the two packets put $t=d+y-x$ and define

$$
B(f,g)=\int_0^w\!\int_0^w f(x)g(y)
\left[2\cosh(t/2)-\frac{e^{-t/2}}{1-e^{-2t}}\right]\,dy\,dx.
$$

The pole kernel $2\cosh(t/2)$ contributes twice its left–right integral. For Gamma, the [difference-square formula](one-prime-widening.md#why-a-finite-inner-check-covers-infinitely-many-smooth-tests) has kernel $k(t)=e^{-t/2}/(1-e^{-2t})$ and prefactor $1/2$. Subtract the two single-packet energies: on a left–right pair the difference of squares is $(f-g)^2-f^2-g^2=-2fg$, and the two orderings contribute equally. There is no singular integral to split: only the mixed pairs remain and $t\ge d-w>0$. This works even though the autocorrelation lag bands overlap at this width. The orientation $d+y-x$ matters for different packet shapes.

Thus $Q_c(h)=A(f)+A(g)+2[B(f,g)-c\langle f,g\rangle]$. The exact one-prime target is $A\ge0$ and, for **every pair** $f,g$,

$$
\boxed{\;\big|B(f,g)-c_2\langle f,g\rangle\big|^2\le A(f)A(g).\;}
$$

Necessity: apply positivity to $sf(x)+ug(x-d)$ for all real $s,u$; the determinant of its two-by-two form must be nonnegative, including when a diagonal vanishes. Sufficiency: the bound makes the worst cross term no smaller than $-2\sqrt{A(f)A(g)}$. In words, the interaction after subtracting the prime must fit within the geometric mean of the two standalone values.

## What existing proofs explain

- **Positivity from short support predates this project.** [Bombieri (2000)](https://eudml.org/doc/252338) reproves Yoshida's small-support positivity theorem. [Connes–Consani, *Weil positivity and Trace formula*, Thm. 6.11](https://arxiv.org/abs/2006.13771) bound the archimedean functional below by a positive compressed scaling trace minus an explicit multiple of a squared Fourier value. They control the discrepancy; they do not just exhibit a square. Their support is $[2^{-1/2},2^{1/2}]$ in multiplicative coordinates, with Fourier vanishing conditions for positivity. There is no nonzero prime-2 charge on that window.
- **Testing the importance of 2 has a close precedent.** [Connes–Consani, *Spectral triples and ζ-cycles*, §§2.2–2.4](https://ems.press/content/serial-article-files/44477) test what happens if $W_2$ is omitted or replaced by $W_q$ for real $q$ near 2. At log length $\log 3$ they report negative finite-matrix eigenvalues at $q=1.9999$ and $2.0005$. This varies **both** the lag and the weight; it is numerical evidence. Our certified witness keeps the lag, both correction terms and the test fixed, and changes **only** the weight. These are not competing thresholds.
- **A direct proof already covers these packets.** [Zhu, v2, Thms. 1.1–1.2 and Cor. 6.3](https://arxiv.org/html/2608.24827v2) reports $Q\ge 8.9\times10^{-18}\|h\|_2^2$ for generators supported in $[-0.8,0.8]$, including both parity sectors. Our support fits after translation since $d+w<1.6$. The proof bounds a frequency tail of the Gamma-minus-prime symbol and certifies a finite matrix with its coupling error. That matrix represents the **completed** form; it is not the gcd matrix. The bound is for the canonical weights.
- **Liu's Gram determinant estimates a different quantity.** In [Liu's written reconstruction, §§1–3, 45–47](https://arxiv.org/abs/2611.38136), upper and lower bounds on an automorphic Gram covolume give a one-sided bound for a weighted prime remainder in a progression. A Mellin criterion then excludes off-line zeros. Combining that conclusion with the repository's [RH implication](../RiemannVenue/Venue/BoundaryPositivityReconnaissance.lean) gives the sign, but does not compare the divisor sums above to $A$ and $B$ on a given test.

**Decision.** The boxed inequality is already true on this support by [#31's all-test certificate](one-prime-widening.md); in fact it stays true for every $c\in[0.315,0.493]$ in place of $c_2$. What is missing here is a *derivation from divisibility*, not another positivity theorem. A concrete next attempt would construct two linear maps from packets into a common space of divisor coordinates, with inner product $B(f,g)-c_2\langle f,g\rangle$ and squared norms bounded by $A(f)$ and $A(g)$ respectively. Cauchy–Schwarz would then give the comparison. The maps and norm bounds must come from independent identities: factoring the already-positive completed form would assume the result. Until there is such a candidate or an independent mixed-term estimate, stop at one prime. This comparison is not a claim that no other proof exists.
