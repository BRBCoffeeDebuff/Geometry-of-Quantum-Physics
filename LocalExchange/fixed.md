# 63J · Why a fixed receiver still makes mistakes

[Index](README.md) · [Prior work and test design](fixed-protocol.md) · [Program](fixed.py) · [Data](fixed-data.csv) · [Quadrature](fixed-steps.csv) · [Delay scan](fixed-series.csv) · [Replay](README.md#replay)

The [two reflected waves](scatter.md) carry the same intensity at every time and frequency. Yet their overlap vanishes. A device that can project onto an arbitrary pulse shape can in principle read the answer perfectly in one shot. Can mirrors, static filters and counters do it?

**Every such causal receiver has some chance of a mistake**, even with a perfect timestamp. One fixed delay and a quarter-cycle phase shift already give 79.24% success. If we lose the time labels and keep only which counter fired, the score falls to 50%. These statements concern one trial with equal prior probabilities.

![After adding a delayed copy, first-port arrival times distinguish the two gaps. One third of a pulse gives the best result for the balanced interferometer](fixed.png)

## Why mistakes are unavoidable

Take any of the exactly emptied [one-resonance responses](beam.md). In the ideal envelope coordinates write
$$
y_\pm=u''+(b\pm i\ell)u,\qquad b=a^2-\kappa^2,\quad \ell=2\kappa a>0.
$$
The possibly complex helper $u$ vanishes before launch and belongs to $H^2(\mathbb R)$ after extension by zero. The signs label the low and high gaps. Both waves have unit norm. Even with complex $u$ the factors $b-\omega^2\pm i\ell$ have equal modulus at each real frequency.

Allow one common time-invariant linear receiver, causal and contractive on the full time line, with finitely or countably many ports and no other populated input. Include arbitrary fixed dispersive elements, delays and loss. For a single excitation the probability density at port $j$ and time $t$ is $|H_j y_\pm(t)|^2$, with parentheses understood as applying the map first. All lost probability is a single missing outcome. The same densities give normalized classical powers. A bounded translation-invariant map from the incident channel is multiplication in frequency at each output. Thus **each integrated port probability separately** agrees by Parseval. So does the missing probability. Time is measured relative to a supplied launch reference.

Now put $g=H_j u$. It belongs to $H^2$ by boundedness of the multiplier, is zero before launch by causality, and has $g(0)=g'(0)=0$. Derivatives commute with the filter. Consequently
$$
v_\pm=H_j y_\pm=g''+(b\pm i\ell)g.
$$
A perfect decision would require disjoint arrival densities in each port. Almost everywhere one of $v_\pm$ would vanish, possibly a different one at every time. But that gives
$$
|g''|\le\sqrt{b^2+\ell^2}\,|g|.
$$
In any fixed time units, integrating from zero bounds $|g|+|g'|$ by a constant times its integral. Grönwall's inequality forces $g=0$. So **any port carrying signal has strictly positive integrated overlap of the two densities**, measured by the integral of their pointwise minimum. If all ports are dark the missing outcome carries no information either.

This argument takes no finite cutoff on the receiver's memory. It supplies no uniform error bound over a sequence of changing receivers. Repeated trials, time-dependent mode sorting, coherent reference inputs and joint detection of several excitations require other arguments. The onset used here belongs to the ideal envelope model.

## How much one delay recovers

Let the two outputs of balanced splitters be
$$
v_{\pm,\sigma}(t)=[y_\pm(t)+\sigma e^{i\theta}y_\pm(t-\tau)]/2,\qquad \sigma=\pm1 .
$$
Use the squared-sine example with $W=2\pi/T$, $W^2=3b$, $\ell=\sqrt{2} b$ and $u=\sin^2(Wt/2)/\sqrt{3T\ell^2/4}$ inside the interval. The first-port difference of densities, low minus high, is
$$
\ell\sin\theta\,[u(t)u''(t-\tau)-u''(t)u(t-\tau)]
=\frac{\sqrt2}{T}\sin\theta\sin d\,\sin(W(t-\tau/2)),
\qquad d=\pi\tau/T
$$
on $\tau<t<T$, zero elsewhere. The second port has the opposite difference. This follows by expanding the interference term and using that $u''+W^2u$ is constant in the pulse. The sign changes halfway through the overlap. At phase $\pi/2$, guess low on first-port arrivals before $(T+\tau)/2$ and second-port arrivals after it, high otherwise. The equal-likelihood tails also receive decisions.

Total variation $V$, half the sum of absolute differences integrated over both ports, is zero for $\tau\ge T$. Otherwise the integral of the absolute sine from $d$ to $2\pi-d$ gives
$$
V=\frac{\sqrt2}{\pi}|\sin\theta|\sin d(1+\cos d).
$$
Its maximum in this family occurs at $|\sin\theta|=1$, $\cos d=1/2$ from $(1+\cos d)(2\cos d-1)=0$. Thus $V=3\sqrt6/(4\pi)$ and success $(1+V)/2=0.7923863$. The result goes to chance with no delay or no phase shift. It also goes to chance with an excessively long delay. Uniform attenuation of efficiency $\eta$ multiplies $V$ by $\eta$ when misses count.

## What an instrument would report

At unit gap separation the launch lasts 8.47966 time units and the added delay is 2.82655. Calibrate a clock, phase and delay with known test pulses. Independently check gap, linewidth, incoming amplitude, source purity, relative efficiencies, jitter, dark events and missing reads. For each device report both first-port fraction and correct decisions per launch. Use a fair coin for invalid records. Keep all launches in both denominators. The ideal predictions per device are 0.5 and 0.7923863. For the [four planned checks](fixed-protocol.md) at 10,000 independent launches per device, a discrepancy exceeding 0.035 with absolute bias at most 0.01 has family sampling risk at most $8e^{-12.5}$ by Hoeffding and a union bound. This challenges the calibrated apparatus model. Coincidences or other invalid records too frequent for the bias budget invalidate that calibration.

**A misleading improvement.** Keeping only the interference interval would retain 70.11% of the launches and appear to give about 91.7% success. The other launches contain no information and cost real trials. With a decision boundary offset of $0.12T$ the actual all-trial score falls to 73.96%. At 75% efficiency with random votes on misses it is 71.93%.

Run **python3 -B fixed.py** here. A direct [integration from the incident waveform](fixed-data.csv) uses DOP853 and a separate likelihood quadrature. It agrees with the analytic contrast on the held-out delays within $10^{-8}$. The [order refinement](fixed-steps.csv) reduces the discrepancy from $2.86\times10^{-5}$ at order 3 to below $10^{-12}$ at order 6. A [delay scan](fixed-series.csv) and bounded optimization using the explicit outgoing amplitudes reproduce the optimum. There is no random sampling in these integrations.

The smallest conventional description is linear superposition plus the one-excitation detection law. The geometry of perpendicular time histories alone hides the cost of reading them. The next step is to remove the supplied origin for time.
