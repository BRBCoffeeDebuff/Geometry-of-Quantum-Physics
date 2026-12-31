# Detecting a coherent exchange

[Reader](coherentfault.md) · [Protocol](coherentfault-protocol.md) · [Uniform theorem](coherentfault-proof.md)

## Two different inferences

Use the [46O apparatus](crowding-check.md) with 16 paths and a 16-dimensional reference. Randomly choose baseline with probability half or one of 25 balanced [binary patterns](coherentfault-bits.csv) with equal conditional weight. Repeated patterns keep their assigned probability. Count one trial at each heralded start and every unsuccessful retrieval, missing response and off-target projection as failure. Calibrate the source energy, mutual phase stability, storage interval, couplings on known energies, isolation, reference and detector errors independently. A pattern-dependent change to retrieval can mimic or erase the predicted effect. Absolute bias refers to the unconditional pooled failure probability, including imperfect preparation and nuisance parameters. The apparatus is hypothetical.

* **One specified exchange.** The expected failure probability is .1171875, compared with zero for the ideal device. With .0002 maximum absolute bias in either direction, one or more failures in **38 independent launches** rejects the ideal device. Zero rejects the stated exchange. [Directional errors](coherentfault-test.csv) are below .007573 and .008847. No selection of input, size or angle after seeing trial outcomes is allowed. This is the only two-model test.
* **All alternatives with uniform error at least half.** The proven [sufficient lower bound](coherentfault-precision.csv) is only $2.1614\times10^{-10}$ at 16 paths. Calibration bias .0002 overwhelms that guarantee. Even assuming zero bias, an independent zero-failure demonstration using this bound at 99% confidence requires about 21.31 billion launches. This is a sensitivity calculation with a loose sufficient estimate. It gives no lower bound of that size on the cost of better tests.

These are instrument predictions computed using quantum mechanics. There are no data from actual detections. The fault also has a simple classical realization by mixing the two uniform modes in a wave network. Testing one path at a time for baseline optical return would miss it entirely.

## Reproduction

Use the [environment](README.md#replay) with Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. Run the [solver](coherentfault.py) and [plot](coherentfault_plot.py).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/coherentfault.py
python3 -B OpticalStates/coherentfault_plot.py
~~~

The [rotations](coherentfault-data.csv) cover 4, 8, 16, 32 and held-out 6, 18, 64 paths. At each size generate $\lceil6\log_2(d+1)\rceil$ rows with seed $461600+d$, accepting arrays with checked separation at least one quarter. This number worked for the tested instances. The asymptotic existence proof allows a larger constant. For each row propagate the reference state directly, then check the result using the total squared matrix weight $p$ crossing between different bits, in both directions. Since $|R_{ij}|^2=|R_{ji}|^2$, imaginary parts cancel and the target amplitude is $1-p/d$. The pooled failure is half the row average of $1-(1-p/d)^2$. A constant phase is a deliberately blind control.

For the complete balanced comparison, write $n=d/2$ and let $l$ be the number of ones in the first bank. The crossing weight is
$$
 4l(n-l)(1-\cos\theta)^2/n^2+2(l^2+(n-l)^2)\sin^2\theta/n^2 .
$$
Average with the hypergeometric law and compare against representative propagated patterns for every $l$. At a full exchange all balanced cuts give the same answer. The table includes the spill fault of the same worst transport error and the actual wrong-bank probability on the first uniform wave. Tiny residuals around zero are roundoff.

The [environment checks](coherentfault-env.csv) use seed 4616. Couple $d$ ideal whole states to $d$ additional storage levels with random fractional energies including spill, then retrieve through a common unitary into the optical factor and a hidden two-level system. Test the compressed observable identity for the fraction on alternating receivers, the phase overlap bound and the optical failure estimate. Algebraic and propagation checks use $10^{-9}$ absolute tolerance. The uniform statement rests on the proof. The simulations sample particular channels only.
