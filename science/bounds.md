# Time, ring size, and seam calibration

Let $F_\infty(t)$ be the expectation of a one-site observable $O$ in the infinite chain. Let $F_L(t,\phi)$ be its expectation on a ring of $L\geq 3$ sites with seam flux $\phi$. The infinite Hamiltonian and site-product preparation repeat the ring data, and the preparation commutes with the number at every site. As in the cancellation theorem, each directed bond term transfers one unit of charge, all remaining terms act on individual sites and preserve local number, and $O$ preserves number. The sign-pair estimate has mean

```math
\overline F_L(t;\phi)=\tfrac12\big(F_L(t,\phi)+F_L(t,\phi+\pi)\big).
```

## Interacting chain

Let $J$ bound the sum of the norms of the two directed transfers on each bond, and set $x=J|t|$. Move the onsite terms into a unitary interaction picture. The dressed transfers retain their support and charge weight, and the dressed observable retains its norm and one-site support. The cancellation proof gives the absolutely convergent bound

**(1)**

```math
\left|\overline F_L(t;\phi)-F_\infty(t)\right|
\le 2\|O\|\sum_{p\ge L}
 \frac{(4x)^p}{p!}
 \frac{(2px)^p}{p!}e^{2px}.
```

Take a term of order $n$ in the ordered expansion in hopping insertions and let $p$ be its number of distinct edges. The union of supports is an interval until it spans the ring, so each first-introduction slot has at most two choices of boundary edge. On each edge, sum the two directions by their commutator norm bound $2J$. The $p$ first introductions occupy at most $\binom{n}{p}$ sets of slots. Every other slot has at most $p$ existing edges. The ordered integral has volume $|t|^n/n!$. The resulting bound in units of $\lVert O\rVert$ is

```math
 \frac{(4x)^p}{p!}\frac{(2px)^{n-p}}{(n-p)!}.
```

Dropping all winding constraints and summing gives the uniform majorant $\exp(4x e^{2x})$ for the full local expansion. This also justifies the infinite-chain series by taking the limit of finite interval expansions.

All word contributions with $p\lt L$ match under the rooted lift. A remaining nonzero infinite-chain word has zero net current on every bond and so $n\ge 2p$. In the ring, a remaining word uses all $p=L$ edges. Its surviving winding is even. Zero winding gives $n\ge 2p$, and a nonzero even winding requires at least two transfers in its direction on every edge. Summing over $n-p\ge p$ and using $\sum_{r\ge p} b^r/r!\le b^p e^b/p!$ gives (1).

For fixed $t$, put $C(x)=8e^2 x^2e^{2x}$. The elementary bound $p!\ge(p/e)^p$ yields, for $L\gt 0$ and $L\ge 2C(x)$,

**(2)**

```math
\left|\overline F_L(t;\phi)-F_\infty(t)\right|
\le 4\|O\| \left(\frac{C(x)}{L}\right)^L.
```

Equation (1) also gives the $|t|^{2L}$ order at every fixed ring size. Its constants are independent of the onsite strength. An interacting bound of order $(cJ|t|/L)^{2L}$ throughout a time window proportional to $L$ remains open here.

## Quadratic fermions

For a number-conserving quadratic chain with a finite number of fermion modes per site, let $J_{\rm sp}$ bound the operator norm of each forward one-particle hopping block. Arbitrary Hermitian one-particle onsite blocks are allowed. The site-product preparation may have non-Gaussian correlations among the modes within a site, provided that it commutes with local number. Write a local number-preserving operator as a linear combination of normal-ordered monomials. For a monomial $M$ with $m\ge 1$ creation and $m$ annihilation operators built from unit-norm one-particle vectors at the readout site, the sign pair gives

**(3)**

```math
\left|\overline F_L(t;\phi;M)-F_\infty(t;M)\right|
   \le 2 \sum_{n\ge 2L} \frac{(4mJ_{\rm sp}|t|)^n}{n!}.
```

For an arbitrary such observable, sum (3) with the absolute coefficients of its monomials. The coefficient sum depends only on the local operator and the onsite dimension. The identity term has zero bias. In particular, with $\xi=4mJ_{\rm sp}|t|\lt 2L+1$, (3) is at most

**(4)**

```math
\frac{2}{1-\xi/(2L+1)}\left(\frac{e\xi}{2L}\right)^{2L}.
```

Each evolved field remains linear. Its one-particle propagator on the twisted ring is the sum of its infinite-chain lifts, weighted by the phase of each seam traversal. This follows directly by lifting each term in the one-particle path expansion to the unique walk starting at the selected readout-site lift. A sitewise unitary interaction picture absorbs the onsite blocks. Each hopping path of length $n$ then has norm at most $(J_{\rm sp}|t|)^n/n!$, and there are at most $2^n$ choices of hops for a field. The same estimates apply to a creation field, with the complex-conjugate phase relative to an annihilation field. Conjugating all the phases merely changes the convention for the direction of a winding.

To compare the ring and infinite monomial, expand each field into its lifts and group the legs by their site residues modulo $L$. If no residue contains two distinct lifted sites, number invariance enforces equal creation and annihilation counts per occupied site. The total twist phase is then one. The expectation agrees between the two spaces since the site assignment is injective and the local product states match. Permuting fermion modes under this assignment preserves the canonical anticommutation relations, including the signs of the monomial. An unbalanced residue has zero expectation on both spaces.

For a remaining tuple, choose pairings of creators and annihilators within each residue. Some pair can be made to use distinct lifts. When an equal-lift pairing already exists, exchange the two partners of pairs at distinct lifts of a repeated residue. If the paired coordinates are $(y_i,z_i)$, each difference is a multiple of $L$ and the integer $w=\sum_i(y_i-z_i)/L$ is the winding in the product of phases. The sign pair projects onto even $w$. In the infinite contribution only balanced counts at each lift survive, so that $w=0$. At least one pair has a nonzero difference. Evenness therefore implies $\sum_i |y_i-z_i|\ge 2L$. All the fields start at the readout site, so the joint hopping paths must contain at least $2L$ hops. Each product expectation is at most the product of its field-vector norms by the canonical anticommutation relations. Summing the bounds over hopping counts for the $2m$ legs gives (3).

### Matching scale in a free example

Take a uniform spinless chain with hopping $J\gt 0$, $L$ divisible by four, and one occupied residue class $L/2$ in the initial Fock product state. Measure the occupation at site zero and use fluxes $0$ and $\pi$. Let $s=J|t|$. The image amplitude at distance $d\ge 0$ is $(-i)^d\mathrm J_d(2s)$ for positive times, with $\mathrm J_d$ the Bessel function of the first kind. This identity follows by Fourier transformation of the hopping dispersion $2J\cos k$.

The image distances are all congruent modulo four. For $0\lt s\le L/4$, the Bessel functions at all these distances are positive, as shown below. The sign pair leaves the cross products whose lifts differ by an even multiple of $L$; their phases agree, so all these cross products are nonnegative. The two ordered terms from the lifts $L/2$ and $-3L/2$ alone give

**(5)**

```math
\begin{split}
\overline F_L(t;0)-F_\infty(t)
&\ge 2\mathrm J_{L/2}(2s)\mathrm J_{3L/2}(2s) \\
&\ge \frac{2s^{2L}}{(L/2)!(3L/2)!}
 \exp\!\left[-2s^2\left(\frac1{L/2+1}+\frac1{3L/2+1}\right)\right].
\end{split}
```

For example, the last line is at least $2((2/3)e^{-1/6}s/L)^{2L}$ on this time window. Thus the $2L$ scale in (4) is attained up to constants inside the power for this family.

For the positivity and lower bound, set $G(z)=n!(2/z)^n\mathrm J_n(z)$, with $G(0)=1$, and $h(z)=\exp[-z^2/(2(n+1))]$. The Bessel equation gives $G''+(2n+1)G'/z+G=0$. On $0\lt z\le n+1$, the same differential operator on $h$ gives $((z/(n+1))^2-1)h\le 0$. While $G\gt 0$, the weighted Wronskian $z^{2n+1}(hG'-Gh')$ is nondecreasing from zero. Hence $G/h$ is nondecreasing from one and $G$ remains positive on the full interval with $G\ge h$. Set $z=2s$ for (5).

### Sharp propagation thresholds for homogeneous density

For one species with uniform real hopping $J\gt0$ and one-site density readout, the image expansion gives a sharper comparison at times proportional to $L$. Let $u=2J|t|$, and let $p_y\in[0,1]$ be the initial filling probability, periodic with period $L$. The ring density is a sum over residues of $p_y$ times the squared modulus of the corresponding periodized amplitude. The infinite density keeps only terms with the same lift. For the ordinary ring, two distinct interfering lifts of one residue are separated by at least $L$. For settings $0$ and $\pi$, their separation is at least $2L$ because only even winding differences survive.

Let $D$ be half the respective minimum separation, $L/2$ or $L$. At least one displacement in every cross term has magnitude at least $D$. With $B_n=\mathrm J_n(u)$, the bias is bounded by

```math
2\left(\sum_{|n|\ge D}|B_n|\right)\left(\sum_{n\in\mathbb Z}|B_n|\right).
```

If $u\le\theta D$ for fixed $0\lt\theta\lt1$, set $a=\mathrm{arcosh}(1/\theta)$. Shifting the coefficient contour of $\exp[(u/2)(z-z^{-1})]$ to radius $e^a$ gives $|B_n|\le\exp[-|n|a+u\sinh a]$. The tail is exponentially small in $D$ since $a-\theta\sinh a\gt0$. The rest of the second sum is $O(\sqrt D)$ by $\sum_n|B_n|^2=1$. The bias is thus exponentially small uniformly over periodic filling probabilities up to any fixed fraction of $L/(4J)$ for ordinary periodic boundaries, or $L/(2J)$ for the two-flux rule.

These time coefficients are sharp for uniform exponential suppression along even ring sizes. For the ordinary ring, fill only residue $L/2$ and evaluate at $u=L/2$. The two nearest lifts give $2\mathrm J_{L/2}(L/2)^2$, while all other cross terms are exponentially small. For the two-flux rule, fill only residue $0$ and evaluate at $u=L$. The pair of lifts at $-L$ and $L$ gives $2\mathrm J_L(L)^2$. All other surviving cross terms use a lift with magnitude at least $2L$ and are exponentially small. Both leading biases are $\Theta(L^{-2/3})$ by the Bessel turning-point asymptotic. [NIST DLMF, Eq. 10.19.8](https://dlmf.nist.gov/10.19.E8)

### Doublon bias at the ordinary front

The doubled density time window depends on the observable. Take two free species and place independently occupied up-down pairs of probability $p\in(0,1)$ in the residue $L/2$ for even $L$. At $u=L/2$, the two nearest image amplitudes equal $a=(-i)^{L/2}\mathrm J_{L/2}(L/2)$. All farther images are exponentially small. On the ring the leading amplitude is $a(1+e^{i\phi})$ up to an overall phase. For a probability measure on common fluxes, write $m_k=\mathbb E\cos(k\phi)$.

The leading single-species density bias is $2p m_1|a|^2$. Hence exponential density accuracy at the front forces $m_1$ to be exponentially small. The leading ring doublon coefficient multiplying $|a|^4$ is $p(6+8m_1+2m_2)$. The line coefficient is $2p+2p^2$, since its leading paths originate at two independently occupied pair sites. With $m_2\ge-1$, the remaining doublon bias is at least $2p(1-p)|a|^4$ up to exponentially small terms. For the equal $0$ and $\pi$ rule it is $2p(3-p)|a|^4$ up to the same type of remainder. Thus the density can remain exponentially accurate while the doublon error is already $\Theta(L^{-4/3})$ at $t=L/(4J)$. The common-flux probability rule cannot universally double the exponential time window across local observables.

## Imperfect seam settings

An unknown common offset preserves the cancellation since any antipodal pair works. If the actual separation is $\pi+\delta$, let $\eta=|\sin(\delta/2)|$. A winding $w$ receives the factor

```math
 e^{iw\phi}\frac{1+e^{iw(\pi+\delta)}}2.
```

Its magnitude is at most one in the even sector and at most $|w|\eta$ in the odd sector. The even-sector estimate (1) still holds. The new odd contribution is bounded by

**(6)**

```math
\|O\|\eta\frac{(4x)^L}{L!}e^{2Lx}(1+2x).
```

Indeed, any odd-winding word must use all $L$ edges, and a word of degree $n$ has $|w|\le n/L$. In the word count of (1), set $p=L$ and sum over all $n\ge L$, with the extra factor $n/L$. Up to degree $2L-1$ only windings $\pm1$ can leak. A differential phase error can therefore restore a bias of order $\eta |t|^L$. Couplings with nonzero unpaired flux contrast at order $L$ can realize this behavior for a suitable common offset.

A hopping error that changes the strength of the seam term is also a Hamiltonian perturbation. If it adds operators $E_0,E_1$ in the two respective settings, their mean contribution to the bias relative to the specified Hamiltonian is bounded by

**(7)**

```math
 |t|\|O\|\big(\|E_0\|+\|E_1\|\big).
```

This follows by applying the unitary Duhamel estimate $\lVert U_{H+E}(t)-U_H(t)\rVert\le |t|\lVert E\rVert$ to each setting. A strength error on an edge incident to the readout site can change the occupation at order $t^2$, since the return probability at short times depends on the squared outgoing hopping amplitudes. Exact antipodal phases protect the winding projection when the two runs realize the specified hopping strengths.
