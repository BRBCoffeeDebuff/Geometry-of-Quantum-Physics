# 83X · One energy mean per filter can force whole action

[Index](README.md) · [Prior work and test design](oneenergymean-protocol.md) · [Program](oneenergymean.py) · [Data](oneenergymean-data.csv) · [Trials](oneenergymean-trials.csv) · [Depth scan](oneenergymean-depth.csv) · [Independent routes](oneenergymean-routes.csv) · [Two units](oneenergymean-pair.csv) · [Replay](README.md#replay)

**Can you tell one green packet from two half packets, one red and one blue, if both give the same energy?** Use three equally spaced frequencies, numbered 1, 2 and 3. A single unit at frequency 2 gives the same energy as half a unit at 1 plus half at 3. Even damping more strongly at higher frequencies can leave the entire difference hidden.

Try splitting the pulse into two paths and delaying one. Make the middle color interfere constructively while the outer two interfere destructively. Record whether anything leaves by the unwanted exit. Average the energy reaching the other exit when the unwanted exit is quiet. In the example below the mean is **1.929 versus 1.700** in reference units.

![Simple damping leaves the two mean energy curves coincident. One delayed path separates them.](oneenergymean.png)

There is a stronger mathematical result. Given a particular calibrated rule for what makes the unwanted exit quiet, **one scalar average per setting** over a family of delay experiments forces the total action to be fixed and the action in every frequency bin to come in whole units. We never prescribe the probability of success averaged over the launch ensemble. There are many settings in this theorem. A single comparison can disprove a model, without establishing the whole conclusion.

## The experimental contract

Write $x=\omega/\omega_*$ for frequency in a fixed unit and $a_0>0$ for an independently calibrated action in joule seconds. Let $\mu$ be the known normalized wave action spectrum with support having extreme points $0<l<u<\infty$. Assume the following.

* On each launch the spectral action in units of $a_0$ has the law of a nonnegative finite random measure $M$ on $[l,u]$, common to the settings. Denote its total by $B=M(1)$ and its energy in units of $a_0\omega_*$ by $H=M(x)$, where $M(f)=\int f\,dM$. Allow arbitrary correlations, density, variable total, and empty launches. Require $\mathbb E H<\infty$.
* For any tested power transmission $p(x)>0$, all rejected exits are quiet with probability
$$
 Q(p\mid M)=\exp M(\log p).
$$
On success the energy reading is $H$. This is an exponential response to spectral action. It makes sense for **every** nonnegative real amount. In a frequency-preserving, lossless implementation the premise can be tested separately by measuring spectra over all exits, adding them frequency by frequency and checking the quiet flag conditional on these totals. A scalar calorimeter alone cannot verify this model.
* Use every finite cascade of [83W](carrysizes.md) two-path filters with small signed amplitudes, variable delays and optional uniform attenuation $e^{-r}$ in power. For one real constant $n>0$ require only
$$
 \frac{\mathbb E[H Q(p\mid M)]}{\mathbb E Q(p\mid M)}
 = n\,\frac{\mu(xp)}{\mu(p)}. \tag{1}
$$
An unfiltered mean and a separate spectrum calibration set $n=\mathbb E H/\mu(x)$. No number restriction, exact incident action, known average of $M$ or absolute heralding rate is included.

**Conclusion.** $B=n$ almost surely, $n$ is an integer, and $M$ has the law of $\sum_{j=1}^n\delta_{X_j}$ for independent frequencies of law $\mu$. In particular a partition into frequency bins gives multinomial action counts. Conversely this law satisfies (1) and gives success probability $\mu(p)^n$. Total energy need not fall on an equally spaced ladder. At $n=1$ the energy distribution can be fully continuous.

## Proof

**1. Uniform attenuation and two edge colors fix the total.** Write $m_p$ for the right side of (1). Adding a uniform attenuator leaves it unchanged, hence
$$
 \mathbb E[(H-m_p)Q(p\mid M)e^{-rB}]=0
$$
for every $r\ge0$. This says the finite signed measure obtained by averaging $(H-m_p)Q$ at each total $B$ vanishes. Indeed integer $r$ already give all polynomial moments in $e^{-B}\in[0,1]$ and polynomials approximate continuous functions there. Since $lB\le H\le uB$ and $Q>0$, this forces
$$
 lB\le m_p\le uB\quad\text{almost surely}.
$$
Fix $0<t<\pi/u$. The positive-sign delay at $t$ has strictly decreasing transmission in $x$, the negative-sign device strictly increasing. Repeat either device $k$ times. Its power pattern raised to $k$ and normalized against $\mu$ concentrates at the favored edge. Outside any neighborhood of that edge its weight is exponentially small relative to a closer neighborhood of positive $\mu$ mass. So $m_p$ tends to $nl$ and $nu$ along the two sequences. Take the countable intersection of the full probability sets. The two inequalities now give $B\le n$ and $B\ge n$.

**2. The scalar mean determines the missing normalization.** With $B=n$ any constant multiplier on $p$ cancels in (1) on both sides. The repeated weak-filter calculation of [83W](carrysizes.md) realizes arbitrary cosine polynomials in $\log p$ up to such constants and uniform limits. On this finite band polynomial approximation in $\cos(tx)$ for a short fixed $t$ suffices, using its harmonics. Thus (1) holds for $p=e^g$ for every real continuous $g$. Here and below limits are valid because $B=n$ and $H\le nu$. No closure of physically available preparations is needed.

Put $L(g)=\mathbb E e^{M(g)}$ and $Z(g)=\mu(e^g)$. Equation (1) makes the derivative of
$$
 \log L(g-sx)-n\log Z(g-sx)
$$
zero in $s$. There could in principle be a different integration constant for every $g$. At $g=0$ it is zero. Thus $L(-sx)=Z(-sx)^n$ and, under weighting by $e^{-sH}$ as $s\to\infty$, the mean of $H$ tends to $nl$ by (1). Since $H-nl\ge0$, the mean mass of $M$ above $l+\epsilon$ is at most the weighted mean of $(H-nl)/\epsilon$, which goes to zero. Uniform continuity and fixed mass give
$$
 \frac{L(g-sx)}{L(-sx)}\longrightarrow e^{ng(l)},\qquad
 \frac{Z(g-sx)}{Z(-sx)}\longrightarrow e^{g(l)} .
$$
The first limit uses boundedness of $e^{M(g)}$ and concentration of the mass just proved. The second is ordinary concentration at the spectral edge. Consequently **every** integration constant vanishes and
$$
 L(g)=Z(g)^n. \tag{2}
$$

**3. A bin forces an integer.** Extend (2) to bounded simple functions by approximating in $L^1(\mu+\mathbb E M)$ with uniformly bounded continuous functions. Pick a bin of mass $0<b<1$ and apply (2) to $g=z1_{\rm bin}$ for real $z$. The left side is entire in $z$ since the bin amount is bounded by $n$. On the right $1-b+b e^z$ has a simple complex zero. Differentiate and cross multiply before continuing, as in [83V](pulsezeros.md). At that zero the order of the left side must be $n$, hence integral. On every partition (2) is now precisely the moment generating function of the multinomial law. These finite-dimensional laws determine the random measure, for instance by using a countable generating family of intervals. This last power obstruction is [prior mathematics](oneenergymean-protocol.md).

## How to break the inference

* **One frequency.** If $l=u$, any real fixed mass $n$ there works. There is no bin of intermediate probability.
* **Only damping by depth.** The [harmonic extension](../OutcomeGeometry/delays-proof.md) gives $p=e^{-sx}$, so the quiet response is $e^{-sH}$. The full energy histogram fixes all such comparisons. It need not determine the colors within one energy. In the diagram, draw the three single colors with probabilities $(.45,.40,.15)$, then in the alternative replace every middle draw by half a unit on each outer line. This changes the mean action spectrum, which an additional spectral measurement could catch.
* **Even the mean spectrum can agree.** Start with two independent draws and replace the measure on each launch by its conditional mean at that launch's energy. This preserves the whole energy histogram, total and mean measure exactly. At energy 4 the two middle units and the outer pair combine to give a nonintegral middle amount $64/59$. The [two-unit control](oneenergymean-pair.csv) passes all uniform and depth settings. At the selected delay the means are 3.8571 and 3.6746.
* **Remove the response law.** In either replacement model keep the *original* pass probabilities averaged conditional on the conserved energy. Every success rate and scalar energy distribution then agrees at every setting. The new measure can be fractional. A detector sensitive to hidden history can do exactly this. This is why the response calibration is central.
* **Classical and quantum comparison.** Ideal number-state optics in one mode gives (2) for frequency measurements by expanding the mode creation operator into orthogonal bins. The whole number and $\hbar$ enter there at the start. Classical independent random packets with the same unit reproduce this entire experiment. An ordinary deterministic wave sends a fraction to each arm, and a coherent pulse with mean $n$ has accepted mean energy $n\mu(xp)$ since the rejected arms are independent. Neither provides the assumed whole-transfer rule for a fixed nonzero input through a generic attenuator.

## One finite rejection test

Use the single-unit example, signed amplitude ratio $+1/2$ and delay $\pi/\omega_*$. Then $p=(1/9,1,1/9)$. The fixed law succeeds with probability $7/15$ and accepted mean $27/14$. The substitute survives only with probability $1/9$ and retains mean 1.7. Record the all-quiet flag $D$ and transmitted energy on each launch. Use the score
$$
 Y=D\left(\operatorname{clip}(H_{\rm out},1,3)-27/14\right)
$$
including zero for failures. The ideal means are 0 and $-8/315$. In 100,000 independent launches, with absolute score bias at most .003, reject (1) for this calibrated in-band one-unit comparison if
$$
 |\bar Y|>.003+\sqrt{2\log(200)/100000}=.013294\ \text{approximately}.
$$
Hoeffding with range length 2 gives size at most 1% and power at least 98.4% against the specified alternative even with adversarial mean bias within the allowance. Check the range and bound clipping bias independently, along with source purity, frequency leakage, phase visibility, detector efficiencies and spurious blanks. The program uses this single primary setting. All other variants are diagnostics. Even 3% missed rejections in the one-unit control push the expected score outside the rejection band. This is a falsification test of a joint calibration and response model. It cannot confirm the infinite family or reject quantum theory.

Run **python3 -B LocalExchange/oneenergymean.py** in the [replay environment](README.md#replay), seed 8324. Enumeration of frequency strings and complex transfers matches the wave formulas within $10^{-10}$. Direct sampling of each route by its intensity law for 200,000 attempts per setting passes the six-standard-error checks through five units. The primary simulations give scores .00028 and −.02428. The [depth table](oneenergymean-depth.csv) checks coincidence over a grid, while the identity above proves it at every depth. No experimental data were taken.

**Assessment.** A scalar filtered mean can replace a whole family of proposed spectral count distributions. It needs a sufficiently rich set of paths and an independently justified law for how silence depends on the incoming spectral action. The action scale $a_0$ still enters through that law. We have no derivation of its value or of the event selecting a particular detector.
