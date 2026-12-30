# 44Y · What delay is required to sort every tooth of a frequency comb?

30 December 2026 UTC · [Source 542af8e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/542af8e872c1214c0182ab55bfb1f08cdd2c3f24) · [Plan](../RESEARCH_PLAN.md)

## Before the calculation

Remove the imposed integer clock step of [44V](fastring-proof.md) and impose a repeating **assignment** of tones to ports. Use the reference of [44X](lastwave-proof.md) with adjacent angular frequency difference $\Omega$ and integer detuning. For a single incident mode and $N$ outputs assume finite vector measures in $[0,B]$, contraction everywhere, and perfect power in port $n\bmod N$ at every integer $n$. Ask for the least span, freedom of the powers between marks at small excess span, first failure, and which information survives a finite calibration. No prescribed output phases, group delays or periodic response of the device.

* [Published optical Fourier circuit](https://doi.org/10.1109/JLT.2015.2476821), [manuscript Eqs. (2)–(3), Fig. 5](https://arxiv.org/pdf/1501.05517#page=3) explicitly gives the $N$ taps separated by $1/(N\Delta f)$ and perfect carrier separation, with a passive interferometer example and overlap restrictions for finite symbols. Compare the [optical FFT implementation](https://pubmed.ncbi.nlm.nih.gov/20588779/), [41I §2](halftime-protocol.md) and its even/odd interleaver reference. The sorter construction is prior work.
* [Priyanka and Selvan, manuscript §1, Eq. (1.2)](https://arxiv.org/pdf/2402.08977#page=2) survey derivative sampling, including Fogel, Jagerman, Linden and Abramson, refs. 13, 20 and 26. At twice the usual frequency radius one can use function and derivative samples. Check hypotheses at critical density for bounded periodic powers with spectral atoms. Compare [Carneiro, Littmann and Vaaler, end of proof of Theorem 1, (3.9)](https://arxiv.org/pdf/1008.4969#page=15), [published](https://doi.org/10.1090/S0002-9947-2013-05716-9) on entire interpolation with different decay.
* [44V's screen](fastring-protocol.md) includes the minimum mean-energy clock [Margolus and Levitin, Eqs. (13)–(15)](https://doi.org/10.1016/S0167-2789%2898%2900054-2). Recheck any apparent novelty against ordinary Hermite sampling, spectral support and existing optical designs. Search included subsequent work on sorting, sampling and optical Fourier demultiplexing. Abstracts, indexed excerpts and public manuscripts. No claim of priority or of a new sampling theorem.

## Frozen comparison

1. Compare the normalized discrete Fourier device to every passive column with the same exact assignment. Hold out the half-spacing tone. Try unequal delays, internal output modes, an extra path, loss and a finite train of calibration tones. Distinguish continuous-tone readings from a spectrum obtained with time gating. Seek an exact bound and next possible shape change, including equality.
2. Use $N=2,3,4,5,8$ and test the interpolation constraints independently by solving real linear systems on several finer time lattices. Check the first rank loss, a passive counterexample, conservation and endpoint errors at $10^{-8}$ tolerance. Distinguish the ranks of linear constraints from actual passive solutions. Use a direct arm simulation, not an intensity formula alone. Treat finite calibration and unequal gains as possible failures.
3. At three ports compare a perfectly calibrated short device against one explicit competing circuit at the first failing duration. Use $x=1/2$, input-normalized port zero, .005 bias, midpoint, size and miss below .01. This tests specified devices. Record whether finite observations alone can justify the whole-comb claim. Ordinary interference and a one-excitation measurement with the usual probability rule are the baselines.

## Queries

~~~text
1 optical N port frequency interleaver minimum differential delay perfect routing DFT cyclic arrayed waveguide grating diffraction conditions lossless
2 passive optical FIR interleaver periodic comb filter minimum order lossless DFT filter bank uniform samples Nyquist frequency zeros
3 quantum time frequency sorting discrete Fourier transform cascaded interferometers frequency bins minimum duration mode sorter
4 optical deinterleaver frequency modes Fourier multiport perfect sorting minimum delay quantum frequency bin
5 Bernstein space zeros twice integer lattice sampling Hermite uniqueness Fourier transform finite measures periodic spectrum derivative Shannon
6 site:arxiv.org Nyquist Hermite double sampling bandlimited function reconstruction first derivative formula critical density
7 site:arxiv.org optical frequency interleaver demultiplexer cascaded Mach Zehnder Fourier transform delay line cyclic
8 site:arxiv.org multiple sampling bandlimited functions derivative Bernstein space Hermite Vaaler interpolation sampling time
9 site:arxiv.org 'derivative sampling' Shannon sampling rate derivatives entire functions Hermite sampling Vaaler interpolation cardinal functions
10 site:arxiv.org 'frequency' optical Fourier transform demultiplexer cyclic N frequency routing optical interleaver passive delay DFT OFDM all optical demultiplexing
11 optical discrete Fourier transform interleaving OFDM frequency separation cascaded delay interferometers sinc time delay AWG Healy
12 site:arxiv.org frequency demultiplexing delay optical discrete fourier transform OFDM all-optical sampling sinc bound minimum
13 site:arxiv.org Fourier interpolation extremal entire functions Vaaler values derivatives integers entire exponential type 2pi sine square Beurling formula Carneiro
14 site:arxiv.org OFDM QKD passive ODFT Bahrani optical delay frequency subcarriers DFT subsequent
15 site:arxiv.org Fourier minimum time N orthogonal states bandwidth Margolus finite duration equally spaced
16 site:arxiv.org Hermite sampling derivative interpolation exponential type sine square formula bandlimited function f'(n) Vaaler integers 2π Littmann
17 time domain discrete Fourier transform optical demultiplexing interferometer all optical OFDM DFT delay 4 Suzuki Hillerkuss 2010 passive 2024 review
18 "Optical" Nyquist interpolation "sinc" optical DFT demultiplexer delay line comb filters power minimum delay theorem sampling perfect separation
~~~
