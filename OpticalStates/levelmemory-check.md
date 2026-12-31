# Direct check of the stored words

[Reader](levelmemory.md) · [Proof](levelmemory-proof.md) · [Literature and protocol](levelmemory-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B levelmemory.py
OPENBLAS_NUM_THREADS=1 python3 -B levelmemory_plot.py
~~~

[102 rows](levelmemory-data.csv) enumerate word amplitudes, apply separate local maps, check distinct output columns, balance both energies and take the inner product with the actual prepared vector. Tolerance $10^{-9}$. Direct grids with 200 and 20,000 intervals independently check the one-tick optimum at five weights within $10^{-7}$ on the fine grid. No time steps or random seed. The two-tick example at depth 20 gives 0.7605005356, versus 0.0000008900 when alternate pairs of length coefficients change sign. The same state is used to prepare and test in each variant. Nonuniform three-tick and fully diverted controls are included. The number of memory labels includes the initially empty output basis as needed.

For an experimentally smaller comparison use the one-tick, half-diversion, depth-16 preparation. The formula predicts about 0.5954 return. The [54U one-tick test](portprice-check.md) applies verbatim with the same 8192 independent trials, 1% type I error and assumed 0.01 bias bound. A stronger return than the simple bound can diagnose hidden degeneracy or another failed premise. A low return could reflect phase noise. Verify matched labels, coherent preparation and inverse preparation independently, account for every site output and reject the exhaustive-receipt model if energy is missing. Treat this as an alternative primary design to 54U, or split the error budget for two deployments. No physical trial was made. Classical lists reproduce the receipt frequencies, while a coherent joint projection depends on their amplitudes.
