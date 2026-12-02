# Charge-neutral bond interactions

The two-flux argument distinguishes charge-neutral terms supported at a single site from charge-neutral terms that couple two sites. A two-site term can expand the support of a commutator without carrying a current. This changes the first order at which a history can cover the ring.

## A bond-dependent order bound

Keep the initial state, readout, and unit-charge hopping of the [two-flux theorem](two-flux.md). In addition, allow a bounded term on edge $e$ that commutes with the charge on each of its endpoints. Such a term carries no seam phase. Number the period edges $e=0,\ldots,L-1$ and set

```math
c_e=\begin{cases}
1 & \text{if a locally charge-neutral bond term is present},\\
2 & \text{if the bond has only unit-charge hopping},\\
+\infty & \text{if the bond is absent}.
\end{cases}
\qquad C=\sum_e c_e.
```

The equal average of fluxes 0 and $\pi$ agrees with the line at every Taylor order $k\lt C$. An absent bond cuts both geometries into the same finite components in a neighborhood of the readout. In that case the agreement holds at all times.

To prove the finite bound, expand in nested commutators, giving each bond insertion its signed current. Neutral insertions contribute zero. Local charge invariance again requires zero current divergence. Every surviving nonzero current on the ring is constant, and the two-flux average leaves only even currents. A surviving nonzero even current uses at least $2L$ hopping slots. When the current is zero, each used edge has at least one neutral insertion or a pair of oppositely oriented hopping insertions. A nonzero nested commutator grows a connected interval from the readout, up to possible ring closure. Every unmatched history must use every ring edge or, on the line, every edge residue of the period. Its minimum slot count is therefore $C$. Onsite terms do not change this count.

## Neutral spin couplings attain order $L$

At each site let $X_j,Y_j,Z_j$ be Pauli operators acting on a spin that commutes with the site's charge. For example, append the neutral spin to a charge qubit and leave the latter fixed. Set $H=\sum_j X_jZ_{j+1}$ and measure $O=Z_0$. Prepare site 0 modulo $L$ with Bloch components $\langle Y\rangle=\langle Z\rangle=1/\sqrt{2}$ and all other sites in the $+1$ eigenstate of $Y$. These preparations all have $\langle X\rangle=0$.

At order $L$, any unmatched history uses each edge once. The first commutator must use the edge to the right of 0. On the line a history that expands to the left leaves an $X$ at the leftmost site, so its expectation vanishes. The one history that always expands to the right gives

```math
(-2i)^L Y_0Y_1\cdots Y_{L-1}Z_L.
```

On the ring the final edge always joins the two ends of the previously used interval. The incoming edge operator anticommutes with the Pauli string at each end, so the full commutator vanishes. Including the Heisenberg factor $i^L/L!$ gives

```math
\langle Z_0(t)\rangle_{\mathrm{ring}}-\langle Z_0(t)\rangle_{\mathbb Z}
=-\frac{2^{L-1}}{L!}t^L+O(t^{L+1}).
```

The spin couplings carry no current. The coefficient is therefore unchanged by any normalized common-flux average.

### Attainment with both bond types

The same spin construction attains the order $C$ for every specified pattern of neutral bonds and hopping-only bonds, provided that no bond is absent. At a hopping-only bond introduce a separate transfer register, consisting of one charge qubit at each endpoint, unused by every other bond. On the one-excitation subspace of the pair use Pauli operators $X_e^{\mathrm{tr}},Y_e^{\mathrm{tr}},Z_e^{\mathrm{tr}}$, in the ordered basis $|10\rangle,|01\rangle$. Extend $X_e^{\mathrm{tr}}$ and $Y_e^{\mathrm{tr}}$ by zero on the other charge sectors. Both operators are sums of unit-charge transfers. Let $P_e=X_jZ_{j+1}$ on the neutral spins and use the terms

```math
H_e=\begin{cases}
\kappa_e P_e & \text{on a neutral bond},\\
J_e X_e^{\mathrm{tr}}+\kappa_e Y_e^{\mathrm{tr}}P_e & \text{on a hopping-only bond}.
\end{cases}
```

Initialize each transfer pair in $|10\rangle$. This remains a product preparation over physical sites. Use the same spin state and readout as above. In the interaction picture of $\sum_e J_e X_e^{\mathrm{tr}}$, the transfer register on a hopping-only bond contributes the factor

```math
\left\langle e^{isJ_eX_e^{\mathrm{tr}}}Y_e^{\mathrm{tr}}e^{-isJ_eX_e^{\mathrm{tr}}}\right\rangle
=-\sin(2J_es).
```

To check attainment it suffices to track the coefficient of $\prod_e\kappa_e$. At this degree there is one interaction-picture insertion of each edge residue. The transfer registers commute and their expectations factor, leaving precisely the spin commutators of the all-neutral example with time-dependent scalar factors. The all-right line history survives and the ring histories vanish. Each hopping-only bond supplies one extra power of its insertion time through $-\sin(2J_es)=-2J_es+O(s^3)$. Integrating over the ordered time simplex gives a nonzero coefficient at order $L$ plus the number of hopping-only bonds, which is $C$. The coefficient is a polynomial in the $\kappa_e$, so some choice of these couplings realizes the claimed order. A seam phase can be removed by a local gauge rotation of the dedicated transfer register, which leaves its state and the readout invariant.

## Diagonal density interactions

An ordinary density term is more restrictive. If a bond term is a function of the two endpoint charges, it commutes with every operator of zero charge grade at both endpoints. Call a bond in a commutator history *without hopping* if all its insertions are density terms. At a vertex shared by two such bonds, the charge grade remains zero throughout the history. Therefore a history on the line cannot use two consecutive bonds without hopping. The first of those bonds could introduce their shared vertex, but the next would then commute with the operator at that vertex and at the new site. Starting at their shared vertex also gives a zero commutator, even after onsite insertions.

On the ring, an adjacent pair of bonds without hopping can appear only when one of them is the final distinct bond, which closes the interval. Both neighbors of this closing bond cannot be without hopping, since that would leave both of its endpoints at zero grade. Thus an unmatched history uses at most $\lceil L/2\rceil$ ring bonds without hopping. An unmatched line history using $m\ge L$ bonds uses at most $\lceil m/2\rceil$ without hopping. Counting two slots per used hopping bond at zero current proves agreement for $k\lt \lfloor3L/2\rfloor$ for this class, in addition to the bound $k\lt C$. This count is a guarantee for the density class. The example below demonstrates a failure at a separate explicit order.

### A density example from correlated endpoint shifts

Use a cell with $L$ sites with a frozen charge on site 0, occupied with probability $p\in(0,1)$. The other sites, numbered $1,\ldots,L-1$, form an open path with hopping amplitude $J$. Prepare one particle at site 1 and leave the rest of the path empty. Introduce the two density couplings

```math
V_\ell n_0n_1+V_r n_{L-1}n_L.
```

The charge on site $L$ is that of the next cell. On the ring the same frozen variable shifts both path endpoints. On the line two independent frozen variables give the shifts. Thus, conditional on the frozen charges, the observed density at site 1 is the return probability of one particle on a path with endpoint potentials $x$ and $y$. The two geometries have identical marginals for $x$ and $y$, but $\mathbb E_{\mathrm{ring}}[xy]-\mathbb E_{\mathbb Z}[xy]=V_\ell V_r p(1-p)$.

Write $d=L-2$ for the distance between the path endpoints and $A(t)=\langle1|e^{-itH}|1\rangle$. A returning walk with one $y$ insertion takes at least $2d+1$ Hamiltonian factors, with unique shortest walk having coefficient $J^{2d}y$. A walk also inserting $x$ needs $2d+2$ factors. The $x$ insertion can go at either end of the returning walk, yielding $2J^{2d}xy$. In $|A(t)|^2$, the mixed term at order $2d+2$ receives contributions from this walk against the constant amplitude and from the $x$ term of order 1 against the $y$ term of order $2d+1$. Together they give

```math
[xy t^{2d+2}]\,|A(t)|^2
=\frac{4d(-1)^dJ^{2d}}{(2d+2)!}.
```

All lower-order terms depend on at most one endpoint potential. The first difference between the ring and the line is

```math
\langle n_1(t)\rangle_{\mathrm{ring}}-\langle n_1(t)\rangle_{\mathbb Z}
=\frac{4d(-1)^dJ^{2d}V_\ell V_r p(1-p)}{(2d+2)!}\,t^{2L-2}+O(t^{2L}).
```

The hopping path is open and has no flux dependence. The effect measures the covariance of the two endpoint shifts. Static flux averaging preserves it.
