# 65C · How long must the longest path be?

[Index](README.md) · [Prior work and test design](dialdeadline-protocol.md) · [Program](dialdeadline.py) · [Data](dialdeadline-data.csv) · [Trials](dialdeadline-trials.csv) · [Network](dialdeadline-network.csv) · [Tap settings](dialdeadline-taps.csv) · [Exact certificate](checks/deadline_bound.py) · [Replay](README.md#replay)

Send a flash through a splitter. Keep some light on the short path, send the rest through longer paths, then mix the paths again. **How late must the last path be allowed to arrive?**

Imagine a dial with four positions. Ask which position the flash was sent at. On other runs send a superposition of two dates and ask how well the very same box reads their interference. A good dial likes paths delayed by whole turns. Good interference also needs the paths in between. In the best nine-path design, the middle path takes about 58% of the power. All nine matter.

The two scores together can approach 1.5. To reach 1.49 with a forward delay bank, the smallest possible maximum added delay is **26 slots**. For slots of one nanosecond that is 26 nanoseconds, after subtracting the same fixed flight time throughout. This is a deadline for the response to a single input slot. It is neither an average nor a minimum wait on each trial.

![The strongest paths are separated by a full dial turn. The optimized bank passes the dashed target while equal splitting stays well away.](dialdeadline.png)

## The measurement and the assumptions

Use the orthogonal slot modes, positive quadratic measurement and translating timestamp of [65B](dialwidth.md). For a pure input slot $j$, the report arrives at $m=j+d$ with probability $p_d$, independent of $j$. Now require $0\le d\le L$ on every such trial. Count the timestamp as shown, with dial position $m\bmod n$. There is also a phase estimate $\theta$ and there may be other outputs. Assume one normalized record, a common device and no extra signal about the preparation.

* Send one of the $n$ dates $0,\ldots,n-1$ at random and measure the fraction $P$ of correct dial readings.
* Choose an unordered pair $i<j$ uniformly, send $(|i\rangle+e^{i\phi}|j\rangle)/\sqrt2$ for a random quarter-turn phase, and average $1/n+2(1-1/n)\cos(\phi+(j-i)\theta)$ to obtain $Q$.

The phase score measures fringes on average. It is signed on individual trials. [64Y](datepairs.md) gives $P+Q\le 1+1/\sqrt n$ without any deadline restriction. The slot model describes a device boundary with a common timing reference. The delays can act on time-separated envelope modes. Exact band limitation and strict temporal support cannot both hold for a nonzero pulse by analyticity. We make no claim that [64X's flat spectrum](guessdate.md) is a strictly localized positive-frequency photon.

## A finite answer for every deadline

Let $f_d=\sqrt{p_d}$, zero outside the deadline. The histogram bound in [65B, Eq. (1)](dialwidth.md) is
$$
 P=\sum_{d\equiv0\bmod n}f_d^2,\qquad
 Q\le n^{-2}\sum_m\left(\sum_{j=0}^{n-1} f_{m-j}\right)^2 .
$$
It follows by taking the triangle inequality at each reported time after correcting each input column by the measured phase. Counting common terms gives a real symmetric matrix on $a,b=0,\ldots,L$,
$$
 H_{L,ab}=\mathbf1_{\{a=b,\ a\equiv0\bmod n\}}
           +\frac{(n-|a-b|)_+}{n^2},\qquad
 \boxed{\max(P+Q)=\lambda_{\max}(H_L)} .
$$
Indeed the right sides sum to $f^\mathsf{T}H_L f$ and $\|f\|_2=1$. The adjacent entries are positive for $n\ge2$. The principal eigenvector is strictly positive and unique up to scale by Perron–Frobenius. The scalar case is immediate. Padding the eigenvector by zero proves monotonicity, and strict positivity at the new endpoint excludes equality. At $L=0$ the score is $1+1/n$. Uniform splitting as $L$ grows gives $P\to1/n$ and $Q\to1$, still short of the optimum.

**An attaining optical circuit.** Split the input with the real amplitudes $f_d$, compensate any known path phases, hold path $d$ for $d$ slots and use a lossless Fourier mixer of size $M=L+1$. At port $k$ set $\theta_k=2\pi k/M$. The outgoing amplitude is
$$
 A_{mk}=\frac1{\sqrt M}\sum_{d=0}^L f_d e^{-id\theta_k}\psi_{m-d}
       =\frac{e^{-im\theta_k}}{\sqrt M}
        \sum_j f_{m-j}e^{ij\theta_k}\psi_j .
$$
Fourier unitarity preserves norm at each mixer time, then summing over all times gives $\sum_{m,k}|A_{mk}|^2=\|\psi\|^2$. The columns for a fixed time line up after the phase correction. Thus every histogram attains its bound, including when $M<n$. The reported phase is a port label. This construction supplies no energy calibration. It needs no future input to create a current output.

### Exact threshold

| Latest delay | Optimal date score | Phase score | Sum |
|---:|---:|---:|---:|
| 8 | .800891 | .638090 | 1.438982 |
| 25 | .757939 | .731777 | 1.489716 |
| 26 | .757397 | .733000 | 1.490397 |

For four dates the leading blocks of $400(1.49I-H_{26})$ have integer entries
$$
 596\,\mathbf1_{a=b}-400\,\mathbf1_{\{a=b,\ a\equiv0\bmod4\}}
       -25(4-|a-b|)_+ .
$$
The [independent arithmetic check](checks/deadline_bound.py) eliminates successive coordinates in exact fractions. The first 26 pivots are positive and the next is nonpositive. This certifies the first deadline by the positive definiteness criterion. Repeating at finer rational levels brackets each of the three ceilings to $10^{-11}$. The upper end of the bracket for eight slots is 1.43898155674.

## Why doubling a long delay nearly quarters the loss

For fixed $n$ put $r=1/\sqrt n$. Then
$$
 1+r-\lambda_{\max}(H_L)
 =\frac{\pi^2 c_n}{L^2}+O_n(L^{-3}),\qquad
 c_n=\frac{n^2-1}{12}\frac{1+2r}{2+2r}.
$$
Here is a boundary argument for the coefficient. Extend the same matrix rule to all integer sites. A wave $e^{ika}u_{a\bmod n}$ reduces it to the finite residue matrix $H(k)$ of [65B](dialwidth.md). Its simple top eigenvalue is $\lambda(k)=1+r-c_n k^2+O_n(k^4)$. At zero its eigenvector has components $w_j=\mathbf1_{j=0}+r$. Each residue's weighted first displacement vanishes, so $H'(0)=0$.

Choose $u(k)$ by projecting $w$ onto the simple eigenspace near zero. Then $u(0)=w$, $u'(0)=0$ and $u(-k)=\overline{u(k)}$ by analytic perturbation and conjugation. In particular the imaginary part is $O_n(k^3)$. The real sequence
$$
 v_a=\Im\left[e^{ik(a+s)}u_{a\bmod n}(k)\right]
$$
solves the infinite eigenvalue equation at $\lambda(k)$.

* For $s=1/2,\ k=\pi/(L+1)$ the sequence is positive on the block and negative at its first $n-1$ neighbors beyond either end for large $L$. Indeed the sine at the closest points to its zeros has magnitude at least a constant times $k$, dominating the imaginary correction. Dropping the outside entries gives $H_Lv\ge\lambda(k)v$ on the block.
* For $s=n,\ k=\pi/(L+2n)$ it is positive on the enlarged block from $1-n$ through $L+n-1$. Dropping the outside entries gives the reverse inequality at this second $k$.

Take inner products with the positive principal vector of $H_L$. The resulting two bounds have identical leading loss. This proves the formula without assuming that the boundary lines up with an integer number of turns. For four positions the coefficient is $5\pi^2/6$. At $L=1024$ the scaled loss is 8.17519 against 8.22467. Substituting the asymptote at a short deadline would misprice the required storage.

## Checks and proposed readout

Run **python3 -B dialdeadline.py** in this directory and **python3 -B checks/deadline_bound.py** separately. A banded eigensolver sets the path amplitudes. A separate simulation sends the individual waves and all phase pairs through the delays and a Fourier transform. It checks causal zeros, column inner products and the resulting scores to $10^{-9}$. All five sizes at 1,024 slots agree with the large-delay coefficient within 3%. The [tap table](dialdeadline-taps.csv) lists field amplitudes and power fractions separately.

For the primary eight-slot comparison, measure all ports and output times, randomizing and interleaving the two preparation families. A classical wave meter measures the normalized power in each bin. A lossless one-excitation detector following the same optics gives those probabilities in standard quantum mechanics. Either comparison assumes the calibrated network. The propagation alone gives no mechanism for turning a classical power distribution into one record.

| Device | Expected sum | Simulated sum |
|---|---:|---:|
| Nine optimized paths | 1.438982 | 1.438016 |
| Equal powers | 1.194444 | 1.192314 |
| Extra .6 radians on odd paths | 1.393310 | 1.392389 |
| Device informed of the family | 2 | 1.999115 |

The last control reads single dates immediately and switches on pair trials to an analyzer aligning all four slots at the last date before Fourier mixing. Its short delay is allowed. Its access to the preparation family breaks the common-device premise. That alone explains its excess.

Use 100,000 independent triggers of each family, seed 65003 for the simulated draws. The registered rejection rule is a sum above the eight-slot upper bound plus .06. Independently bound total adverse bias by .015, including drift of the time origin, unequal path gains, phase and mode errors, departures from a translated histogram, detector recovery, loss and late or multiple arrivals. Keep every launch, score invalid trials zero and bound the difference from a normalized complete report. A significant tail beyond eight slots would itself fail the deadline premise. The two score ranges have lengths 1 and 3. Thus false rejection is bounded by $\exp[-2(100000)(.045)^2/10]=e^{-40.5}$ plus calibration risk. For the switch the corresponding miss bound uses $2-1.43898155674-.06-.015$ and is below $e^{-4700}$.

These numbers test timing and interference in one device. The next resource to price is the **mean** added delay when there is no fixed last slot.
