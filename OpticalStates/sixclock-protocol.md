# 51Z · Can two readout settings test for one prior record without assuming any symmetry of that record?

30 December 2026 UTC · [Source d54a940](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d54a940727e15b290f055a4628995d96c1b439fe) · [Plan](../RESEARCH_PLAN.md)

## One finite comparison

Keep [51W](triplet-proof.md) phase orders 0, 1, 2, nominal amplitudes $(3,\sqrt6,1)/4$. Choose one of six equally spaced true phases, and independently choose an instrument setting bit $b$. The reader reports a symbol $j=0,1,2$ before the possible opposite pair is disclosed. Fix its meaning to the angle $2\pi j/3+\pi b$. Count a mistake if that angle is closer to the wrong member of the pair. Compare a receiver that interferes after learning the setting with **any** setting-independent earlier POVM followed by setting-dependent classical processing. No bound on prior memory size, no covariance of the record. Include all events.

## Closest literature

* [Carmeli, Heinosaari and Toigo, Thm 1](https://arxiv.org/pdf/1804.09693#page=5), [PRA](https://doi.org/10.1103/PhysRevA.98.012126), compare prior and posterior discrimination and compatibility. Their [PRL, Thm 2](https://doi.org/10.1103/PhysRevLett.122.130402) treats witnesses in general. [Experimental qubit comparison](https://doi.org/10.1088/2058-9565/ac4e6f) and [incompatibility robustness](https://doi.org/10.1088/1367-2630/ab5020) establish the wider setting. This is an application with a fixed three-order orbit, a six-angle prior and scored symbols, not a claim to the general witness principle.
* [Mutually unbiased basis certification](https://doi.org/10.1103/PhysRevA.99.032316) concerns different pairs of measurements and assumptions. The two Fourier bases here are not mutually unbiased. [51W–Y](halfturn-protocol.md) give the instrument and the half-turn context. Check if the score can be derived without assuming covariance or invoking the full triangle optimization. Coverage limited to indexed or accessible material.

## Predeclared checks

Test exact sharpness by explicit separate and common readouts, including a six-outcome trial and direct phase enumeration. Independently compare the short proof with a minimal semidefinite dual certificate on the specified state. Check a phase-independent random symbol, a free exact phase label and loss. Use the [51W noise parameters](triplet-protocol.md) with all no-click and multiple-click gates assigned a uniform symbol. This stand-alone design requires at least 98% weight of the appropriate three-order source under the common-record null and no more than 0.003 additional advantage due to preparation and setting imperfections. Verify a conservative 0.14 floor before using it. One fixed setting mixture, 3000 independent trials. Use the largest lower tail cutoff of size at most 0.025 at 0.14, reserving 0.025 for calibration. Sensitivity at 85%, 95%, 98% efficiencies, with 95% primary, absolute tolerance $10^{-8}$ for independent calculations. Do not combine with prior experimental proposals without multiplicity adjustment.

## Queries

~~~text
1 compatibility witness two qutrit Fourier measurements rotated phase operators half turn tritter noise discrimination measurement incompatibility delayed choice guessing prior information
2 site:arxiv.org joint measurability quantum trine antitrine incompatible measurements phase shifted Fourier qutrit robustness two tritter mutually unbiased unequal pair experimental witness measurement simulability
3 site:arxiv.org discrimination with post-measurement information qutrit pair of Fourier bases general compatibility game non mutually unbiased states interferometer energy witness
4 site:arxiv.org qutrit compatibility robustness rank one projective measurements symmetry phase shift experimental incompatibility witness qudit measurements two settings joint measurability eigenvectors
5 site:arxiv.org quantum phase metrology incompatibility discrimination phase rotated projective measurement complementary clock source postmeasurement information witness calibration 2026
6 site:arxiv.org state discrimination postmeasurement information trines hexagon equatorial qubits qutrit two settings three effects compatibility polygon cosine optimal winning probability 2026
7 site:arxiv.org incompatibility of two measurements qutrit phase shift half step rotated Fourier basis robust verification two qutrit PVM pair witness guessing game optical tritter three dimensional quantum random access code
8 site:arxiv.org three-outcome qutrit incompatibility witnesses robustness measurements Fourier bases with postmeasurement information 6 states semi-device-independent hexagon
9 site:arxiv.org postmeasurement information equatorial six states half step Fourier phase two bases optimal state discrimination prior cyclic symmetry single measurement Carmeli 2025 2026
~~~
