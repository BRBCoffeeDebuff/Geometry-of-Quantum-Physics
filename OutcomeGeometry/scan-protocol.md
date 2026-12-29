# 35D · Can a two-port energy scan close the phase gap?

29 December 2026 UTC · [Source b0a28f4](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b0a28f48cebc36464f435b1255af8b425fee2c03)

At a desired delay $t$, take the minimum action of the difference as already known. Can a balanced splitter, a variable delay and a second splitter, with total energies measured at both ports on separate calibration shots, supply the phase for the coherent translation comparison using only settings in $[0,t]$? Which part needs a separate quantum hypothesis? What if only mean occupation is known?

## Prior work

* [Naylor et al., Eq. 1](https://arxiv.org/pdf/1303.6331#page=2) give the cosine interferogram for a spectral power density. The balanced energy difference is standard Fourier transform spectroscopy. [Yang et al., Eqs. 3–4](https://arxiv.org/pdf/2308.10796#page=2), [Phys. Rev. Lett. 132, 220601 (2024)](https://doi.org/10.1103/PhysRevLett.132.220601), already reconstruct the phase of a nonvanishing dynamical amplitude by integrating the imaginary-time derivative of its log modulus. They consider controlled approximations to nonunitary filtering. The positive-energy translation sign and the directly measured field quantity must be specified separately.
* [34J Eq. 3](../RayGeometry/budget-proof.md) supplies the full coherent overlap at an imaginary-time smoothing depth. [33V](../ActionScale/spectrum.md) already gives the compound Poisson interpretation of the energy law. [35C](span.md) showed why the distance data and a single total energy can fail. Treat the integral and all those ingredients as known. The application is a practical test of how little calibration suffices, including its failure on other sources.
* Searched weak energy, translated coherent states, field autocorrelation, integrated energy, Fourier spectroscopy, quantum phase reconstruction, random delay sampling and later uses of the derivative method. Checked selected preprints and the journal reference. No priority claim.

## Checks

Use a single input of fixed preparation split equally with vacuum. Use the time convention of [35C](span-proof.md). Compare direct energy scans with a number-basis solver at a quarter turn of a single tone and with the two spectra from 35B and 35C at their original delays. Target absolute error below $10^{-7}$ with independently refined quadrature. Test an adversarial line at a grid alias, no delay, vacuum, known bandwidth and randomly sampled delays. Give a variance estimate for ordinary coherent shot noise, including the cost of the high-frequency tail.

For one primary experiment compare a coherent state of mean one and the exact one-quantum state in the same harmonic mode. Use $t=\pi/(2\Omega)$ and compare the quarter-turn plus score for an independent control qubit applying the time translation conditionally to either preparation. Keep every trial. Fix total difference bias .01, one-sided risk .01 per law, and compare equality from the matched scan inputs with the conventional prediction. Include a hidden photon-number mixture as a control. The remaining settings are diagnostics.

## Search ledger

~~~text
n8050  coherent states time shift overlap phase integral of energy autocorrelation intensity Fourier transform spectroscopy imaginary part logarithm weak value generator
n8051  imaginary part coherent light temporal overlap symplectic form autocorrelation electric field integral shift energy delay interferometer phase Fourier transform spectroscopy photon wave functions
n8052  return amplitude phase derivative real weak value Hamiltonian autocorrelation Loschmidt amplitude phase integral spectral distribution coherent states energy shift
n8053  geometric phase coherent state loop optical field symplectic area real wave autocorrelation quadrature energy optical delay shifted pulses
n8054  phase of Loschmidt amplitude real part complex time derivative modulus imaginary time interferometry imaginary time phase reconstruction measured Loschmidt echo Cauchy Riemann
n8055  coherent states overlap phase group delay energy difference pulse temporal shifts weak value geometric phase integrated derivative field correlation
n8056  quantum clock energy autocorrelation phase time shift coherent pulse interference from spectral density dephasing imaginary part response correlation
n8057  site:arxiv.org phase Loschmidt amplitude imaginary time derivative Cauchy Riemann modulus real time evolution phase reconstruction weak value Hamiltonian Loschmidt echo
n8058  site:arxiv.org pulse energy autocorrelation integrated delay phase of coherent state overlap electromagnetic wave symplectic form translation quantum geometric phase
n8059  site:arxiv.org coherent states electromagnetic fields inner product photon number time shifts relative phase from energy autocorrelation Michelson integrals quadratures
n8060  site:arxiv.org coherent state Loschmidt echo phase imaginary part cumulant spectral function energy autocorrelation integral time derivative emission coherent state displacements bath
n8061  site:arxiv.org log phase derivative time translation energy weak value pre and post state real part Hamiltonian geometric phase coherent state
n8062  site:arxiv.org interferogram delay autocorrelation energy Fourier spectrometer formula pulse intensity difference minus electric field correlation phase spectroscopy positive frequencies
n8063  site:arxiv.org temporal phase of photon coherent states overlap reconstruction classical waves delay speed of light quantum phase observer Lorentz symplectic inner product
n8064  "Loschmidt amplitude" "imaginary time" phase reconstruction Cauchy Riemann quantum computer Yang real time modulus experimental measurement
n8065  site:arxiv.org extracting phase Loschmidt amplitude without controlled evolution quantum computers imaginary time Yang phase gradient phase integration modulus
n8066  site:arxiv.org "Loschmidt" Cauchy-Riemann phase estimation imaginary time quantum magnitude phase functions
n8067  site:arxiv.org optical pulse Michelson Fourier transform spectroscopy measured energy integrated interferogram correlation electric fields intensity delay interferometry
n8068  site:arxiv.org real part weak value energy derivative phase complex amplitude slope weak Hamiltonian Pancharatnam evolution
n8069  site:arxiv.org positive frequency radiation coherent states overlaps symplectic area energy flux scalar product frequency inverse photon number delay integral energy wave
n8070  site:arxiv.org coherent states photodetection energy weighted interferogram phase delay spectrum Fourier transform spectroscopy shot noise calibration coherent states overlaps imaginary part
n8071  FTIR interferogram balanced two outputs power difference integrated spectrum cosine Fourier transform spectrometer Michelson equation signal as function of OPD
n8072  site:arxiv.org balanced Fourier transform spectrometer dual output Michelson detector difference intensity cosine interferogram power spectral density equation
n8073  random delay sampling Fourier transform spectroscopy Monte Carlo random sampling interferograms quadrature aliasing high frequency spectral phase integral estimator
n8074  site:arxiv.org coherent state phase tomography difference of energies interferometer coherent state time translated classical pulse overlaps interference fringes autocorrelation
n8075  site:arxiv.org optical phase of coherent state overlap real imaginary weak value photon energy expectation difference shifted Hamiltonian integrated Loschmidt
n8076  site:arxiv.org follow up Yang real imaginary time phase estimation Loschmidt amplitude ancilla free 2025 Cauchy Riemann phase gradient direct measurements
n8077  direct measurement inner product phase coherent light time autocorrelation unwrapped phase energy total field two arms phase space optical displacement integration photon number real part
n8078  site:arxiv.org Monte Carlo quantum phase estimation random time energy expectation state overlap real imaginary time integrals conditional phase
~~~
