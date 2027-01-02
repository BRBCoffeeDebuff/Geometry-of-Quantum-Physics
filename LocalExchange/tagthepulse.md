# 81Y · Which pulse did the meter pay?

[Index](README.md) · [Prior work and test design](tagthepulse-protocol.md) · [Program](tagthepulse.py) · [Data](tagthepulse-data.csv) · [Coverage](tagthepulse-coverage.csv) · [Trials](tagthepulse-trials.csv) · [Replay](README.md#replay)

A meter pays each pulse one launch late. If the splitter stays fixed, even an infinite list of its readings can look right. Change the fraction sent left at random and keep that setting private. A large left payment should now be associated more strongly with a large fraction **on the same launch**.

This idea can measure the size of the mistake, even if the meter has complicated memory. At five optical units, a simulated delayed meter gave an estimated mean squared error of **5.879**. Opening the hidden input file gave **5.864**. An honest simulation gave an estimate of −0.003, consistent with zero. The method checks an average over the run. It cannot point to the missed pulse.

![The distribution of the secret setting depends on the hidden count. The estimator works with memory but fails when settings leak.](tagthepulse.png)

## Which experiment this describes

Take independent known $n$-excitation pulses in the first input and vacuum in the other. Each time draw $p=\sin^2\theta$ uniformly in $[0,1]$ and scramble the relative phase uniformly and independently before the unknown receiver. Keep both controls inaccessible to it, including through later pulses, reflections, electronics and timing. Record one left indication $U_i\in[0,n]$ in optical units for every launch, then reveal the fractions to the analyst. These can be numerical indications. Calling them payments also needs independent energy calibration at the common frequency.

In conventional quantum optics the two output modes after the private scramble are a diagonal mixture of $|k,n-k\rangle$ with weights

$$
 b_k(p)=\binom nk p^k(1-p)^{n-k}.
$$

One may equivalently prepare the mixture by drawing the labels $K_i$ and supplying the corresponding states. An unread number measurement before the receiver preserves the averaged state. Conditional on all labels, the receiver's whole record has some joint distribution independent of the settings. This holds for quantum memory, feedback internal to the receiver and even joint analysis after the last pulse. The same result holds for classical packets with these conditional weights and no extra clues. The proof requires a trusted preparation. It gives no intrinsic count to a general coherent wave.

## A score computable from two numbers per launch

Set $c(p)=(n+2)p-1$. From each observed pair form

$$
 S_i=(U_i-c(p_i))^2-(n+2)p_i(1-p_i).
$$

For $L$ pulses let $M=L^{-1}\sum_i(U_i-K_i)^2$ be the reference error for this actual label record. Then, conditional on the entire label **and reading** arrays,

$$
 E[\overline S\mid K^L,U^L]=M,\quad
 \Pr\{|\overline S-M|>r\mid K^L,U^L\}\le\alpha,\quad
 r=\left((n+1)^2+\frac{n+2}{4}\right)\sqrt{\frac{\log(2/\alpha)}{2L}} .
$$

Only the tags need to be conditionally independent. Indeed conditioning cancels the arbitrary detector kernel from the posterior. The remaining independent setting densities are $(n+1)b_{K_i}(p)$, beta laws with parameters $k+1,n-k+1$. Thus

$$
 E[c\mid k]=k,\qquad
 {\rm Var}(c\mid k)=\frac{(k+1)(n-k+1)}{n+3}
 = E[(n+2)p(1-p)\mid k].
$$

Expanding the square proves the identity. Apply Hoeffding's inequality using $-(n+2)/4\le S_i\le (n+1)^2$. Integrating the conditional bound gives the same coverage without conditioning. For a given error threshold $d>0$, at most $M/d^2$ of the launches can miss by at least $d$. For integer indications use $d=1$ to bound the wrong-count fraction. Negative point estimates are possible. An interval entirely below zero is evidence against the premises or a rare statistical failure.

This is also a geometric calculation. In the spin-$n/2$ representation the uniform sphere measure is uniform in $p$ and phase. The [known upper spin symbol](tagthepulse-protocol.md) for the left number is precisely $c$. The elementary beta calculation explains why its square needs a noise subtraction. It is simpler than reconstructing a complete measurement.

### How many settings

Choose the $h=\lceil(n+3)/2\rceil$ Gauss–Legendre nodes on $[0,1]$ with their positive probability weights and $n+1$ equally spaced phases independently with replacement. The phases cancel every nonzero harmonic up to order $n$. The posterior on the nodes is discrete, but the normalizer and the first two score moments needed for the **mean identity** use only integrals of $b_k$ times polynomials of degree at most two. Exact quadrature through degree $2h-1\ge n+2$ suffices. The range bound is unchanged. This does not claim exact quadrature of the variance of the score. Random draws are essential to the stated coverage. Sweeping through a predictable table can leak the next setting.

## Independent checks and failure modes

* [Direct matrix evolution](tagthepulse-data.csv) exponentiates a skew generator for the two-mode splitter, then averages complex outer products. Independent adaptive integration uses binomial weights. Both checks pass at 1, 2, 5, 8 and 13 units within $10^{-10}$. At five units, three fraction nodes instead of four give maximum tested conditional bias 1.35. Without the phase scramble a projection on the symmetric superposition of zero and one left, scored as five on success, shifts the average by about 2.88 relative to the label calculation.
* [50,000 launches](tagthepulse-trials.csv) at five units give the registered 99% half-width 0.27478. The exact meter's interval includes zero. The [two-draw meter](recount.md) gives 1.26275, interval [0.98797, 1.53753]. Its predicted average is $n(n-m)/(6m)=1.25$ by conditional sampling variance. A one-launch delay gives 5.87917, close to $2\,{\rm Var}(K)=n(n+2)/6$. Reversing the array also fails. The last two preserve the single-launch histogram in law.
* [Conditional checks](tagthepulse-coverage.csv) vary only the tags for three fixed arrays. No misses in 1,000 repeats each. The range bound is conservative. These are controls for one predeclared test, without claims of discovery across variants.
* A leaking apparatus reports $U=\operatorname{clip}(c,0,n)$. True error 0.99829, estimate −1.06913. Feeding the meter the setting breaks the posterior argument. A continuous classical field that physically communicates the fraction can also violate the premise. A negative result alone cannot diagnose which assumption failed.

## Instrument decision

Use independent source number and mode checks, verify the optical transfer and phase scramble by interferometry, test electrical and timing isolation, and lock the output file before unblinding. Include misses under a fixed numerical reporting convention and also report their rate. For unknown readings, bound the score over all allowed indications. At five units the one primary claim of realized error at most 0.5 is rejected when $\overline S-0.274781>0.5$ in the specified sample. If a setting log differs from the applied fraction by at most $\eta$ and numerical indications by $\epsilon$, their contribution to the score shift is bounded by $(n+2)(2n+3)\eta+2(n+1)\epsilon$ by differentiation. This addresses recording error under the stipulated preparation. Errors in the distribution of the actual settings, probe states or isolation require separate bounds on the posterior or a redesigned test. Account for calibration confidence.

Run `python3 LocalExchange/tagthepulse.py` with seed 81025 in the [replay environment](README.md#replay). If trusted sharp number pairs are easy to prepare, a blind random sample of those pairs gives the error directly. The angle method uses one number source, vacuum, two settings per pulse and one indication. It presupposes a number scale. Next ask what the payments themselves can reveal about the incident law without assuming a packet model.
