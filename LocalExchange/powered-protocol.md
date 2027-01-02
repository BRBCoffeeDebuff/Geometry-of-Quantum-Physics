# 84T · Can equal powered channels turn the early lead into a single saturated output?

2 January 2027 UTC · [Source 83838183](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/83838183511d8c7a15be9158e3a147240fdf2144) · [Plan](../RESEARCH_PLAN.md)

## Claim and originality screen

Give each channel the same gain, self-limitation and stronger inhibition of other channels. Seed the activities from [84S](earlyorder.md) once. Ask whether an ordinary autonomous symmetric amplifier can yield one common limiting activity at the correct port, how the selected time depends on the seeds and whether the apparent unit of action survives a change of scale.

* The amplifier is a standard competitive Lotka–Volterra equation. For three channels this is exactly the symmetric May–Leonard system. [Maier](https://doi.org/10.1098/rspa.2012.0693) [§3c, Eqs. (3.27), (3.29)–(3.30)](https://arxiv.org/pdf/1211.5813#page=19) explicitly integrates that case, removing equal growth first. See also the [2021 integrability paper](https://doi.org/10.1016/j.geomphys.2021.104308) abstract, and references to May & Leonard and earlier first integrals in §3c. Treat integrability as prior art. Seek a convenient positive-seed formula including ties in arbitrary dimension.
* [Laraki & Mertikopoulos](https://arxiv.org/pdf/1305.0967#page=2), manuscript Eq. (1.1) and following lines, describe replicator ascent in the Shahshahani metric. [Fukai & Tanaka](https://doi.org/10.1162/neco.1997.9.1.77), published abstract, compare strengths of inhibition in a network with external inputs. [Niiyama et al.](https://doi.org/10.7566/JPSJ.89.014801), [Eqs. (1)–(5), (8)](https://arxiv.org/pdf/1907.12399#page=2), study repeated bandit choice with feedback. These known selection mechanisms need no fundamental quantum effect.
* [Optics Letters 44, 4531](https://doi.org/10.1364/OL.44.004531), [§IV and Fig. 4](https://arxiv.org/pdf/1812.06163#page=4), discuss the two-mode cross-saturation criterion, citing earlier laser work. Their model includes two reservoirs and spontaneous terms. We use the simplest deterministic polynomial competitor without spontaneous input. This is a proposed engineered stage. No identification with that device or with photodetection.
* Searched optical, biological, optimization, integration, collapse and circuit descriptions, following selected references in both time directions. Some access limited to abstracts or previews. Nothing here asserts priority for the equations, their geometry or a way to sample supplied probabilities.

## Registered tests

Use dimensionless detector activities $I_i$ with $\dot I_i=I_i(1-I_i-\beta\sum_{j\ne i}I_j)$ in units of the inverse small-signal growth rate. Use the 1.5 constant pulse of 84S, $I_i(0)=\kappa q_i$, $\beta=2$, $\kappa=1$. Include two and three ports, hold out four and eight, $\beta=1.5,3$, $\kappa=.01,10$. Check ratios, multiple equal maxima, an exactly dark channel, no drive, equal or weaker cross-saturation, a seed imbalance and a growth bias. Measure activity, runner-up to leader ratio, and the first time the ratio is at most .1. Keep unresolved trials. For tied seeds avoid numerical symmetry breaking. Compare time stepping with an independent scalar quadrature or an exact trajectory to $10^{-7}$ for ordinary seeds. Compare a linear detector with common gain and a conventional coherent wave followed by the same classical amplifier. A correct rank at finite time alone cannot count as an exclusive detector record or a universal action.

## Search log

~~~text
symmetric competitive Lotka Volterra winner take all largest initial population exact solution equal competition coefficients
winner take all networks timing symmetric Lotka Volterra rate convergence logarithm largest input time competitive selection Grossberg exact
Lamb equations cross saturation modes switching bistability laser winner competition coupling coefficient greater than 1 seeding
replicator equation identity payoff coordination initial largest exact solution Fisher metric explicit quadrature
multimode laser competition cross saturation winner selection pulse seed symmetrical intensity seeding bistability mode switching
integrable identical competition Lotka Volterra n species general solution equal coefficients Bernoulli parametrization
"cross-saturation" "bistability" microlasers two-mode Lamb equations bistable coupled arxiv
site:arxiv.org winner largest "Lotka-Volterra" symmetric competition winner-take-all winner initial condition multiplicative dynamics
Shahshahani metric replicator equation potential games gradient ascent arxiv theorem Fisher
"Lotka-Volterra" many equal competition coefficients "exact" solution extinction time generalized symmetric initial conditions competitive sum
"winner-take-all" "Lotka-Volterra" equations "winner" competition network larger initial activity symmetric inhibitory
Lotka Volterra equations winner take all symmetric cross-inhibition network winner initial conditions time logarithmic polynomial flows simple symmetric
"mode competition" bistability Lamb equations coupling parameter two mode semiconductor laser arxiv cross saturation Lamb theory cubic coupled amplitude
"May–Leonard" equal coefficients Darboux "solution" explicit symmetric α=β ABC integrability competitive equations
"Lotka-Volterra" "initial" winner-take-all symmetric replicator largest initial analog circuits Fukai Asai hysteretic multistability
"time" "Lotka-Volterra" "initial" winner-take-all mode competition Niiyama followup winner
symmetric Lotka Volterra laser mode competition dominant initial probability Born rule quantum measurement detector model
quantum collapse Born rule nonlinear mode competition initial hidden variables Lotka Volterra classical winner measurement deterministic
site:arxiv.org "integration of three-dimensional" Maier May Leonard equal explicit
site:arxiv.org "May-Leonard" generalized n-dimensional competitive equally interacting coefficients integrable quadratures equal growth Lotka solutions
site:arxiv.org integrable Lotka-Volterra system permutation symmetric n species all to all quadrature homogeneous Darboux all variables
May Leonard Lotka Volterra all permutations symmetric explicitly integrated Maier initial hypergeometric N-dimensional solutions
"symmetric May-Leonard" n-dimensional competitive system general analytic solution N integrals Maier
integrability fully symmetric generalized May-Leonard N-dimensional symmetric system initial conditions Lotka-Volterra Maier "integrable" N
"May-Leonard" "Maier" solutions integrability N dimensional Darboux trees Lotka 2024 all-to-all
"Complete integrability" "May-Leonard" RN Lotka competition explicit formulas symmetric vector fields N 2021
N dimensional Lotka Volterra integrable homogeneous "all" trees superintegrable n-dimensional Lotka systems 2025 solutions particular star tree general explicit solutions
~~~
