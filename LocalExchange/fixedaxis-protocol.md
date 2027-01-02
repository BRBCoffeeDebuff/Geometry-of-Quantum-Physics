# 85R · Which occupation responses can a fixed dispersive coupling produce in one turn?

2 January 2027 UTC · [Source 41cbeb36](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/41cbeb36f0545db2f6ab64b16f6dca7f1c5a0bd3) · [Plan](../RESEARCH_PLAN.md)

## Closest results and question

Fix the occupation coupling along one axis for dimensionless time $2\pi$. Start on its first eigenstate and read population in the other. Allow only a common transverse drive $u(t)$ with $\int |u|^2dt<\infty$. No instantaneous kicks. Ask whether the transition probabilities $p_j$ on **all** nonnegative integers are achievable exactly if and only if their sum is finite. Try to bound the required squared drive using those probabilities. Apply to the no probabilities in [85P](saturation.md). This extra restriction is absent in [85Q](numberturn.md).

* [Shepelsky et al., assumptions (i)–(ii) and Theorem 2.6](https://arxiv.org/pdf/1907.01331#page=12), [IEEE Trans. Communications](https://doi.org/10.1109/TCOMM.2020.2973265), recover compactly supported drives for prescribed scattering coefficient $b$ with compact Fourier support and $|b|<1$ on the real axis. The two-entry example can already be handled via two sinc amplitudes in quadrature and this theorem for integrable controls. Their hypotheses prescribe a complex continuum amplitude, with a strict gap to unit modulus. [Vaibhav](https://doi.org/10.1088/1751-8121/aad9ab), [Theorem II.6](https://arxiv.org/pdf/1806.03877#page=4), relates smoothness and support.
* [Magland, Theorems 1.7.1 and 1.7.3](https://arxiv.org/pdf/0903.4363#page=13), thesis on arXiv, gives the continuous and discrete energy identities. See also the [published pulse synthesis article](https://doi.org/10.1016/j.jmr.2004.09.022), [earlier optical communications application](https://doi.org/10.1109/ECOC.2017.8346231) and the polynomial synthesis in the [85Q screen](numberturn-protocol.md). [Asymptotic ensemble stabilizability, Theorem 1](https://arxiv.org/pdf/1704.02822#page=6), arXiv version, concerns limiting stabilization, a different task.
* The proposed distinction is a direct lattice criterion for populations alone, including exact unit samples, with a single fixed-width coupling and an ordinary square-integrable drive. Search included neighboring terms in MRI, optical communications, ensemble dynamics and signal processing. Only selected texts and cited versions checked. A failure to find an identical formulation implies no priority.

## Registered checks

Compare freely rotating axes, ideal instantaneous pulses followed by free detuning, and a simultaneous finite drive. Construct pulses from the finite interpolating polynomials or give an obstruction. Check the rounded 85O profile, a unit transition at one occupation and a slowly decaying or constant negative control. Refine the time mesh separately from the observed photon range. Seek below .001 maximum probability error on 0 through 12 for the two-entry target at a sufficiently fine mesh and agreement of hard pulses within $10^{-7}$. Check the energy inequality and a broken control. The continuous theorem requires a proof independent of this convergence test. A phase-spread cost alone supplies neither a discrete input nor a bit readout.

## Search log

~~~text
site:arxiv.org control qubit Bloch equation inverse scattering pulse synthesis prescribed magnetization compactly supported selective excitation exact minimum energy Epstein Magland
site:arxiv.org quantum signal processing pulse design minimum energy sum angle squared nonlinear Parseval identity phase parameters
site:arxiv.org exact ensemble Bloch control inverse scattering pulse construction time compact support RF minimum energy hard pulse limit bounded power
site:arxiv.org continuous quantum signal processing pulse synthesis Fejer Riesz limit weak compactness minimal energy square integrable controls scattering
site:arxiv.org qubit frequency selective excitation prescribed populations RF pulse Shinnar Le Roux minimum energy discrete continuous limit frequency detuning exact
site:arxiv.org "quantum signal processing" "nonlinear Fourier" energy bounded L2 convergence phase angles continuous root
site:arxiv.org entire compactly supported inverse scattering SU(2) nonlinear Fourier Paley Wiener pulse design prescribed b bounded
site:arxiv.org "energy" "pulse" inverse scattering MRI hard pulse continuum limit Magland Epstein Bloch
"Magland" "minimum energy" discrete inverse scattering pulse design hard pulses energy trace formula support
"nonlinear Fourier transform" "compact support" inverse scattering b modulation bandlimited potential SU(2) duration Vanish exactly
"b-modulation" signals finite duration spectrum time limited root raised cosine nonlinear finite Fourier transform pulse
site:arxiv.org "nonlinear Fourier" compact support "b-modulation" finite duration  nonlinear Schrodinger signal time limited
site:arxiv.org "nonlinear Fourier" inverse scattering focusing compact support pulses "b" Paley Wiener root time limited inverse theorem
"minimum energy" "selective" compact support MRI inverse scattering real line theorem MRI pulse Epstein nonlinear Fourier bounded support
"Nonlinear Fourier spectrum characterization of time-limited signals" doi Shepelsky
"b-modulation" "sinc" subcarrier orthogonality energy duration compact support nonlinear Fourier inverse scattering
site:arxiv.org "b-modulation" sinc "energy" time limited NT proposed signal peak
"Nonlinear Fourier spectrum" b modulation finite energy bounded spectrum compact support SU(2) inverse Fourier theorem L2 2026
"Bloch" "interpolation" exact control all integer frequencies spin ensemble square summable discrete frequencies pulse design prescribed magnetization
"quantum ensemble" detunings "integers" exact simultaneous controllability countably many two-level lattice exact bilinear Schrödinger
nonlinear Fourier transform sampling theorem SU(2) Paley Wiener b modulation arbitrary sequence discrete samples interpolation bounded energy
"interpolation" "b-modulation" samples sinc signal inverse scattering bounded transmission equal spacing nonlinear frequency multiplexing
site:arxiv.org exact control of ensemble "countable" Bloch equations stabilizability spins frequencies
"exact controllability" "Bloch" infinite spin ensemble discrete frequency spectrum interpolation sparse set
~~~
