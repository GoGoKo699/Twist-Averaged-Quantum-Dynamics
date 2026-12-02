# Static flux averaging is sharp

The relevant comparison class uses a single time-independent, normalized measure over a **common** seam phase, with the same measure used for every reported local observable. A finite signed measure is allowed in this obstruction. Different phases on different species or nonlinear extrapolation define other protocols.

## An exact two-species obstruction

Take even $L\geq4$, two independent fermion species with identical real uniform nearest-neighbor hopping $j\neq0$, and onsite energy zero. On the line, let each site $qL$ independently contain a local up-down pair with probability $p\in(0,1)$, and otherwise be empty. All other sites are empty. The ring uses the one-cell marginal of that product state.

Write $z=jt$. The line propagator between site $qL$ and the root is

```math
a_q=(-i)^{qL}J_{qL}(2z),
```

where $J_n$ is the Bessel function. This follows from the nearest-neighbor walk expansion, with first nonzero coefficient $(-i)^{|q|L}/(|q|L)!$ at degree $|q|L$. The coefficients $a_q$ are real for even $L$ and $a_{-q}=a_q$. The seam phase weights the lifted paths with $e^{iq\phi}$, so the ring return amplitude is $A_\phi=\sum_q e^{iq\phi}a_q$.

The ring density and doublon expectation are $p|A_\phi|^2$ and $p|A_\phi|^4$. Conditioned on the independent pair-presence bits $b_q$, the species evolve independently on the line. The corresponding expectations on the line are

```math
p\sum_q |a_q|^2,\qquad
\mathbb E\left[\left(\sum_q b_q |a_q|^2\right)^2\right].
```

The distinction is that one ring pair supplies every image path, while distinct occupied sites of the line supply independent pair bits.

For a normalized measure $\mu$ over fluxes, let $m_k=\int\cos(k\phi)\,d\mu(\phi)$. Through degree $2L$ the return amplitude is $a_0+2a_1\cos\phi+2a_2\cos(2\phi)$. At degree $L$ the averaged density bias in $z$ has coefficient $4p(-1)^{L/2}m_1/L!$. In particular, the untwisted ring can attain this bias order. To eliminate that coefficient the measure must have $m_1=0$.

With $m_1=0$, the density bias coefficient at order $2L$ is

```math
p\,m_2\left(\frac{4}{(2L)!}+\frac{2}{(L!)^2}\right).
```

Reproducing density through degree $2L$ therefore forces $m_2=0$. With both moments zero, $\int\cos^2\phi\,d\mu=1/2$. The ring doublon expectation has a contribution $12p\,a_0^2a_1^2$ at degree $2L$ from the first-winding amplitudes. On the line the two distinct image sites contribute $4p^2 a_0^2a_1^2$ at that degree. Terms involving the zero image alone match. The resulting bias is

```math
\bigl[z^{2L}\bigr]\left(\int F_{L,\mathrm{double}}\,d\mu
 -F_{\infty,\mathrm{double}}\right)=\frac{4p(3-p)}{(L!)^2}.
```

It is strictly positive. Two antipodal settings attain agreement through degree $2L-1$ for the entire model, which is therefore the sharp worst-case guarantee for static common-flux averaging.

## One setting can fail

Use one species, even $L\geq4$, initial occupation at site $1$ modulo $L$, and the density at site $0$. Use uniform real hopping $j$ and add a real onsite potential $V\neq0$ at site $2$ modulo $L$. Site $2$ lies only in the interior of the long arc from $1$ to $0$.

The shortest arcs have lengths $1$ and $L-1$. If the short-arc amplitude is independent of the seam phase and the long arc has factor $e^{i\phi}$, the leading short part is $-ijt$, while the leading long part is $e^{i\phi}(-ijt)^{L-1}/(L-1)!$. Their interference appears at degree $L$ with a nonzero multiple of $\cos\phi$. At the next degree, a single onsite insertion along the long arc contributes $e^{i\phi}(-i)^L j^{L-1}Vt^L/L!$ to the amplitude. The short arc has no onsite insertion at its next order. This yields a nonzero multiple of $\sin\phi$ at degree $L+1$ of the probability. Reversing the phase convention only reverses the sine sign.

For line evolution, density is the sum of the probabilities from all input images. Those arc amplitudes belong to different sites and their cross term is absent. Any more distant image needs at least $L+1$ hops, so cannot contribute an interference term at a degree below $L+2$. Since no fixed $\phi$ zeros both trigonometric coefficients, one static setting cannot match through degree $2L-1$ on this instance. The conclusion concerns a setting fixed across evolution times.
