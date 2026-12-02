# Project understanding map

The 30 milestones follow two phases. The **12 background milestones** develop the local model, periodic embeddings and current selection rules. The **18 research milestones** combine these ingredients into the two-setting estimator, its sharp common-flux obstruction and its error and scope conditions.

Use the [learning bridge](FINITE_SIZE_DYNAMICS_BRIDGE.md) alongside this map. It connects Tang, Khatami and Rigol's linked-cluster guide to the real-time proof. Its digital section uses Blanes, Casas and Murua to connect pulse order and weak bias to the same winding test.

## Background

### M01 Local lattice sites

**Question.** Which degrees of freedom live at one site?

**Understanding target.** Identify the local charge and the Hilbert space on which it acts.

**Earlier milestones.** First milestone.

**Connection.** Local site algebras define what a site state, onsite interaction and readout can access. [Model and results](../science/README.md)

### M02 Ring and periodic line

**Question.** What is copied when the ring is unfolded into a line?

**Understanding target.** Identify site $j$ on the ring with the infinite collection of sites congruent to $j$ modulo $L$.

**Earlier milestones.** [M01](#m01-local-lattice-sites).

**Connection.** Matching couplings and initial site states at these positions gives a definite thermodynamic target. [Model and results](../science/README.md)

### M03 Product preparation

**Question.** What is shared between different copies of one site type?

**Understanding target.** Recognize that equal single-site density operators on different cells specify independent local factors.

**Earlier milestones.** [M01](#m01-local-lattice-sites), [M02](#m02-ring-and-periodic-line).

**Connection.** With independent prepared factors, a local expression has the same value on any compatible embedded interval. [Model and results](../science/README.md)

### M04 Charge rotations

**Question.** How does a local phase rotation act on a hop?

**Understanding target.** Track the opposite charges acquired at its source and destination.

**Earlier milestones.** [M01](#m01-local-lattice-sites).

**Connection.** Independent site rotations separate a bond's transport from the zero local charge of an onsite term. [Learning bridge](FINITE_SIZE_DYNAMICS_BRIDGE.md)

### M05 Local readout

**Question.** What makes a density or onsite doublon observable charge neutral?

**Understanding target.** Explain why conjugation by a charge rotation at the observed site leaves its outcome probabilities invariant.

**Earlier milestones.** [M01](#m01-local-lattice-sites), [M03](#m03-product-preparation), [M04](#m04-charge-rotations).

**Connection.** The measured operator has zero starting charge for the expansion. [Model and results](../science/README.md)

### M06 Flux through a ring

**Question.** What does the seam phase describe?

**Understanding target.** Follow how rephasing sites moves the phase between bonds while preserving the total oriented phase on the ring.

**Earlier milestones.** [M02](#m02-ring-and-periodic-line), [M04](#m04-charge-rotations).

**Connection.** A phase set on one bond can change a history that closes around the ring. [Learning bridge](FINITE_SIZE_DYNAMICS_BRIDGE.md)

### M07 Time expansion

**Question.** How can a Hamiltonian insertion change an observable?

**Understanding target.** Relate the order of a Taylor coefficient to the number of Hamiltonian terms in its nested commutator.

**Earlier milestones.** [M01](#m01-local-lattice-sites), [M05](#m05-local-readout).

**Connection.** Time order counts repeated uses of an edge as separate insertions. [Two-flux proof](../science/two-flux.md)

For a pulse circuit, expand the ordered product and track the original hops inside a commutator. One adjacent-bond commutator contributes two hopping insertions. [Splitting bridge](FINITE_SIZE_DYNAMICS_BRIDGE.md#from-a-hamiltonian-to-a-three-round-circuit)

### M08 Connected support

**Question.** Why can an untouched remote bond contribute only after the support reaches it?

**Understanding target.** Use commutation at disjoint supports to explain why the history is rooted and connected.

**Earlier milestones.** [M02](#m02-ring-and-periodic-line), [M07](#m07-time-expansion).

**Connection.** The rooted history plays the role of a connected embedded cluster. [Connected cluster embeddings](FINITE_SIZE_DYNAMICS_BRIDGE.md)

### M09 Embedding the cluster

**Question.** When does a ring cluster have the same ordering of sites as a line interval?

**Understanding target.** Lift a rooted connected ring subgraph that omits a bond and map its ordered local operations to the line.

**Earlier milestones.** [M02](#m02-ring-and-periodic-line), [M03](#m03-product-preparation), [M08](#m08-connected-support).

**Connection.** Matching uses operator order and local data, in addition to graph topology. [Connected cluster embeddings](FINITE_SIZE_DYNAMICS_BRIDGE.md)

### M10 Local neutrality

**Question.** Why do some connected histories still have zero expectation?

**Understanding target.** Apply an independent phase at any site where the history changes local charge.

**Earlier milestones.** [M03](#m03-product-preparation), [M04](#m04-charge-rotations), [M05](#m05-local-readout), [M08](#m08-connected-support).

**Connection.** Spatial connectivity and nonzero expectation impose separate requirements. [Two-flux proof](../science/two-flux.md)

### M11 Divergence-free current

**Question.** How do surviving hop directions fit together?

**Understanding target.** Sum signed hops on each bond and use zero net charge change at every site.

**Earlier milestones.** [M04](#m04-charge-rotations), [M10](#m10-local-neutrality).

**Connection.** Current conservation makes the surviving bond current spatially constant on the ring. [Two-flux proof](../science/two-flux.md)

### M12 Where finite-size bias starts

**Question.** Which histories can distinguish the measured ring from the line?

**Understanding target.** Bring together rooted embeddings and transport to explain the roles of wrapping support on the ring and unembeddable support on the line.

**Earlier milestones.** [M02](#m02-ring-and-periodic-line), [M07](#m07-time-expansion), [M09](#m09-embedding-the-cluster), [M11](#m11-divergence-free-current).

**Connection.** This is the geometric baseline that a seam-flux control can refine. [Finite-size comparison](../references/RELATED_WORK.md#linked-clusters-and-real-time-finite-size-error)

## Research

### M13 Winding number

**Question.** What labels the phase acquired by a surviving history?

**Understanding target.** Read the common ring current $q$ from any bond and associate it with a seam phase.

**Earlier milestones.** [M06](#m06-flux-through-a-ring), [M11](#m11-divergence-free-current), [M12](#m12-where-finite-size-bias-starts).

**Connection.** The coefficient of each flux harmonic is a sum over histories with that current. [Two-flux proof](../science/two-flux.md)

### M14 Ordinary periodic error

**Question.** Can the shortest ring history affect a local density?

**Understanding target.** Explain the interference between a four-hop return and the direct return in the four-site example.

**Earlier milestones.** [M07](#m07-time-expansion), [M12](#m12-where-finite-size-bias-starts), [M13](#m13-winding-number).

**Connection.** The first possible error at order $L$ is realized by some untwisted inputs. [Learning bridge](FINITE_SIZE_DYNAMICS_BRIDGE.md)

### M15 Two static flux settings

**Question.** How can a sign choice suppress the shortest ring winding?

**Understanding target.** Evaluate the average of the two phases when the winding is odd or even.

**Earlier milestones.** [M06](#m06-flux-through-a-ring), [M13](#m13-winding-number), [M14](#m14-ordinary-periodic-error).

**Connection.** A symmetric two-setting mixture projects onto the even winding harmonics. [Two-flux proof](../science/two-flux.md)

### M16 Even nonzero winding

**Question.** What time-expansion order is needed for a surviving charged winding?

**Understanding target.** Count at least two hops per bond when the winding is nonzero and even.

**Earlier milestones.** [M11](#m11-divergence-free-current), [M13](#m13-winding-number), [M15](#m15-two-static-flux-settings).

**Connection.** A nonzero ring current surviving the mixture needs at least $2L$ insertions. [Two-flux proof](../science/two-flux.md)

### M17 Zero-winding support

**Question.** Can a history with zero current still see the finite ring?

**Understanding target.** Explain how each used hopping bond can carry both directions while their total is zero.

**Earlier milestones.** [M09](#m09-embedding-the-cluster), [M11](#m11-divergence-free-current), [M15](#m15-two-static-flux-settings).

**Connection.** A neutral history can span the ring even though its phase is unchanged by the mixture. [Two-flux proof](../science/two-flux.md)

### M18 Termwise matching

**Question.** Why do all surviving contributions below order $2L$ match?

**Understanding target.** Pair every admissible ring history with its rooted line lift, and project each surviving line history back.

**Earlier milestones.** [M09](#m09-embedding-the-cluster), [M10](#m10-local-neutrality), [M16](#m16-even-nonzero-winding), [M17](#m17-zero-winding-support).

**Connection.** The paired histories provide the equality of Taylor coefficients. [Two-flux proof](../science/two-flux.md)

### M19 One-shot protocol

**Question.** Which operations are consumed for one estimate?

**Understanding target.** Describe preparing the shared product state, drawing a seam sign, evolving the ring, and reading one site.

**Earlier milestones.** [M05](#m05-local-readout), [M06](#m06-flux-through-a-ring), [M15](#m15-two-static-flux-settings), [M18](#m18-termwise-matching).

**Connection.** Sampling an equal mixture estimates the averaged expectation using the same bounded outcome range. [Model and results](../science/README.md)

### M20 Sampling and bias

**Question.** What can more repetitions improve at fixed ring size and evolution time?

**Understanding target.** Separate statistical fluctuations around the mixed-flux expectation from its deterministic discrepancy with the infinite-chain value.

**Earlier milestones.** [M15](#m15-two-static-flux-settings), [M19](#m19-one-shot-protocol).

**Connection.** Increasing the shot count tightens sampling error. Changing the two-flux model or time window controls the finite-size bias. [Model and results](../science/README.md)

For the digital protocol, also compare $O(h^2)$ weak step bias, the number $T/h$ of periods in each shot, and the number of calibrated phase/order settings. [Digital odd-ring result](../science/odd-ring-settings.md)

### M21 Why one setting can fail

**Question.** Can tuning a single static angle cancel every leading term?

**Understanding target.** Track how distinct early Taylor orders can carry cosine and sine of the same flux.

**Earlier milestones.** [M13](#m13-winding-number), [M14](#m14-ordinary-periodic-error), [M15](#m15-two-static-flux-settings).

**Connection.** A single fixed angle cannot set both trigonometric factors to zero. [Sharpness proof](../science/optimality.md)

### M22 Periodic images

**Question.** How do a ring and a line combine contributions from copied sites?

**Understanding target.** Identify when multiple path amplitudes end in the same ring mode and when distinct input sites on the line contribute separate probabilities.

**Earlier milestones.** [M02](#m02-ring-and-periodic-line), [M03](#m03-product-preparation), [M14](#m14-ordinary-periodic-error).

**Connection.** The difference matters for comparing one-body density with local pair density. [Sharpness proof](../science/optimality.md)

### M23 One-body moment constraints

**Question.** What must a common twist average achieve to remove the early density bias?

**Understanding target.** Relate the density coefficients at orders $L$ and $2L$ to the first two cosine moments of the twist distribution.

**Earlier milestones.** [M15](#m15-two-static-flux-settings), [M21](#m21-why-one-setting-can-fail), [M22](#m22-periodic-images).

**Connection.** A successful density average fixes conditions that the same double-occupancy estimate inherits. [Sharpness proof](../science/optimality.md)

### M24 Independent pairs on the line

**Question.** How does a site-product preparation create pair correlations?

**Understanding target.** Distinguish two species drawn from the same initial pair from draws from independent prepared cells.

**Earlier milestones.** [M03](#m03-product-preparation), [M22](#m22-periodic-images), [M23](#m23-one-body-moment-constraints).

**Connection.** Same-cell and different-cell products have different coefficients in the local doublon probability. [Sharpness proof](../science/optimality.md)

### M25 Sharp common-flux limit

**Question.** Why can all nonzero winding vanish while a residual remains?

**Understanding target.** Explain how the zero harmonic survives every normalized common-flux average and how the pair witness exposes it.

**Earlier milestones.** [M17](#m17-zero-winding-support), [M23](#m23-one-body-moment-constraints), [M24](#m24-independent-pairs-on-the-line).

**Connection.** The witness bounds the protected order of one fixed flux rule used for both observables. [Sharpness proof](../science/optimality.md)

### M26 Bounds away from zero

**Question.** When does coefficient matching yield a quantitative error bound?

**Understanding target.** Explain why the bound requires a count as well as a minimum length, and how independent one-particle paths give a stronger factorial estimate for quadratic chains.

**Earlier milestones.** [M07](#m07-time-expansion), [M08](#m08-connected-support), [M18](#m18-termwise-matching).

**Connection.** The shared $2L$ order comes from geometry and charge. The quadratic field expansion controls its coefficient more strongly than the interacting cluster count. [Finite-time and calibration bounds](../science/bounds.md)

### M27 Phase setting accuracy

**Question.** Why do relative phase errors matter to the estimator?

**Understanding target.** Track the first winding under a common flux offset and then under a departure from antipodal spacing.

**Earlier milestones.** [M06](#m06-flux-through-a-ring), [M15](#m15-two-static-flux-settings), [M26](#m26-bounds-away-from-zero).

**Connection.** The protected Taylor order depends on a calibrated difference between the two phases. [Finite-time and calibration bounds](../science/bounds.md)

### M28 Neutral intersite interaction

**Question.** Which charge-neutral operations can shorten the first unmatched history?

**Understanding target.** Explain how a density interaction can visit a neighboring site without transferring a unit of charge.

**Earlier milestones.** [M08](#m08-connected-support), [M10](#m10-local-neutrality), [M17](#m17-zero-winding-support).

**Connection.** Support growth can occur without the paired hops that enforce the $2L$ order. [Scope and counterexamples](../science/scope.md)

### M29 Reproduce and challenge

**Question.** What does a larger periodic-cover calculation check?

**Understanding target.** Identify the Taylor coefficients compared in exact arithmetic and explain why the cover is a legitimate finite check at those orders.

**Earlier milestones.** [M18](#m18-termwise-matching), [M25](#m25-sharp-common-flux-limit), [M28](#m28-neutral-intersite-interaction).

**Connection.** Finite examples test the predictions and model boundaries. The lifting argument supplies the general statement. [Exact verification](../verification/README.md)

Reproduce the fixed-output neutral and winding ranks for five, seven and nine sites. Compare the two imaginary seams with the real-seam calculation, where the winding rows vanish. [Exact rank check](../verification/check_odd_ring_settings.py)

### M30 Assess the finite-ring estimate

**Question.** When is the two-setting method scientifically useful?

**Understanding target.** Join preparation, local charge, geometry, bias order, seam accuracy, and shot sampling to decide what accuracy is warranted in a specified time regime.

**Earlier milestones.** [M19](#m19-one-shot-protocol), [M20](#m20-sampling-and-bias), [M25](#m25-sharp-common-flux-limit), [M26](#m26-bounds-away-from-zero), [M27](#m27-phase-setting-accuracy), [M28](#m28-neutral-intersite-interaction), [M29](#m29-reproduce-and-challenge).

**Connection.** The estimate combines resource and error claims only within the measured model and the proved time range. [Model and results](../science/README.md)

For pure odd-ring hopping, explain how winding parity allows a single real seam with two pulse orders. Compare its three recurring rounds with the deterministic four-round formula and identify when the step bias and the ring-to-line bias enter. [Digital odd-ring result](../science/odd-ring-settings.md) · [Odd-Cycle-Trotter-Processing](https://github.com/GoGoKo699/Odd-Cycle-Trotter-Processing)
