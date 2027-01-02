# 75U · Four reverse rates test whether a deposit is fixed

[Index](README.md) · [Prior work and test design](warmreturn-protocol.md) · [Program](warmreturn.py) · [Data](warmreturn-data.csv) · [Holdouts](warmreturn-holdout.csv) · [Failures](warmreturn-controls.csv) · [Trials](warmreturn-trials.csv) · [Replay](README.md#replay)

Could the two [identical-looking receivers](sameflag.md) be told apart without measuring each deposit? Prepare the apparatus the other way round. Put it in the marked state, warm its two energy stores separately, and reverse the write. Count how often the original signal and the ready apparatus come back together. Try the four combinations of hot and cold.

For the small receiver the predicted number of returns per ten thousand attempts is

| Preparation | Fixed half | Quarter or three quarters equally |
|---|---:|---:|
| Both hot | 559 | 559 |
| Local hot, other cold | 177 | 273 |
| Local cold, other hot | 177 | 273 |
| Both cold | 56 | 56 |

Multiply the two mixed-temperature rates and divide by the product of the equal-temperature rates. This gives **1 for any fixed amount** and about **2.381 for the fluctuating example**. The device with the larger ratio need not store more energy on average. The two examples have the same mean.

![The extra reverse returns at mixed temperatures, and how much variation a given ratio permits](warmreturn.png)

The key difficulty is physical. Each store must be prepared independently. A counterexample below gives precisely the wrong answer even though every test of the individual thermal preparations succeeds.

## What must be controlled

Use a known forward input $|I\rangle$ containing one mode with sharp bare energy $E>0$, a blank label and both stores in known zero-energy states. Let $U$ be the full write, with any hidden controls included in the accounting. Fix one output label with signal exhausted and positive forward probability $p$. Within this marked sector the only other variables are the stores $D,L$, including degeneracies. Their **sum** of bare excitation energies is $E$ on the accepted forward state. The label has zero energy change. Let $Q$ be the local excitation energy with conditional distribution $\mu$ among those forward marks. The other energy is $E-Q$. This distribution is the result a measurement of the bare energies would give, even for a coherent superposition. At fixed carrier frequency $\omega$ the action report would be $Q/\omega$.

To measure the reverse rate $R(b,g)$ start in the specified output label with no incident signal. Prepare the two stores in a product of Gibbs states at inverse temperatures $b,g$ including Boltzmann's constant. Keep the Hamiltonians fixed. Apply $U^\dagger$, or an independently verified reciprocal implementation with the same relevant transition probabilities. Project onto $|I\rangle$. Count every attempt. Recovery of the optical signal alone suffices only if the remaining systems are necessarily in the ready state. In general a blank test is needed too. The waiting and reset costs of making these preparations are not included in the energy $E$.

## Why the unknown numbers of states cancel

Let $Z_D(b)$ and $Z_L(g)$ be the partition functions. The probability of the reverse projection is the expectation of the thermal preparation in $U|I\rangle$. In the joint energy basis this gives

$$
 R(b,g)=\frac{p\,e^{-gE}}{Z_D(b)Z_L(g)}
 \int e^{-(b-g)Q}\,d\mu(Q).
$$

The Gibbs density is scalar on each pair of energy eigenspaces, so degeneracies and coherent amplitudes within them cause no problem. No equality between the two spectra and no measurement of their partition functions is needed. Additive energy origins cancel when the energies are expressed relative to the blank. This is the elementary thermal transition weighting behind [exchange fluctuation relations](warmreturn-protocol.md).

Take $b_0<b_1$, $t=b_1-b_0$, $R_{ij}=R(b_i,b_j)$. Then

$$
 C=\frac{R_{01}R_{10}}{R_{00}R_{11}}
 =\mathbb E e^{tQ}\,\mathbb E e^{-tQ}\ge1 .
$$

Equality holds exactly when $Q$ is constant on the selected marks. This follows from Cauchy–Schwarz applied to $e^{tQ/2},e^{-tQ/2}$. A fixed quarter and a fixed half both give one. More generally translating the entire law leaves $C$ invariant. Without a ruler it tests uniformity of the amount, leaving its location unresolved.

**Sharp stability.** Put $q_*=(2t)^{-1}\log(\mathbb E e^{tQ}/\mathbb E e^{-tQ})$. This balances the positive and negative exponential moments after translating by $q_*$. Since $x\mapsto\cosh(t\sqrt x)$ is increasing and strictly convex on $x\ge0$ by its power series,

$$
 \sqrt C=\mathbb E\cosh(t(Q-q_*))
 \ge \cosh(t\sqrt{\mathbb E(Q-q_*)^2})
 \ge \cosh(t\,\mathrm{sd}(Q)).
$$

Consequently $\mathrm{sd}(Q)\le\operatorname{arcosh}(\sqrt C)/t$. Equal weights on two points attain equality. This also gives a bound on the fraction outside a given distance from the unknown mean by Chebyshev's inequality. For the examples $b_0 E=.4$, $b_1 E=4.4$. Equal weights on $Q/E=.25,.75$ give $C=\cosh^2(1)$. A certified upper bound on $C$ would bound the spread, while a lower bound above one excludes constancy.

## Three counterexamples and a practical failure

1. **Correlated preparations.** For the fixed half write the reverse success probability is the joint thermal probability of the two half-energy levels. In each mixed-temperature cell increase the probabilities of $(.5,.5)$ and $(0,0)$ by .00960519 approximately and decrease those of $(0,.5)$ and $(.5,0)$ by the same amount in units of $E$. The code uses the exact difference in rates. All entries remain nonnegative. Both marginals are unchanged. This reproduces the entire fluctuating table with a fixed forward deposit.
2. **Wrong inverse.** Use the fixed receiver forward and the inverse of the fluctuating receiver backward. The reverse rates now describe a different write. Equal forward probabilities or equal generator spectra do not guarantee the required calibration.
3. **Hidden work.** If the two accepted energies are independent fair draws from a quarter and three quarters, their joint Laplace transform factors. The ratio is one despite the fluctuating local energy. The varying total requires an extra energy source or destination. A broadband input can also invalidate the sharp-total premise.
4. **Unobserved degeneracy.** The [long mark](sameflag.md) has 92 internal states at each local excitation. Include them when preparing $D$, keeping the three matching levels of $L$. The ratio survives, while the cold-pair return falls from .005601 to .0001834. The preselected small-device sample count then gave zero rejections in 20,000 simulations. Two million launches per setting restored the simulated power for this example. The second sample size is exploratory.

## Independent comparison and prospective rejection

The small receiver has energies $0,E/4,E/2,3E/4$ on each side. A resonant two-state rotation takes the input to a normalized superposition over the allowed pairs. The code uses the inverse matrix exponential on the thermal preparation and sums the return probabilities independently of the Laplace formula. It also checks the 93-frequency device, spectator states, phases, energy shifts and 100 further distributions. Agreement was within $10^{-8}$. Conventional quantum mechanics predicts these rates directly. Ordinary linear modes with a randomized mixture of orthogonal incident modes of the same weights give the same mean intensities. Thermal equipartition of classical oscillators by itself does not supply those preparation weights or a binary detector.

The [design](warmreturn-protocol.md) uses 65,536 independent attempts per temperature pair, randomized after choosing a common device. Record temperatures, input recovery, blank status, time and loss on every attempt. Positive row and column efficiency factors cancel. Assume independent calibration limits the remaining absolute error in each log rate to .01, including preparation, timing, background, loss and reversal errors. Check temperature and preparation independence jointly. Local thermal histograms alone fail that check.

Compute a lower binomial Clopper–Pearson limit for each off-diagonal rate and an upper limit for each diagonal rate using tail .00025 per rate. Form the same ratio from these endpoints. Reject fixed local amount only if it exceeds $\exp(.04)$. A union bound gives risk .001 under the stated calibration. A zero off-diagonal count gives zero lower limit. Do not divide point estimates by zero or condition away failed attempts.

At seed 75021, among 20,000 synthetic experiments neither fixed model within tolerance rejected. The fluctuating example rejected every time, or 19,999 times with adverse bias and separable losses. The correlated fake rejected every time too. A nonseparable drift outside calibration produced 19,997 false rejections. These counts test one prospective rule. They are not laboratory evidence.

**Decision.** The two-temperature comparison diagnoses variation in a conditional energy distribution under independent Gibbs preparation and matched reversal. It yields neither the value of a common deposit nor a derivation of the action unit. The next question is when an unchanged forward apparatus can supply the reverse probabilities.
