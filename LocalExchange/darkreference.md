# 73O · One bypass can replace a second launch

[Index](README.md) · [Prior work and test design](darkreference-protocol.md) · [Program](darkreference.py) · [Data](darkreference-data.csv) · [Checks](darkreference-checks.csv) · [Matched settings](darkreference-matched.csv) · [Controls](darkreference-controls.csv) · [Power](darkreference-power.csv) · [Trials](darkreference-trials.csv) · [Replay](README.md#replay)

**Give the wave a path around the device.** Put half the probability in that path. The rest goes through a 70/30 splitter. On each launch either read the paths or bring one exit together with the bypass at a second splitter. Set the second splitter so one output would be dark if the two waves matched exactly. Choose which experiment to do **after** the wave has been prepared.

If both comparisons are perfectly dark, a reader of everything outside the paths can do no better than always guessing the common signal route. It gets **35% of all launches** right. Half the launches take the bypass and earn no credit. Even a reference that wanders or carries information about the apparatus is allowed. What matters is that each choice encounters the same prepared state on that round.

A small amount of light in a dark output weakens this conclusion by a calculable amount. We can measure **a distance between wave amplitudes** here. Its square is proportional to the probability of a dark-port count. There is no need to pair launches, assume an empty input prepared in isolation or learn how many hidden waveforms there are.

![A calibrated comparison limits correct guesses. Average scores stay below the allowed mean apart from an early leak of the random choice.](darkreference.png)

The plot uses one fixed pair of couplers and a deliberately conservative bound. A stronger optimized example below reproduces the [73N](routecopy.md) result. In the early-leak control the device learns the setting in advance. It leaves a perfect record when paths will be read and restores interference otherwise. This breaks the shared preparation assumption.

## One inequality for every reader

Consider at most one excitation in total. There is a reference path R, n signal paths and possibly a sector outside all of them, including loss or no excitation. Each physical path may have many internal modes. On a direct trial an outside reader commits to one of the n labels before the path is revealed. Let H denote the joint probability of a signal and a correct guess **per launch**. Let r be the probability of R. Direct measurement also yields signal probabilities $p_i$. On comparison trials only one signal is mixed with R. Count the specified difference output across all modes. Its unconditional probability for setting i is $d_i$.

Choose real coupler ratios $k_i>0$ and a number $\lambda>\max_i k_i^2$. Then
$$
 \boxed{H\ \le\ \lambda r+\sum_i b_i d_i,\qquad
 b_i=\frac{\lambda(1+k_i^2)}{\lambda-k_i^2}.}
$$
The trivial ceiling $\sum_i p_i$ always applies as well. The displayed linear bound is sharp and none of the individual coefficients can be reduced with the others fixed.

**Proof.** For each reader outcome j resolve the state into its unnormalized components R and $x_i$ in the reference and each signal path. Omit j on these symbols. Include all unresolved modes, any purification and the square root of the reader effect in these vectors. The reader acts only on an outside system, so its effects commute with path measurements and sum to identity. This lets us resolve the comparisons by the same mathematical outcomes even if no outside measurement is performed on comparison trials.

Let $U_i$ match the reference modes to the selected path, allowing empty padding. The coupler has a difference output with amplitude
$$
 (x_i-k_i U_i R)/\sqrt{1+k_i^2}.
$$
The complementary output has amplitude $(U_iR+k_i x_i)/\sqrt{1+k_i^2}$. This rotation preserves total probability. Use the same ket R for every comparison on this round. For arbitrary isometric mode matches, including phase shifts,
$$
 \lambda\|R\|^2 +\frac{\lambda}{\lambda-k_j^2}
      \|x_j-k_jU_jR\|^2-\|x_j\|^2
 =\frac{\|k_j x_j-\lambda U_jR\|^2}{\lambda-k_j^2}\ \ge0 .
$$
Add all the remaining nonnegative difference terms for $i\ne j$ and sum over j. The reward sums to H, reference weights to r and difference terms to $\sum_i b_i d_i$. All variables are dimensionless. This also proves the bound for a classical mixture of different preparations.

**Equality and failure.** Choose a single fixed reader label j, any nonzero R and $x_i=k_iU_iR$ except $x_j=(\lambda/k_j)U_jR$. Normalize the joint vector. Only term j has positive dark probability and equality holds. Reducing just its coefficient fails. One may also superpose these preparations with orthogonal outside labels. Taking $k_j^2\ge\lambda$ rules out any finite weight for that comparison when all others are dark, by choosing $x_j$ at or infinitesimally above the matched value. If $k_j=0$ the difference output just measures signal j and weight one suffices.

**Zero counts in the population limit.** If every $d_i=0$, for every outcome the signals equal the corresponding scaled copies of R. When $r>0$ each outside outcome has the same conditional distribution on all active routes. Taking $\lambda$ down to the largest $k_i^2$ gives $H\le r\max_i k_i^2=\max_i p_i$. A finite run with no recorded dark counts requires an uncertainty calculation. With $r=0$ all comparisons reduce to ordinary counts and there is no phase advantage.

## Tuning the couplers to match a known comparison

For a stationary design let $m_i$ be the real cross term $\operatorname{Re}\langle x_i,U_i R\rangle$ summed over any reader decomposition. By adjusting a phase in calibration take $m_i\ge0$. Write $u_i=m_i^2/r\le p_i$ for $r>0$. Then
$$
 (1+k_i^2)d_i=p_i+r k_i^2-2k_i m_i .
$$
Hold $\lambda>0$ fixed. Minimizing each term separately gives
$$
 b_i d_i\ \ge\
 \tfrac12\big(p_i-\lambda r+\sqrt{(p_i+\lambda r)^2-4\lambda m_i^2}\big).
$$
Here we use the minimum to **design a new setting**. One cannot replace a measured upper bound by a smaller one without establishing the required cross terms or actually testing the new setting. Differentiate the ratio to get $m_i k_i^2-(p_i+\lambda r)k_i+\lambda m_i=0$. Take the smaller root
$$
 k_i=\frac{2\lambda m_i}{p_i+\lambda r+\sqrt{(p_i+\lambda r)^2-4\lambda m_i^2}} .
$$
At the boundary $k_i^2=\lambda$ use a limit. The zero cross term uses $k_i=0$. With $s=\sum_i p_i>0$ the minimized right hand side of the boxed inequality divided by s is exactly the [73N scalar expression](routecopy.md#sharp-range-from-the-measured-weights) with prior $p_i/s$, overlap $u_i/p_i$ and price $\lambda r/s$. Infimize over the price. Zero-weight paths can be dropped. The same pure-tag construction with reference amplitude $\sqrt r\,e$ and signal amplitudes $\sqrt{p_i}\,\phi_i$ attains the result, adding an unscored sector if needed. Thus the single-launch approach can attain that ceiling for specified real cross terms even though the comparison is a different experiment.

For $r=.50$, signal probabilities .35 and .15, and $u_i/p_i=.98$, the matched choices are approximately $.465155,.516976$ with $\lambda=.4032$. The dark rates at equality are .059949 and .002619. The ceiling is .368811 per launch, or **73.7622%** of the signal probability. In the [held-out three-route example](darkreference-matched.csv) it is .428608 per launch. These are predictions for specified optical settings. They do not assume independent exchange pairs or require the reader to access the optical modes.

## Delayed choices, shared signs and a finite test

For the predeclared simpler test take $k_i^2=.70,.30$ and $\lambda=.85$. The weights are $9.63333\ldots$ and $2.00909\ldots$. Even before optimizing, a perfect half-populated bypass and dark comparisons imply $H\le.425$, excluding a perfectly informed reader with $H=.5$. Model the reader as a register measured separately from the light. [73N's two reused signs](routecopy.md#how-to-break-the-test) give the same dark probabilities as fresh signs, .411765 and .230769. A subsequent controlled interaction with the same register leaves the first comparison marginal unchanged when the second wave and register are discarded. The direct trial reads the register at the first output before reuse. The large dark counts reveal lost coherence and the bound becomes uninformative. A drifting reference can have the same effect. An ordinary coherent classical wave gives these same intensity differences for the same amplitudes. It requires a separate theory of exclusive registrations and reader outcomes.

* **Preparation.** Randomly choose direct readout with probability $g=.25$, otherwise comparison i with probability $c_i=.75 b_i/\sum_j b_j$. Isolate the selector until after the paths are populated. Choosing the reader measurement for direct trials is allowed. Changing the incoming state according to that choice is excluded. Under drift these assumptions hold conditionally on the full history. Each round may have a different state. This tests a reader's individual guesses and does not bound collective guesses of a whole train.
* **Calibration.** Measure coupler settings with known separate and superposed path inputs. Verify that all modes enter the counted ports, test empty and multiphoton contamination, detector recovery, losses and clock timing independently, and limit feedback about the setting. Loss already outside the paths at the choice is unscored. Missing a photon in a comparison detector can create false darkness. Include every trial. A sufficient error budget is $.001$ on the correct-active probability, $.001$ on r and $.00025$ on each $d_i$, since $.001(1+\lambda)+.00025\sum b_i<.005$. These bounds must hold for the conditional expectations or be replaced by a valid alternative. They are design requirements, not measured performance. If unsupported, the advertised significance is unavailable.
* **Score.** Give a correct active guess $1/g$, a bypass $-\lambda/g$, a dark event $-b_i/c_i$, everything else zero. Under the model the conditional mean of this score Z is at most .005 including systematic error. Multiply the factors $1+.018(Z-.005)$ starting at one. All factors are positive with conditional mean at most one. The expected product stopped at the first crossing or any fixed horizon is at most one by iterated expectation. Thus crossing 1,000 has probability at most .001, even with optional stopping. Freeze the couplers and reader before testing or fix each using only past data. No uniform inference across post-hoc alternatives.
* **Power.** With the ideal early leak and fresh independent choices the scores are 4 and $-3.4$ with probability .125 each, otherwise zero. The mean is .075. For the sum of log factors at 200,000 launches the mean is 141.335 and standard deviation 14.848. Cantelli's one-sided variance inequality at $\log 1000$ gives [power at least .9879](darkreference-power.csv) for this alternative. In the [simulation](darkreference-trials.csv) the early leak first crossed at 9,975 launches. The 5,000-launch diagnostics and changing sources are separate checks. A crossing calls the combination of timing, optical transformations, sector model, calibration and readout into question.
* **Numerics.** The [program](darkreference.py) propagates both outputs of the coupler, checks the full matrix inequality on random complex modes, deliberately weakens each coefficient by .1%, and compares scalar minimization with independent saturating state constructions. Across [396 mode and loss tests](darkreference-checks.csv) the smallest eigenvalues are within $2\times10^{-14}$ of zero. All weakened cases have a negative eigenvalue. In [50 matched examples](darkreference-matched.csv) the ceilings differ from the explicit reader by less than $3\times10^{-16}$. No laboratory data were taken.

**Decision.** The simple geometry is a square of a difference. One bypass, two couplers and a late choice replace an independence requirement across launches in the binary experiment. The remaining trust sits in the common paths, the optical measurements, the excitation restriction and the timing. No distance-minimizing dynamics, universal action scale or individual event law follows. The most immediate experimental weakness is the assumed restriction to at most one excitation.
