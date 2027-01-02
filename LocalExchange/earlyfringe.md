# 90R · How much energy could have arrived early?

[Index](README.md) · [Prior work and test design](earlyfringe-protocol.md) · [Program](earlyfringe.py) · [Data](earlyfringe-data.csv) · [Mixtures](earlyfringe-trials.csv) · [Bursts](earlyfringe-control.csv) · [Power](earlyfringe-power.csv) · [Replay](README.md#replay)

**Interference can check how well the early and late parts match, even when some pulses carry much more energy than others.** It usually gives a limit averaged over many launches. Perfect matching is special. It fixes the early fraction on every nonempty launch except a set of probability zero. The overall brightness can still vary without limit.

Suppose half the launches are empty, and half carry twice the usual energy. Each nonempty wave has exactly 40% early. Absorb all its early energy and none of the late light. The mean taken early is 0.4. Capping the final readings at 0.4 gives a mean of 0.2. That apparent violation of [90P](beforetheend.md) survives even a perfect interference check. Use **40% of each launch's actual total** as the cap and it disappears.

![An interference check and the spurious excess from applying one fixed cap to bursts](earlyfringe.png)

## Which quantities to measure

Use three randomly interleaved settings after preparation. All energies are in the same unit $Q$. Collect complete input and output mode spaces, including mismatched polarizations and any discarded channels. Keep every trigger.

1. Remove the late part after the early part passed. Measure the mean irreversible early uptake $X$.
2. Admit the whole pulse. Measure individual final uptake $Y$ and the complementary energy $U$ leaving or otherwise accounted for. Infer $S=Y+U$. Compute $\min(Y,aS)$ before averaging.
3. Delay the early part to overlap the late one. Use calibrated mixing to measure coherence, or use the single preset port below. Verify the mode map, phase, attenuation and isolation independently.

Assume arbitrary paired classical fields $A,B$ at the input plane in a common space after a known delay. Include extra dimensions for unmatched components. Write $E=\|A\|^2,L=\|B\|^2,S=E+L$, and $b=1-a$, $0<a<1$. Assume a common past across shutter choices, no external funding, and irreversible capture. Then $0\le X\le E$ and $X\le Y$. Hidden states and random receiver responses are allowed. Hence
$$
 X-\min(Y,aS)\le(E-aS)_+=(bE-aL)_+ .
$$
For a given ensemble, taking all the early light and none of the late light attains equality in an uncapped store. A capacity constraint or measured response curve can tighten the result. The randomizations let us compare means without reading a pulse in incompatible ways.

## Sharp price of imperfect matching

Let bars denote launch means, $c=\mathbb E\langle A,B\rangle$, $t=b\bar E+a\bar L$, $m=b\bar E-a\bar L$. With finite means the maximum possible right-hand mean for these data is
$$
 H=\frac{m+\sqrt{t^2-4ab|c|^2}}{2}.
$$
This is the familiar [two-path duality circle](earlyfringe-protocol.md) after a change of scale. For each wave the vector with coordinates $|bE-aL|$ and the real and imaginary parts of $2\sqrt{ab}\langle A,B\rangle$ has length at most $bE+aL$ by Cauchy–Schwarz. The length of its mean cannot exceed $t$. Use $2z_+=z+|z|$.

**Attainment.** Set $d=\sqrt{t^2-4ab|c|^2}$. Take two types with $bE=(t\pm d)/2$, $aL=(t\mp d)/2$. Use parallel fields with inner product $c$ in each. Give the plus sign probability $(1+m/d)/2$, allowed because $d\ge|m|$. This matches all three data and saturates the bound. For $d=0$ take just the common type. If desired rescale each nonempty type to the same total $\bar S$ and multiply its probability by its original total divided by $\bar S$. All mean quadratic quantities and the mean excess survive. The dark ensemble is trivial.

At $\bar S=1,\bar E=a$, write $k=|c|/\sqrt{ab}$. Then $H=ab\sqrt{1-k^2}$. The usual balanced output fringe contrast is $2\sqrt{ab}\,k$. At $a=.4$ the [90P quantum difference](beforetheend.md) of .076832 exceeds the sharp price for $k>.947373$ approximately. This is a population comparison. At $k=1$ the scaled pair agrees up to a common relative phase almost surely. At $k=0$, random all-early and all-late pulses can copy the shutter data. For any $k<1$, mixing the perfectly matched source with a fraction $1-k$ of those exclusive pulses permits some launches with the entire energy early.

## One interference reading for a finite test

Measure the energy $Z$ at the port with row $(5\sqrt b,-4\sqrt a)/(3\sqrt g)$, where $g=(25b+16a)/9$. It is a unit row, so an ordinary lossless mixer suffices. Swapping 5 and 4 in the **unnormalized** difference gives
$$
 g Z-(bE-aL)=\|4\sqrt b A-5\sqrt a B\|^2/9\ge0.
$$
Thus $\mathbb E[X-\min(Y,aS)]\le g\mathbb E Z$. This test avoids fitting the best phase on the test launches.

For a single photon of energy $Q=\hbar\omega$ with weights $.4,.6$, use the two programmed efficiencies of 90P. The shutter arm mean is $1-e^{-.4}$ and the whole-pulse capped mean is $.4(1-e^{-1})$. A dephased state with real normalized coherence $k$ gives $g\mathbb E Z=ab(41-40k)/9$ by the ordinary projection rule. At full coherence the remaining difference is .050165. No photon is counted twice. At .95 the preset analyzer already costs too much. The sharp population test and the preset test differ.

With an independently guaranteed $S\le1$, take $n=50000$ independent attempts per arm. Use measured ranges $[0,1],[0,a],[0,1]$ and least favorable missing values $0,a,1$. Reject the joint wave and instrument premises if the first mean minus the second minus $g$ times the third exceeds
$$
 .008+\sqrt{(1+a^2+g^2)\log(200)/(2n)}=.02700048\ldots .
$$
This single one-sided Hoeffding test requires independent verification that the total upward bias is at most .008. Include shutter timing, reversible storage, meter offsets, incomplete complementary collection, dispersion, dark events, dead time and non-single-photon contributions. A strict incident ceiling is demanding. The burst example above concerns the population result without that ceiling.

## Check and decision

Run **python3 -B LocalExchange/earlyfringe.py** in the [pinned environment](README.md#replay), seed 90018. A second construction factors the mean field matrix $R=FF^\dagger$ and rotates the columns by the eigenvectors of $F^\dagger\operatorname{diag}(b,-a)F$. Treat columns as probability-weighted fields. The achieved mean excess matched the formula to $10^{-8}$ for three phase and balance choices and 2000 arbitrary vector ensembles. Actual mixtures obey the inequality. The 201-point curves are deterministic. In 20000 independent binomial forecasts per condition, rejection frequency at .98 coherence was .75215 (sampling standard error .0031), with no failed rejection at perfect matching in those forecasts. No data have been taken.

**Decision.** A mean coherence check and simultaneous energy accounting replace the fixed profile. The ability to check the *size* of each pulse is a different requirement. Standard quantum optics predicts the comparison directly and still supplies the unit of action.
