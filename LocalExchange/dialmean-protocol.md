# 65D · Can a few very late reports buy a better clock?

31 December 2026 UTC · [Source d13a1739](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d13a17396bec8f7b28b1f8965221b6df64b69dbe) · [Plan](../RESEARCH_PLAN.md)

## Closest work and scope

Keep the [65C](dialdeadline.md) forward delay model, drop the deadline, require all trials and charge each slot of **mean** added waiting time. Test the sharp large-mean product of squared mean delay and combined score shortfall. Distinguish this from the variance. Include unbounded delay distributions and a finite test that retains overflow trials without assuming their mean is known.

* [Kiukas, Ruschhaupt, Schmidt and Werner, Eq. (6)](https://arxiv.org/pdf/1109.5087#page=2), [J. Phys. A](https://doi.org/10.1088/1751-8113/45/18/185301), give the mean absorption time versus energy spread with the Airy constant and absorption probability. [Hall et al., Eq. (6)](https://arxiv.org/pdf/1111.0788#page=3), [PRA](https://doi.org/10.1103/PhysRevA.85.041802), present a phase conjecture. [Berry et al., Eqs. (72)–(78)](https://arxiv.org/pdf/1209.3547#page=11), [PRA](https://doi.org/10.1103/PhysRevA.86.053813), treat the nearest-neighbor recurrence and derive the asymptotic Holevo constant for mean number.
* [Górecki and Demkowicz-Dobrzański, Eqs. (A26)–(A27)](https://arxiv.org/pdf/2107.10863#page=9), [PRL](https://doi.org/10.1103/PhysRevLett.128.040504), use the half-line variational problem in a multiple-phase bound. Take the continuum optimum and the use of an Airy function as prior work. Here the cost is time to a report and the reward includes both a periodic date label and all intermediate pairs. The unresolved step is reduction of that discrete reward to the right continuum coefficient, with a causal attaining device. See [65B's screen](dialwidth-protocol.md) for general phase and number estimates. The search covered later and neighboring work with indexed sources and accessible texts. No priority claim.

## Before running the tests

Compare the positive Airy profile with and without the periodic weights, free discrete optimization at a linear price, and a small late tail. Use $n=4$, then other sizes held out. Refine scale and cutoff separately. Aim for agreement within 5% at a mean of order 200 slots. Independently propagate pair superpositions through the delay mixer to $10^{-9}$ at the smaller laboratory size. Compare normalized classical intensity and one-excitation probabilities.

Use a finite statistic $P+Q-\mathbb E[\min(d,32)]/64$ with $d$ the added delay on single dates only. Derive upper and lower bounds using a cut at 64 sites and check a second cut. For a primary comparison take 100,000 launches per family, seed 65004. Reject for .06 above a safe upper bound with .015 total adverse bias. Test a control given the preparation family. Keep every launch and give an explicit rule for overflows, missed and multiple records. Include independent calibration of timing, source, losses and alignment.

## Search log

~~~text
site:arxiv.org optimal phase estimation bound mean photon number Airy function leading constant Berry Hall number angle Busch sharp Holevo Bessel equation
site:arxiv.org number phase uncertainty positive half-line average number Airy optimal state delay quantum clock average time delay slots resolution
site:arxiv.org sharp time energy inequality detection time linear potential half line Airy constant waiting measurement energy conservation first moment Werner
site:arxiv.org discrete lattice confinement slowly varying periodic background weak electric field half-line ground state effective mass Airy functions finite difference limit
site:arxiv.org optical qudit measure phase and date joint time-bin broadening mean wait time cost Gabor covariant number phase acquisition latency interferometer
site:arxiv.org optimal phase measurement "Airy" mean resource Heisenberg bound quantum clocks 2025 2026 sharp constant Holevo Hall Berry
site:arxiv.org Kiukas Werner "Airy" "arrival time" uncertainty 1.376 half line
site:arxiv.org Berry Hall "Airy" optimal phase estimate number Heisenberg bounds asymptotic techniques optimality Bessel 2012
site:arxiv.org quantum mean energy asymptotic Airy Dirichlet "phase estimation" Hayashi discrete rigorous continuum limit 2024 2025 2026
site:arxiv.org "Airy" "Heisenberg" estimation "phase" optimal constant photonic number Hayashi Wiseman Hall 2026 average number resources Bessel Fourier qudit
site:arxiv.org "Optimal Heisenberg-style bounds" Berry "Asymptotic expansions" Holevo phase Airy function
site:arxiv.org "mean photon number" phase estimation Hall Berry "1.376" mean square error 2025 asymptotic phase estimation 2026 constraints
~~~
