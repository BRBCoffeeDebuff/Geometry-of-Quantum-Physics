# What a counter could test about pre-existing correlation

[Reader](quietshare.md) · [Theorem](quietshare-proof.md) · [Protocol](quietshare-protocol.md) · [Code](quietshare.py) · [Figure source](quietshare_plot.py)

Run in the [optical environment](README.md#replay) from the root.

~~~sh
python3 -B OpticalStates/quietshare.py
python3 -B OpticalStates/quietshare_plot.py
~~~

## Computational checks

* [Grid](quietshare-data.csv) and [couplings](quietshare-matrix.csv). The second optimizer starts with a flat table of allowed pairs and alternately normalizes rows and columns, stopping at row error below $10^{-13}$. Matrix and entropy agree with the formulas to $10^{-8}$ including 16 and 64. At perfect efficiency we supply the forced support using the two means, so this endpoint is a consistency check only.
* [Independent integration](quietshare-limit.csv) splits the square at the moving support edge and the two kinks of the density. At .95 efficiency an eight-node Gauss rule misses the answer by .0000565 bits. At 32 and 64 nodes the difference is below $10^{-8}$. This is separate from the finite-setting cost. At .8 efficiency the 64-step minimum is 1.13243 bits, still below the continuum 1.16777.
* [Sampling](quietshare-local.csv) draws 200,000 paired instructions from the scaled matrix with NumPy seed 451101. Responses are local comparisons. At the balanced setting we get 80,192 left and 79,713 right with zero doubles. Each estimated probability has sampling standard deviation at most .00112. The same instructions are reused across settings for a numerical check, so these are not additional independent launches. A deliberately informed controller samples one of the three permissible labels using both fractions. It also passes while violating the timing and locality assumption. The independent response and mean-one coherent models give .16 and .10869 doubles at balance before dark counts.

## Six-setting comparison

Use a variable three-port mixer and a single incident mode. Impose $x=i/4$, $y=j/4$, with $i,j\ge1$, $i+j\le4$. Send the rest into a matched dump. Calibrate the two local pulse shapes, amplitudes, polarization, phase, delays, switch transients and losses against independent references. Keep the same illuminated input and powered electronics. Choose the setting independently of the source and initial detector state. In particular, a common veto, a path label or a dependence on the other fraction invalidates the interpretation. Equal mean powers alone do not establish these controls.

Record both threshold bits and timestamps for every clocked launch. Predetermine the gate, estimate the dark probability in it, test source purity separately and wait beyond dead time. Include afterpulsing, accidentals, calibration and drift in a per-probability systematic bound .001. Use independent trials with fixed conditional probabilities. A detected correlation can be due to an ordinary shared source. This is a test of a restricted simulation class, with no direct readout of its hidden instructions.

The [ordinary model](quietshare-record.csv) uses one photon with probability $1-f$ and two in the same mode with probability $0\le f\le .01$, detector efficiency .8 and independent dark probability .0002. For $k$ ports of combined optical weight $t$, the blank is
$$
 (.9998)^k[(1-f)(1-.8t)+f(1-.8t)^2].
$$
Use inclusion-exclusion to recover the four probabilities. The smallest marginal at step $i$ is at least $.8i/4$, and the worst double is .003359688 or less. Paired photons, missed launches and dark flags count towards the error, with no conditioning on a firing.

**Decision.** Use [100,000 launches per setting](quietshare-test.csv), 600,000 total. Require at most 618 doubles at each. For each side use the three full-split settings to test that its count (including doubles) at steps 1, 2 and 3 is at least 19,493, 38,584 and 57,593 respectively. The six single and six double cuts use one-sided exact binomial tails of size at most $.01/12$, using the adverse thresholds $.76i/4+.001$ and $.008-.001$. If every cut passes, the [noisy inequality](quietshare-proof.md#imperfect-exclusion) gives at least .26035 bits, excluding a budget of .25 bit at family error .01. The union bound on miss probability for the indicated source at adverse endpoints is .00122. The 80,000 design narrowly missed the .01 target. These are planning numbers, not data.

## A simpler test wins at this budget

After computing the frozen design, the same .25-bit target turned out to need **only one setting**. Mutual information of the observed binary pair already lower-bounds that of the input records. With both marginals at least .37 and doubles at most .01 it is at least .26365 bits. To check the minimum, for marginals $l,r$ and coincidence $c<lr$, the derivative with respect to $l$ is $\log[(1-l)(l-c)/(l(1-l-r+c))]>0$, similarly for $r$, and the derivative in $c$ is $\log[c(1-l-r+c)/((l-c)(r-c))]<0$. Boundary values follow by limits.

For a **separate** [exploratory balanced design](quietshare-quick.csv) use 10,000 launches. Require each count at least 3,842 and at most 64 doubles. Splitting .01 among three tails gives a size bound .00896 and miss bound .00381 with the same error budget. Choose one design before collecting data. They are not two chances to reject. Prefer this smaller test for the specified low target. Multiple settings matter when seeking more than the information in one binary pair, or testing the shape of the response.
