# 59Z · Separate equal means by measuring one receipt

[Reader](paidclock.md) · [Proof](paidclock-proof.md) · [Literature and protocol](paidclock-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B paidclock.py
OPENBLAS_NUM_THREADS=1 python3 -B paidclock_plot.py
~~~

[30 implementations](paidclock-data.csv) · [6 failed controls](paidclock-broken.csv) · [Code](paidclock.py) · [Figure](paidclock_plot.py)

Factor out the second pointer, since it does not participate in the exchange. Diagonalize the full first-pointer plus two-store generator and the independent second generator. Use a Householder transformation inside the fixed energy sector. Propagate both a monitored history and an uninspected state. Check each time the receiver law, conservation of the store sum, and the joint first-reading date and receiver probability against the translated input positions. Use a second position offset by one tick with probability 0.05 for wrong dates. This simple clock checks the symmetry at finite size. The optimized second wave in 59Y can replace it without affecting the argument.

Use 4, 8 and 12 ticks in one time unit, flat or exponential conditional dates and active fraction $1-e^{-1}$. The largest identity or spectral residual was below $5.87\times10^{-14}$. The commutator with the bare energy vanished. A broken reflection maps $|3,0\rangle$ to $|3,2\rangle$ without debiting the source. Its residual commutator norm exceeds 0.89 in step units. Deterministic, no seed. The scales are assigned in advance.

### One falsifying test

The 12-step exponential example predicts 0.63212 reports per launch, a receiver mean of 1.26424 and a total launch mean phase 2.27878 for either highlighted instrument. Record an indicator for a report **and** a local gain of one or three units. Enter zero for silence and every other value. The predicted all-launch means are 0 and 0.63212. A simple calibrated classical lottery has the same payment law as the superposition measured in the energy basis. An additional coherence test would be needed to separate them.

With 100 independent launches use one predeclared threshold of 0.316. If separate calibration bounds the total error in the indicator mean by 0.05 and the report rate is as specified, observing above the threshold rejects the sharp model. Observing below it rejects the specified two-amount law. At equality leave both open. Each applicable one-sided Hoeffding error is below $8\times10^{-7}$, conditional on calibration. Check the initial energy preparation, response to all four receiver levels, unrecovered losses, false marks and trigger timing with independent pilot trials. Unbounded calibration error or record-dependent censoring defeats the inference. This is an engineered comparison, with no proposed violation of quantum mechanics.
