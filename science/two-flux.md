# Cancellation by winding parity

**Theorem.** In the [ring and line model](README.md), every Taylor coefficient of $F_\pm(t)$ of degree less than $2L$ equals the corresponding coefficient of $F_\infty(t)$. The same result holds for any antipodal pair $\phi_0$ and $\phi_0+\pi$ with equal weights. An ordinary ring agrees at every degree less than $L$.

## Local charge gives a discrete current

For each degree, expand the repeated commutator of the Hamiltonian with $O$ into words of individual operators. The commutator of two operators with definite local charge weights has the sum of their weights. In a nonzero-expectation word, independent local phase rotations of the product state therefore force the net charge weight to vanish separately at each site.

Let $j_x$ be the number of $T_x$ terms minus the number of $T_x^\dagger$ terms in such a word. Onsite terms and the initial observable have zero local weight. Charge balance at site $x$ gives $j_{x-1}=j_x$. Thus the ring current has one integer value $q$ on every bond. The word carries seam factor $e^{i q\phi}$. The finitely supported current of a line word must be zero on every bond.

An antipodal pair annihilates odd $q$. A nonzero even $q$ requires at least $2L$ hop terms. The same count in an ordinary ring gives at least $L$ hop terms for nonzero $q$.

## Lift the neutral terms

The historical support of a nonzero nested commutator is connected and contains site $0$: in the order from the innermost commutator out, an operation disjoint from the support accumulated so far commutes with it. The same statement holds for the even CAR operators.

At $q=0$, each distinct hopping edge occurs in both orientations. Below degree $2L$ the word therefore uses at most $L-1$ distinct edges. The connected support is a path, and rooting it at $0$ gives a unique lift to the line. The lift is injective on its vertices. It preserves the operator algebra, Hamiltonian terms, period-matched product expectations, and all commutator factors. The seam factor is one. Conversely, every line word that survives below degree $2L$ has at most $L-1$ distinct edges and projects injectively. The two sets of terms agree, proving the claim.

The proof also works directly in a Dyson expansion in the number of hopping insertions. Move the onsite Hamiltonian into the interaction picture, where every dressed hop has the same local support and charge weight. The root observable becomes a one-site charge-invariant operator for each fixed evolution time. Words with fewer than $2L$ hopping insertions still cancel even before expanding the ordered integrals at small time.

## Operational interpretation

An average over independent signs on all the bonds gives the same expectation as the two-setting protocol. A local phase rotation moves all the signs to the seam, where only their product remains. The product preparation and readout are invariant under this rotation. For any surviving word, every bond then has even insertion parity. The apparatus needs only one configurable bond.

[Optimality](optimality.md) separates the odd-winding terms removed by the protocol from neutral terms that can remain at degree $2L$. [Bounds](bounds.md) turns the selection rule into quantitative error estimates.
