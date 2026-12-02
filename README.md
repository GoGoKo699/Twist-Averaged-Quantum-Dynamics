# Twist-Averaged Quantum Dynamics

**Can a small quantum simulator reproduce bulk dynamics by changing just one bond?** On a ring with $L$ sites, run the same local quench with seam hopping phases $0$ and $\pi$ and give the two settings equal weight. The result reproduces the infinite-chain Taylor coefficients of a one-site observable through order $2L-1$. Ordinary periodic evolution can first disagree at order $L$.

The protocol uses a product preparation of period $L$, locally charge-invariant input and readout, bounded onsite interactions, and nearest-neighbor hops that transfer one unit of charge. It uses the same ring and the same evolution duration in both settings. Draw a fair sign independently for each fresh preparation and average the bounded local readouts.

| Result | Guarantee |
| --- | --- |
| [Two-flux cancellation](science/two-flux.md) | Local charge invariance turns the phase into a winding filter. The doubled order holds in interacting chains with onsite interactions. |
| [Optimality](science/optimality.md) | One static setting can fail, and even an arbitrary static common-flux average can retain a bias at order $2L$. |
| [Time and calibration](science/bounds.md) | Interacting-chain and seam-error bounds, a factorial tail for quadratic fermions, and a sharp doubling of the exponential-bias time threshold for uniform free-chain density. |
| [Scope of the mechanism](science/scope.md) | Charge-neutral terms on bonds can reduce the protected order. |

Start with the [model and scientific account](science/README.md). The [related-work comparison](references/RELATED_WORK.md) explains how the result builds on finite-size bounds and earlier use of twist averaging in real-time Hubbard simulations.

## Learn and verify

The [linked-cluster bridge](learning/FINITE_SIZE_DYNAMICS_BRIDGE.md) uses Tang, Khatami and Rigol's *A Short Introduction to Numerical Linked-Cluster Expansions* to connect cluster embeddings to the real-time proof. The [30-milestone map](learning/MILESTONES.md) gives a route through the prerequisites, theorem and limitations. The [reading guide](llms.txt) locates the authoritative statements and proofs.

Run the [exact checks](verification/README.md) from the repository root with Python 3.

~~~bash
python3 verification/run_all.py
~~~

The checks cover interacting Hubbard rings, a bond-interaction counterexample, and the density and doublon coefficients in the free obstruction. The analytic proofs establish the general results.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
