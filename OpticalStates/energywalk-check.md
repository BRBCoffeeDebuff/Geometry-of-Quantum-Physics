# Every emitted pulse stays in the record

[Reader](energywalk.md) · [Proof](energywalk-proof.md) · [Literature and protocol](energywalk-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B energywalk.py
OPENBLAS_NUM_THREADS=1 python3 -B energywalk_plot.py
~~~

Requires the [53P integer amplitudes](gateclock-target.csv). [Length and capacity sweep](energywalk-data.csv) uses ordinary convolution of paths that have already exited beside a separate surviving walk. Reentry is counted unconditionally. Matrix powering supplies a distinct check, with exact integer counts through 256 pulses. [Sector table](energywalk-sectors.csv) gives endpoint masses for the two competing optima. In the four-step, 64-slot case the same fixed interaction achieves the whole-list optimum but its collective distance is .20727 versus .19050 with a length-specific program.

For that fixed interaction $L$ is the row-normalized transition matrix. The common-path amplitude overlap by final sum is the initial row of the $m$th power of the entrywise square root of $K L$ with the product also taken entrywise. If these overlaps are $u_k$ and the physical endpoint law is $R_k$, the squared fidelity is $(\sum u_k)^2$ and the sector trace norms are $\sqrt{(a_k+b_k+R_k)^2-4u_k^2}$. Numerical cancellation near zero can affect those last digits. Use the proof for exact limiting cases.

[Independent small tests](energywalk-small.csv) build isometries and the whole outgoing amplitude tensor, trace the store and diagonalize directly. At each tone a known internal direction can be compressed to one basis vector without changing any overlaps. The tests include drift, skipped frequencies, a zero coupling, nearest neighbors and the held-out asymmetric case of three steps below and seven above. Maximum error is below $2\times10^{-15}$. These are deterministic checks. There is no counting uncertainty in the computed path law.

### A single predeclared comparison

Use the 64-pulse four-step case. Sort **every** outgoing pulse by frequency regardless of path. Record a one for any first exit by slot 64 and zero otherwise. Count every train. Independently verify carrier preparation, spacing, isolated initial drive energy and limits, absence of a second energy path, time ordering, detector recovery, saturation, dark counts, efficiency and source impurities. Bound the combined chance of a wrong train score by .01, including incomplete records. For example, if all this error came from individual slots, a union bound requires less than .00015625 per slot. Otherwise allow for the missing trains on the adverse side of the test. Do not drop them.

The ideal tone law predicts .121598 and the closed finite drive zero. Freeze threshold .061 and 920 independent reinitialized trains. One-sided errors are below .01 by Hoeffding with minimum margin .05059 after that allowance. A larger measured score challenges the closed-store premise. A smaller one challenges the unbounded common-phase source under the specified spectrum. An ordinary random walk reproduces this particular record, and quantum mechanics supplies both device models. This comparison alone cannot test quantization, coherence or a departure from quantum physics.
