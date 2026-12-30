# Rejected columns, separate slots and bunched arrivals

[Reader](howmany.md) · [Proof](howmany-proof.md) · [Literature and protocol](howmany-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B howmany.py
OPENBLAS_NUM_THREADS=1 python3 -B howmany_plot.py
~~~

[Fock ranks](howmany-ranks.csv) · [Addressable copies](howmany-slots.csv) · [Fixed receiver](howmany-data.csv)

For two through seven axes use angles $j\pi/m$ and a perturbed set adding $0.11\sin(2j\pi/m+0.25)$. Build normalized occupation amplitudes with multinomial coefficients. Enumerate every possible answer list. Below the predicted threshold its wrong inputs span the entire input span to rank tolerance $10^{-8}$, leaving no allowed measurement vector with nonzero probability. The duplicate control at $0,\pi/2,\pi$ breaks the naive count of three. At threshold having a null space by itself does not prove a complete measurement exists.

Form the actual product of the group readouts and compare its Gram matrix with the input overlaps raised to power $k$. The first version omitted the unused orthogonal mode for an odd real singleton. It preserved the two relevant outcomes but failed the full Gram check for other inputs. Adding the third outcome restores normalization. The largest discrepancy for the completed measurements is below $2.5\times10^{-15}$, within $10^{-9}$. The score uses the overlap of the two output distributions for each binary question. Early disclosure permits a perfect binary projection for any $k\ge1$.

For a fixed network use the equally spaced maximal sign sums from [50Y](allaxes-proof.md). Compute the complete multinomial likelihoods for 1–6 photons and 2–5 lines. At three real lines and two photons the unrestricted error is zero. This fixed network gives 2.8595% error and **all** passive networks of the specified type must give at least 0.16354%. For three phase lines and two photons this network gives 11.1111%, above the universal lower bound 5.5556%. No optimality of this example network for larger counts is presumed.

An ideal photon-number source and separate time slots are distinct resources. In particular, splitting a pulse randomly and keeping only one photon per slot would introduce discarded events. All measurements here are mathematical constructions.
