# Minimum settings for three-round odd-ring dynamics

Take an odd ring of length $L$ with unit nearest-neighbor hopping and no onsite terms. Each shot draws one seam factor $z=e^{i\phi}$ and one native pulse order, repeats the order $r$ times with $h=T/r$, and measures one site occupation. A setting is a distinct pair of seam and order. The ensemble weights and pulse fractions are fixed in advance and independent of $T,h$, the input, and the readout. Each bond's real pulse fractions sum to one per period. Bonds in a parallel round are pairwise disjoint.

A localized input on the ring corresponds to occupying its residue class modulo $L$ on the line. A general diagonal filling profile repeats with period $L$. The digital comparison lifts every scheduled layer with that same period. Define weak step bias against exact ring dynamics averaged over the same phase marginal. Adding the exact ring-to-line bias gives the total error against the exact line.

| Available seam phases | Minimum three-round settings | Construction |
| --- | ---: | --- |
| Either real seam | 2 | Forward and reverse at one real seam |
| $+i,-i$ | 4 | Forward and reverse at each phase |
| Nonreal phases with both signs of $\sin\phi$ | 4 | Choose one of each sign, balance the sine moment, and use both orders at each phase |
| Nonreal phases of one sine sign | Infeasible | Their first winding moment cannot vanish |

The guarantees are fixed-time weak step bias of order $h^2$ and matching all hopping-insertion coefficients below $2L$. The table uses one ensemble across all site preparations and readouts. The two-setting optimum and the four-setting result for $+i,-i$ also hold for one fixed readout and all localized inputs. A guarantee at a single prescribed input, output, and time can have different minima.

## Winding and the real seam

Expand each hopping exponential and lift each amplitude history to the line. The ring occupation pairs histories with the same endpoint residue. The period-matched line occupation pairs histories with the same lifted endpoint. The additional ring cross terms have relative winding $q\ne0$. They carry seam factor $z^q$, require at least $|q|L$ hopping insertions, and have total insertion parity $qL$ modulo two. The remaining factors are real apart from $(-i)^k i^\ell$ for the two amplitudes.

Below $2L$ insertions the only possible nonzero windings are $q=\pm1$. Since $L$ is odd, their combined contribution is proportional to $\sin\phi$. One real phase therefore cancels them for any word and period count. Holding the same order law at two phases with zero mean sine also cancels them. The necessity witness in the continuum limit is a transition between neighboring sites. The one-hop and $(L-1)$-hop shortest arcs interfere at degree $L$ with a nonzero coefficient proportional to $\sin\phi$.

An exact symmetry explains the equivalence of the two real phases. With $D_{jj}=(-1)^j$, each bond Hamiltonian obeys $H_j(-\bar z)=-D\overline{H_j(z)}D$. The resulting propagator satisfies $U(-\bar z)=D\overline{U(z)}D$ for each fixed order. Real seams $+1$ and $-1$ give identical occupation probabilities at any $T,h$. The hopping-only hypothesis matters because an onsite insertion can change the complex phase of a path without changing its hopping parity.

## Three rounds and the weak error

Let $A_j=-iH_j$, $A=\sum_j A_j$, and $C_j=[A_j,A_{j+1}]$, with indices modulo $L$. The logarithm of a consistent word $K(h)$ has the expansion

```math
\log K(h)=hA+\frac{h^2}{2}\sum_j s_j C_j+O(h^3).
```

Write $S=\sum_j s_j$. A once-used adjacent bond pair contributes $+1$ or $-1$ to $S$. A repeated bond uses two rounds and both its neighbors occur in the third. The two incident pair coefficients are opposite for any real split fractions. Repeated bonds are independent. The number of once-used pairs is $L-2|R|$, where $R$ is the set of repeated bonds, so $S$ is an odd nonzero integer.

At fixed $T$, repeating the word gives the exponent $TA+(Th/2)\sum_j s_j C_j+O(h^2)$. Order reversal changes $s$ to $-s$. Equal averaging of the two frozen orders cancels the linear dependence on $h$. The same argument applies to the full averaged channel.

## Exact local response ranks

To test the linear term, use the derivative

```math
\mathcal R_\phi(s;T)_{ab}
=\left.\frac{\partial}{\partial\epsilon}
\left|\left[\exp\left(T\left(A+\epsilon\sum_j s_j C_j\right)\right)\right]_{ab}\right|^2\right|_{\epsilon=0}.
```

The linear step coefficient is $\mathcal R_\phi/2$. A time degree $k$ in this response uses $k+1$ original hopping insertions, since one $C_j$ replaces two hops. Below $2L$ insertions, the odd time degrees are phase-independent neutral terms and the even degrees are single-winding terms proportional to $\sin\phi$.

For the imaginary phases an exact gauge sets $A_j=|j\rangle\langle j+1|-|j+1\rangle\langle j|$, giving seam $i^L$. Reversing all bond phases in this gauge negates $A$ and preserves $C_j$, so the neutral rows are common to both phases and the winding rows change sign. The factorial-scaled response rows admit two sets of simple witnesses for $L\ge5$.

- Time degree three on the transition $j+2\to j$ gives $6s_j$. The unique two-hop path interferes with its commutator contraction.
- Time degree $L-1$ on the return to $a$ gives $4(S-s_{a-1})$. One amplitude stays at the root. The derivative amplitude winds once using one commutator and $L-2$ ordinary hops. It may contract any adjacent pair except the one that straddles the root. The two winding directions contribute equally.

The witnesses are full rank, with absolute determinants $6^L$ and $4^L(L-1)$. They give combined rank $2L$ at $+i,-i$. The [exact verifier](../verification/check_odd_ring_settings.py) also tests the stricter choice of a fixed measurement site.

| Sites | All readouts, neutral + winding | Readout at 0, neutral + winding |
| ---: | ---: | ---: |
| 5 | $5+5=10$ | $4+5=9$ |
| 7 | $7+7=14$ | $6+7=13$ |
| 9 | $9+9=18$ | $8+9=17$ |

At a real seam the winding block vanishes. The two real phases give the same neutral block.

### One fixed readout

Write $L=2m+1$ and fix readout 0. The neutral rows at shortest distances $d=2,\ldots,m$ in either direction give the sums of the commutator coefficients on those shortest arcs at degree $2d-1$. Taking differences kills $s_0,\ldots,s_{m-2}$ and $s_{m+1},\ldots,s_{L-2}$ in every null vector. The degree-three nearest-site row then kills $s_{L-1}$. The degree-$L$ row for source $m$ detects $s_{m-1}+s_m$. The short image contributes a single extra backtrack with the leap through the opposite bond. The complementary long image contributes its shortest path with one commutator contraction. These terms have the same coefficient.

The unresolved difference of the last two entries is an infinitesimal conjugation by the opposite-bond generator. It mixes only the two opposite input columns in row 0. In the real skew gauge the response there is proportional to the product of the propagator entries from those two columns. Reflection interchanges the entries under $T\mapsto -T$, so the product has zero odd-time part. The neutral rank is exactly $L-1$ and every neutral null vector has zero circulation.

For the fixed-root winding block, at degree $L-1$ the return detects $\sum_{j=0}^{L-2}s_j$. The rows for source $b=1,\ldots,L-2$ at that degree have nonzero factors multiplying

```math
-b\sum_{j=0}^{b-2}s_j+(L-b)\sum_{j=b}^{L-2}s_j.
```

They come from contracting a consecutive bond pair in either of the two shortest interfering arcs. Once the sum vanishes, the source rows successively force $s_0,\ldots,s_{L-2}$ to vanish. The degree-$L+1$ return detects $s_{L-1}$. A once-winding path can use the root-straddling leap only with an extra backtrack. It places the opposite hop before the leap at the start or after it at the end. The reversed winding gives the same coefficient. This uses only $L+2<2L$ insertions.

For the unit triangle the distance-two neutral witness overlaps the nearest-site transition. The degree-three neutral off-diagonal row instead detects $S$. All neutral rows are proportional to that circulation since the neutral response is skew and has zero row sums on three sites. The all-readout winding returns still have rank three. At a fixed root the winding rank is three using degrees two and four. These ranks yield the same setting minima for the triangle.

## Why the minima are sharp

The neutral witnesses enforce zero weighted mean circulation. For $L\ge5$ with all readouts they enforce zero mean vector as well. The winding witnesses and the continuum winding condition enforce, respectively,

```math
\sum_a p_a\sin(\phi_a)s^{(a)}=0,\qquad
\sum_a p_a\sin(\phi_a)=0 .
```

At $+i,-i$, both phase marginals must be positive, and the conditional mean circulation must vanish at each phase. Every individual word has odd circulation, so each phase needs at least two orders. A balanced phase draw and an independent fair order draw attain four settings.

For two arbitrary phases, either both sines vanish or neither vanishes. Nonzero weighted sines would be opposite. The winding response would then force the two coefficient vectors to agree, violating the zero mean circulation. Every two-setting solution therefore uses real seams. One setting always violates the neutral condition.

For three all-nonreal settings with all readouts at $L\ge5$, the two vector constraints force all three coefficient vectors to be proportional. The weight vector and the sine-weight vector are independent because their sine mean vanishes. Proportional legal words can differ only by a sign. In a legal word all coefficients of a magnitude other than one sum to zero, because they occur only as opposite pairs at repeated bonds. The entries of magnitude one carry the nonzero circulation. Scaling by any magnitude other than one contradicts this property. At $L=3$ use the two scalar circulation constraints and the fact that every circulation is $\pm1$. One sign group among three settings is a singleton, and the scalar and signed winding constraints require its sine to vanish. This proves the four-setting lower bound for the all-nonreal case in the table.

Satisfying only the weak rows below $2L$ does not guarantee fixed-time weak second order. For example, mix reverse at the real seam with weight $1/2$ and forward at each of $+i,-i$ with weight $1/4$. This cancels all first-order rows below $2L$ but can leave linear step bias from winding $\pm2$. The comparison code includes this case.

## Resource comparison

A three-coloring partitions bonds into disjoint matchings. Use one full pulse per bond in the forward or reverse color order. For the four-round construction, single out a bond $Q$ and partition the remaining path into matchings $A,B$. Repeat the symmetric word $A/2,Q/2,B,Q/2,A/2$ and merge consecutive half-$A$ layers. Each component denotes a matching pulse with the indicated time fraction.

| Frozen protocol | Settings | Rounds per shot | Native calls per shot | First possible winding bias |
| --- | ---: | ---: | ---: | ---: |
| Forward/reverse, real seam | 2 | $3r$ | $Lr$ | $2L$ |
| Forward/reverse, fixed $+i$ | 2 | $3r$ | $Lr$ | $L$ |
| Forward/reverse, $+i,-i$ | 4 | $3r$ | $Lr$ | $2L$ |
| Symmetric, real seam | 1 | $4r+1$ | $(L+1)r+(L-1)/2$ | $2L$ |
| Symmetric order, $+i,-i$ | 2 | $4r+1$ | $(L+1)r+(L-1)/2$ | $2L$ |

Fresh forward/reverse choices each period also give weak second order. The one-step mean channel is second order and its $r$-th power gives the averaged channel. A fixed phase now needs $r$ order draws and has two primitive orders but up to $2^r$ full histories. The scheduled depth is at most $3r$, with identical adjacent matching layers mergeable at order changes. The winding rule holds for a real seam or for the same history law at both imaginary phases.

All the second-order methods have sufficient repetitions $r=O(\epsilon_{\rm step}^{-1/2})$ for a separate fixed-time step tolerance. Constants depend on the method and $T$. The winding bias needs its own budget. For statistical tolerance $\eta$ and failure probability $\delta$, a sufficient **total** count is $\lceil\log(2/\delta)/(2\eta^2)\rceil$ shots. Each result is Bernoulli with the ensemble mean, even under setting randomization. Multiply the per-shot rounds and calls by this total count.

Here is a uniform-ring example at $T=1,r=32$, maximizing the absolute occupation error over all periodic diagonal preparations and all readouts. The exact line occupation uses the sum of squared Bessel amplitudes over all images of each residue.

| Protocol | 5 sites | 7 sites | 9 sites |
| --- | ---: | ---: | ---: |
| Frozen forward/reverse, real seam | $4.4232\times10^{-4}$ | $3.1742\times10^{-4}$ | $3.1743\times10^{-4}$ |
| Frozen forward/reverse, fixed $+i$ | $1.3151\times10^{-1}$ | $1.5301\times10^{-2}$ | $1.2230\times10^{-3}$ |
| Frozen forward/reverse, $+i,-i$ | $2.5894\times10^{-4}$ | $3.1726\times10^{-4}$ | $3.1743\times10^{-4}$ |
| Fresh forward/reverse, real seam | $2.7154\times10^{-4}$ | $1.7077\times10^{-4}$ | $1.7232\times10^{-4}$ |
| Symmetric, real seam | $2.2824\times10^{-4}$ | $1.3793\times10^{-4}$ | $1.4007\times10^{-4}$ |

The frozen three-round protocols use 96 rounds per shot. The symmetric circuit uses 129 but has a smaller step-bias constant in this example. At matched tolerances the required repetitions therefore matter.

## Provenance and learning

The [two-flux proof](two-flux.md) supplies the period-matched line and winding selection. The [odd-cycle scheduling proof](https://github.com/GoGoKo699/Odd-Cycle-Trotter-Processing/blob/70afcb07923240deb4d606c79eb06d73bbef5991/science/phased_rings.md) supplies the signed circulation and the merged four-round construction. This account combines the two constraints into a settings lower bound for measured occupations.

Blanes, Casas and Murua, [*Splitting methods for differential equations*](https://arxiv.org/html/2401.01722v3), Acta Numerica 33 (2024), §§1.1, 1.3 and 2.2, covers adjoints, symmetric steps and BCH order conditions. Childs, Ostrander and Su, [*Faster quantum simulation by randomization*](https://arxiv.org/abs/1805.08385), Theorem 1, analyzes independently sampled orders via powers of an averaged channel. Shao, Lu, Luo and Mondaini [average twists in real-time Hubbard spectroscopy](https://doi.org/10.1103/PhysRevB.100.041114) with twist-dependent preparations and a conductivity readout.
