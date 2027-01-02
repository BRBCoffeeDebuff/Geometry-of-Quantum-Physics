# 61J · Two flashes that erase each other

[Index](README.md) · [Prior work and test design](coherent-protocol.md) · [Program](coherent.py) · [Data](coherent-data.csv) · [Checks](coherent-tests.csv) · [Replay](README.md#replay)

Two short flashes can cancel when a receiver stores the phase of the first flash. Delay the pair by one time step. At the chosen observation time only one has reached the receiver, and the weaker path can now give the larger signal. A receiver that added the **powers** of exactly the same flashes would give the opposite answer. The two receivers agree on every isolated flash.

![Two-pulse scan showing cancellation, and the largest failure as coherent addition is mixed into the receiver](coherent.png)

## A two-pulse check

Divide the history preceding the observation into $m$ bins, most recent first. A unit input energy has amplitudes $x_j$ with $\sum|x_j|^2=1$. Count all input energy, including any part arriving after the observation in the delayed arm. Choose $k_j=c w^j$, $c=(1-w)/(1-w^m)$, $w=0.98$. One receiver reads $\sum_j k_j|x_j|^2$. The other reads $|\sum_j\sqrt{k_j}\,x_j|^2$. These are passive quadratic effects at one specified observation time. We make no claim that a continuous bank of such readouts can each take the same energy.

Take $x_0=\sqrt{w/(1+w)}e^{i\phi}, x_1=1/\sqrt{1+w}$ and zeros elsewhere. Delay by one bin with intensity transmission $w$. There is no earlier input beyond the list. Both delayed readings are $p=wc/(1+w)$. On the open path the power receiver gives $2p$ and the coherent receiver gives $2p(1+\cos\phi)$. At $\phi=\pi$ the second is zero. The power receiver is a suitable common stage for the [61H comparison](memory.md) on this finite gate. The coherent one is not.

If optical phase is randomized before each trial the mean energy of the coherent output agrees with that of the power model. Passing the randomized signal through a nonlinear counter and averaging afterwards need not give the same click rate. At $m=16$ the modeled phase average gives 0.05505, versus 0.05582 for integrated powers.

## What all-pulse protection demands of a wave receiver

At a fixed time take an arbitrary scalar complex history in the transmitted polarization. Denote the right shift on ages by $S_\tau$, inserting zeros at young ages. A physical delay presents the history $S_\tau^\dagger x$, since the value now seen at age $s$ was formerly at age $s+\tau$. Use the half-line or a finite interval with zero earlier illumination. Model the open analog reading by $\langle x,Qx\rangle$ with $Q$ bounded and positive. For a sum of $r$ coherent intensities, $Q=\sum_{j=1}^r |v_j\rangle\langle v_j|$. The required inequality for all pulses is precisely

$$
Q\succeq w S_\tau Q S_\tau^\dagger.
$$

It is necessary if we want *every* later monotone comparison, since we could threshold just this one reading. It is sufficient at this time and covers the full history when imposed at every observed time. A particular receiver that uses only an integrated output may have weaker requirements.

**Finite rank obstruction.** For $w>0$ this inequality forces $S_\tau\operatorname{ran}Q\subseteq\operatorname{ran}Q$ in finite rank. Indeed any vector in $\ker Q$ has its backward shift there by positivity. Take orthogonal complements. This is a special case of the [Douglas range theorem](coherent-protocol.md).

On the half-line any one nonzero $v$ in that finite range gives infinitely many linearly independent shifts by repeating a fixed positive delay. Their earliest essential ages are successively later. In any finite combination, the earliest nonzero term has a nonempty set of signal before the others begin. Therefore **no nonzero finite-rank response works even for one positive delay on the half-line**. On an interval of finite length a continuum of shifts starting at zero still gives infinitely many independent copies before the end. A single fixed shift in a finite gate gives only the number of copies that fit. For $m$ discrete bins, one-bin protection and a nonzero response to the youngest bin force rank $m$, attained by the power model. Only the dimension of the tested quadratic response is at issue. One analog state variable can store a running sum of powers.

An infinite-rank response need not fail. For unit vector $v$ and [61H kernel](memory.md) $k$, the trace-one operator
$$
Q=\int_0^\infty k(s)\,|S_s v\rangle\langle S_s v|\,ds
$$
satisfies the comparison by changing variables and applying the scalar shift bound. This is a coherent filter followed by smoothed power. The simple multiplication operator associated with power integration on a continuous interval is bounded for bounded $k$, but generally has infinite trace. Keeping these cases distinct matters for a physical mode budget.

## What happens with partial coherence?

In the bin experiment replace $Q$ by $(1-\lambda)\operatorname{diag}(k)+\lambda vv^\dagger$ with $v_j=\sqrt{k_j}$. At exactly geometric decay the comparison matrix has only its first row and column nonzero. Its first diagonal element is $c$, and the off-diagonal row has squared length $\lambda^2c(1-c)$. The smaller of its two nontrivial eigenvalues is

$$
\frac{c-\sqrt{c^2+4\lambda^2c(1-c)}}{2}.
$$

It is negative for every positive $\lambda$ and $m\ge2$. A finite timing margin changes this conclusion on a fixed grid. With decay ratio 0.99, filtered throughput 0.98 and 16 bins, $\lambda=0.01$ still respects the order, while 0.1 fails it. The specific two-bin cancellation is a transparent check. Diagonalizing the difference finds a more sensitive pulse.

**Failure of a common shortcut.** A common old amplitude $b$ does not cancel in $|b+x|^2-|b+\sqrt w x|^2$. Already $b=-x$ makes the open response zero with no delay. Conversely a single steady tone present long before the observation is only multiplied by a phase when delayed. Restricting inputs to such tones can conceal every timing problem here. Finite bandwidth, finite energy or a fixed list of preparations may constrain the admissible probes. The all-history theorem requires access to the full indicated input space.

## Instrument comparison

Use two calibrated coherent time bins of total mean photon number one in a transmitted polarization. At $m=16$ take a passive mode combiner feeding one selected output, or send the two bin powers through the specified efficiencies to distinct modes of a common bucket. A conventional on/off counter, efficiency 0.8 and dark probability 0.0001, has click probability $1-0.9999e^{-0.8y}$ for received mean $y$. This standard prediction also describes a Poisson count from those same classical integrated intensities. Verify that the chosen time gate implements the stated effect and that the delayed bin arriving later is excluded from the readout. Archive all pulses, including silent outcomes and any late signals.

At opposite phase the open probabilities are 0.00010 and 0.055825, versus 0.028362 delayed for either. As a proposed calibration, use 100,000 fresh independent opposite-phase open gates. At 800 or more clicks reject the pure coherent model, below 800 reject the power model, in this two-model comparison. With absolute bias bounded by 0.001 in the adverse direction the larger directional Hoeffding bound is $\exp[-2(100000)(0.008-0.0011)^2]<0.000074$. Test extinction, phase drift, gate edges, losses, recovery and dark rate independently. Count missing records adversely for each exclusion. Intermediate results can reject both. This single primary comparison does not establish the response for arbitrary histories.

[Checks](coherent-tests.csv) use four dimensions, two decay rates and six mixing values. Direct sums and spectral extrema agree within $10^{-9}$. The [phase scan](coherent-data.csv) covers 256 intervals including both endpoints. Seed 612024 tests 64 steady tones. The binomial tail routine underflows for the illustrative large separation, so we use the explicit conservative bound above. The test distinguishes two ordinary optical devices. It gives no departure from quantum mechanics.

**Simplicity check.** The two-flash example exposes a lost phase in one line. Predicting which hardware preserves that phase still requires the interaction. The next test asks whether the fastest protected power response is attainable at finite total sensitivity over coherent modes.
