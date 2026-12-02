# From linked clusters to two boundary fluxes

The starting point is Baoming Tang, Ehsan Khatami and Marcos Rigol, *A Short Introduction to Numerical Linked-Cluster Expansions*, **Comput. Phys. Commun. 184**, 557–564 (2013). Read §1.3 around Eqs. (5)–(7), §§2.4–2.6 on topology and subclusters, and the opening of §3 on generating infinite-lattice embeddings. [Open preprint, arXiv:1207.3366v1](https://arxiv.org/pdf/1207.3366v1) · [Published article](https://doi.org/10.1016/j.cpc.2012.10.008)

| In the linked-cluster guide | In this project |
|---|---|
| A cluster is embedded into a lattice of interacting sites. | A sequence of nested commutators visits a connected set rooted at the measured site. |
| Inclusion–exclusion gives disconnected clusters zero weight for an additive property. | A local Hamiltonian term commutes with the current observable when their supports are disjoint. This gives connectivity at each step. |
| Equivalent clusters share local information used to evaluate their contributions. | A proper interval of a ring lifts to the line, preserving the ordered operators, the site states and the marked readout. |
| Site or bond count labels the series order for a chosen cluster expansion. | Taylor order counts Hamiltonian insertions, including repeated uses of the same bond. A winding can therefore cost more insertions than the number of distinct bonds. |

The guide's equilibrium cluster weights teach the bookkeeping. For the real-time correspondence between periodic and infinite clusters, see [Wang, Foss-Feig and Hazzard](../references/RELATED_WORK.md#linked-clusters-and-real-time-finite-size-error).

## Locate the term that detects a ring

A one-site observable begins with support at its own site. The first commutator with the Hamiltonian can extend the support to a neighbor. A repeated commutator can extend either end of the resulting interval. Each term remembers the sequence of bonds it used, even if the final operator acts on fewer sites. An interval that leaves a ring bond unused can be copied to the line through the same marked site. The product preparation and the period-matched local Hamiltonian then give the same contribution on both geometries.

Now mark each forward hop on an oriented bond with $+1$ and each reverse hop with $-1$. Their sum is an integer current for that bond. At any site, a mismatch between incoming and outgoing current changes the local charge of the corresponding operator. A site state that is invariant under local charge rotations gives such an operator zero expectation. On the ring this forces the same integer $q$ on every bond. On the line, a constant current of finite support is zero.

A term with current $q$ on the ring acquires phase $e^{iq\phi}$ when the seam flux is $\phi$. Averaging the two seam signs multiplies the term by

```math
\frac{1+(-1)^q}{2}.
```

Odd winding disappears. A nonzero even winding needs at least two hops on every bond. A zero-winding term can also see the ring if its support uses every bond, but then every used bond needs a forward and a reverse hop. Both mechanisms first become possible at order $2L$. The [two-flux proof](../science/two-flux.md) makes the matching of lifted terms precise.

## Four-site example

Take a homogeneous hopping ring with amplitude $J$, and occupy only site 0 in each four-site cell of the initial state. Read out the occupation of site 0. The infinite chain has copies of the occupied site at $4m$ for all integers $m$. Through fourth order, a particle from another copy cannot change the observed *probability*, since each one-way four-hop arrival amplitude contributes a squared magnitude of order eight.

On the ring there are also clockwise and counterclockwise four-hop return amplitudes. Each has Taylor coefficient $J^4/4!$ up to its seam phase. They interfere with the zeroth-order return amplitude $1$, so the leading ring density bias is

```math
\frac{4\cos\phi}{4!}(Jt)^4 .
```

The phases $0$ and $\pi$ reverse this contribution. At order eight, the two-setting average can retain a winding-two contribution. The [sharpness proof](../science/optimality.md) uses two species and an independently prepared onsite pair in each cell to expose a stronger obstruction. Even after every nonzero winding is averaged away, the estimated double occupancy can retain finite-size bias from the zero harmonic.

## From a Hamiltonian to a three-round circuit

For the [digital odd-ring problem](../science/odd-ring-settings.md), read Sergio Blanes, Fernando Casas and Ander Murua, *Splitting methods for differential equations*, **Acta Numerica 33**, 1–161 (2024). Section 1.1 introduces Lie–Trotter and Strang formulas. Section 1.3 defines the adjoint method and uses it to construct symmetric compositions. Section 2.2 derives order conditions from the Baker–Campbell–Hausdorff (BCH) expansion. [Open preprint](https://arxiv.org/abs/2401.01722) · [Published article](https://doi.org/10.1017/S0962492923000077)

Write the logarithm of a consistent period as $hA+h^2B+O(h^3)$, where $A$ is the target hopping generator and $B$ is the adjacent-bond commutator sum. Reverse the pulse order while preserving the pulse fractions. The new period is the adjoint method $W(-h)^{-1}$, and its quadratic coefficient is $-B$. After $r=T/h$ periods, the occupation is sensitive to a perturbation of size $hB$ in the effective generator. The two orders give opposite first-order responses, so averaging their occupations at a fixed seam leaves $O(h^2)$ weak step bias. A symmetric composition instead cancels the quadratic coefficient inside each shot.

To compare the ring with the line, apply the same ordered pulses to each period of the line. The neutral terms lift as in the continuous problem. In pure hopping, a transition probability pairs two path amplitudes. An odd winding on an odd ring uses an odd total number of hopping insertions, which makes the cross coefficient imaginary when the seam is real. Its contribution to the probability vanishes for either schedule. At $+i$ and $-i$ the same winding contribution is real and reverses sign. The exact response rank tests track how that contribution also depends on the ordered pulses.

Compare [the deterministic pulse construction](https://github.com/GoGoKo699/Odd-Cycle-Trotter-Processing/blob/main/science/phased_rings.md) with [the fixed-output rank test](../verification/README.md). Count the commutator as two original hopping insertions when matching each weak-response coefficient to the winding expansion.

## Check your understanding

**Exercise 1.** A six-site ring contribution has current $q=1$. What is the minimum number of hops that could produce it, and what does the sign average do to it?

**Answer.** It needs at least six hops, one forward hop on each bond. Its phases in the two settings are $1$ and $-1$, so the two expectations cancel this contribution.

**Exercise 2.** A charge-neutral bond operation can extend the support across a bond while transferring zero charge. Which step in the argument for order $2L$ now requires a new proof?

**Answer.** A zero-current contribution could now use a bond without using a forward and reverse hop on it. The number of distinct bonds in its support no longer implies a cost of two hopping insertions per bond. The [scope and counterexamples](../science/scope.md) give an explicit consequence.

Continue with the [30-milestone map](MILESTONES.md), or follow the [model and results](../science/README.md) into the proof and exact checks. The [time and calibration bounds](../science/bounds.md) explain what changes at noninfinitesimal times and how the quadratic case admits a factorial error bound.
