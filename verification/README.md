# Exact verification

From the repository root, run the standard-library Python suite.

~~~bash
python3 verification/run_all.py
~~~

The calculation is deterministic. It expands matrix powers in a fixed-species Fock basis and uses integer derivatives or rational Taylor coefficients.

| Check | Expected result |
| --- | --- |
| Spinful Hubbard, $U=2$, $L=4,5,6$ | First ordinary-periodic differences at degrees $4,6,6$ and first two-flux differences at $8,10,12$, for both density and doublon. |
| Spinless density interaction, $V=2$, $L=4$ | The first error moves from degree $4$ to degree $6$ with phase averaging, earlier than $2L$. |
| Correlated density caps, $L=3$ through $7$ | The exact mixed endpoint coefficient first appears at degree $2L-2$ and agrees with the analytic expression. |
| Free image series, $L=4,6,8$ | Exact density harmonics at orders $L$ and $2L$, and the neutral doublon coefficient for two distinct input probabilities. |

The reference for ring matrix-power tests is a periodic cover of $3L$ sites with the initial pattern repeated three times. At the tested orders, every connected word on that cover has spatial extent smaller than $3L$, so its coefficient equals the infinite-line value. The check for the caps compares four exact open-path return series to isolate the mixed potential term. The free image check expands lattice-walk counts and independently implements the line's independent Bernoulli occupations. It computes the relevant harmonics directly in the series.

The checks test specific coefficients and parameter choices. The [selection and lifting proof](../science/two-flux.md), [obstruction](../science/optimality.md) and [bounds](../science/bounds.md) establish the general claims.
