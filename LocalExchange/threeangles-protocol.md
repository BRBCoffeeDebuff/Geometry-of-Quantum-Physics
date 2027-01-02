# 85O · Do three rotation angles suffice, and could any two levels match them?

2 January 2027 UTC · [Source 0336e10f](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/0336e10f41f0a284d16cc61e61745b525f5246e8) · [Plan](../RESEARCH_PLAN.md)

## Prior work and claim

* [Naceur et al., preprint, Thm. 4](https://arxiv.org/pdf/2512.17713#page=9) discuss shifting approximate matrices to obtain valid upper bounds. [Earlier exact rounding, Appendix A](https://arxiv.org/pdf/1411.3024#page=22), [published](https://doi.org/10.1017/S0963548314000820), and the repository's [65C rational checker](checks/deadline_bound.py) provide precedents. A primal and dual bound checked by rational arithmetic is standard methodology.
* [Number-selective control](https://doi.org/10.1103/PhysRevLett.115.137002) conditions phase gates on Fock level. [Single-shot microwave counting, p. 3](https://arxiv.org/pdf/2010.04817#page=3), [published](https://doi.org/10.1103/PhysRevA.103.023705), extracts occupation bits in succession. These are related operations, not demonstrations of the required two-deadline receiver. See also the [85N literature screen](softalarm-protocol.md). Public preprints, selected papers and abstracts. No priority claim.
* This is a follow-up using the already observed profile in [85N](softalarm.md). The question is whether three distinct values of a number-diagonal early yes effect suffice to approach the phase limit at $\mu=1/4,\eta=3/5,s=1/2$, and whether **any** two distinct values suffice. One reported bit throughout. Count probabilities on the number basis, with no claim about elementary gate counts, non-diagonal spectra or detector hardware.

## Registered checks

Fix $e_1=.44625$, $e_{j\ge2}=1$, choose $e_0$ to enforce the exact early contrast. Compare the original two-level probe and the unrestricted phase maximum. Aim for exact rational lower and upper bounds separated by less than $10^{-6}$. Use full input photon tails, test a separate shorter cutoff, verify the certificate without optimizer or numerical linear algebra and deliberately invalidate a matrix. For the two-level impossibility seek an elementary one-photon bound, including arbitrary assignments of values to occupations. Include a single experimental decision rule tolerant of small early score errors.

## Search log

~~~text
site:arxiv.org rigorous rational solution certification semidefinite program quantum measurement eigenvalue rational dual upper bounds matrix positive exact arithmetic rounding
site:arxiv.org exact rational bounds quantum state discrimination semidefinite programming interval arithmetic rigorous certificate quantum information
site:arxiv.org "rounding" semidefinite programming exact certificates rational arithmetic interior point rounding Cohn de Laat Leijenhorst
site:arxiv.org quantum key optimal measurement information disturbance dual bound rigorous numerical reliable rounding generalized hypothesis testing matrix operator inequality explicit certificate
site:arxiv.org optimal measurement sequential measurement unsharp photodetection early vacuum one two photon thermal state controlled number selective qubit rotations
site:arxiv.org cavity number selective qubit rotation "SNAP" weak measurement vacuum one number partition arbitrary conditional measurement photons
site:arxiv.org number selective microwave cavity single photon qubit controlled rotations photon number resolving repeated nondemolition measurements arbitrary binary partition
~~~
