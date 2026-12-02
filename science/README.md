# Model and results

A locally measured quench on a finite ring can pick up processes that wind around the ring or identify different sites of the infinite chain. We ask how much of that finite-size bias can be removed while using the same number of sites, the same evolution time, and a fixed set of forward Hamiltonian settings.

## Model

Take a ring of $L\geq3$ sites with a distinguished site $0$, and compare it with the integer line rooted at $0$. Extend the ring coefficients and preparation with period $L$ to the line. Each site has a bounded local charge $N_x$ and a finite local Hilbert space. The proof applies to tensor-product systems and to even local operators in the CAR algebra of a finite number of fermion modes per site. A site-product preparation means a product of locally even site states in the fermion case.

The Hamiltonian is a sum of onsite terms $h_x$ and nearest-neighbor directed transfer terms $T_x$ and $T_x^\dagger$. Fix the convention that $T_x$ transfers one unit of charge from $x$ to $x+1$:

```math
[N_x,T_x]=-T_x,\qquad [N_{x+1},T_x]=T_x.
```

Each $h_x$ commutes with $N_x$. On the ring, replace $T_{L-1}$ by $e^{i\phi}T_{L-1}$ and its adjoint by $e^{-i\phi}T_{L-1}^\dagger$. The line has no added phase. Hopping magnitudes and onsite terms are identical across all ring settings. Let $J$ bound $\lVert T_x\rVert+\lVert T_x^\dagger\rVert$ uniformly. The bounded one-site observable $O$ and the initial site states commute with the corresponding local charges. The observable can be a density, a doublon projector, or a spin component within a charge sector.

Use $F_L(t,\phi)$ for the expectation after forward evolution on the ring and $F_\infty(t)$ for the expectation on the line. The estimator has population mean

```math
F_{\pm}(t)=\tfrac12\bigl[F_L(t,0)+F_L(t,\pi)\bigr].
```

Every shot draws one of the two phases, prepares the same site-product input, evolves for $t$, and measures $O$ at site $0$. The randomization preserves the spectral range of the per-shot readout. For range width $R$, the usual Hoeffding bound gives additive sampling error $\epsilon$ with probability at least $1-\delta$ using at most $\lceil R^2\log(2/\delta)/(2\epsilon^2)\rceil$ shots. The statistical error adds to the finite-size bias. State preparation, phase selection, forward evolution and local detection are required each shot. Digital compilation errors and platform-dependent configuration costs enter separately.

## Results and proof routes

- The [cancellation theorem](two-flux.md) gives $F_\pm(t)-F_\infty(t)=O(t^{2L})$ for fixed $L$ and permits arbitrarily strong bounded onsite interactions.
- The [optimality proof](optimality.md) gives an ordinary-periodic witness at order $L$ and an obstruction at order $2L$ for arbitrary common-flux averages that must reproduce both density and doublon dynamics. A separate model shows why a single time-independent setting cannot always attain order $2L$.
- The [time and calibration bounds](bounds.md) distinguish the interacting short-time theorem, a stronger factorial bound in the quadratic fermion case, and controlled seam-setting errors.
- The [scope examples](scope.md) explain how neutral interactions supported on bonds change the linked-cluster argument.
- The [digital odd-ring result](odd-ring-settings.md) treats homogeneous hopping and site occupation, with a pulse schedule and seam held for each shot. The period-matched line repeats the same pulse order and fractions. The proof combines winding parity with the weak response to the leading splitting error. [Odd-Cycle-Trotter-Processing](https://github.com/GoGoKo699/Odd-Cycle-Trotter-Processing) gives the companion round and repetition comparison.

The target is the expectation after infinite-system evolution from the prescribed site product, including its full periodic pattern. A phase-dependent initial state, a charge-changing readout, or a Hamiltonian with additional support changes the problem. A ballistic estimate for the full interacting class remains open.
