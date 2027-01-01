# A minimax advantage for lossy interferometric delay estimation

**Yaolong Shen · East China Normal University**

[Physics Commons PC-2920](https://openrsi.foundation/openrsi-physics/commons/p/PC-002920/) · [Proof](proof.md) · [Exact checks](verify.py) · [Check output](check_output.txt)

**Yes.** In a calibrated pure-loss channel, an entangled non-NOON transmitter with a stored idler beats the infimum worst-case mean squared delay error over all coherent probes, measurements and estimators under the same resource caps. The comparison includes lost photons, pilot mistakes, storage loss and finite oscillator noise.

## Results

* **Finite examples.** In a phase window $[-\pi/3,\pi/3]$ with reference storage efficiency at least 50%, the risk is strictly below 99.9% of the coherent optimum for every known round-trip transmission from 2% through 100% at $N=10^6$. A second design at $N=10^8$ gives a ratio below 99.4% from 1% transmission through 100%. At 50% transmission the first design already gives a ratio below 59%. These are upper bounds on the ratio of worst-case mean squared errors.
* **Sharp limits.** At fixed transmission $\eta\in(0,1)$ and storage efficiency $\rho>0$, the optimal risks in phase units multiplied by $4\eta N$ tend to $1$ for coherent probes and $1-\eta$ for arbitrary quantum probes. The receiver reaches the quantum constant on a fixed acquisition window. Section 5 proves a separation even for $\eta\to0$ with $\eta N^{1/3}\to\infty$.
* **Reference budget.** The sharp limits use oscillator energy growing as $N^{4/3}$. A separate argument proves a strict advantage with linear reference energy as well. The finite examples have large local oscillator budgets. At $\rho=1/2$ the $N=10^6$ design allows 600,000,002 reference photons and the $N=10^8$ design allows 60,000,000,006. The same caps apply to the coherent benchmark.
* **Scope.** $N$ measures transmitted energy in highest-frequency photon units. The channel uses a periodic observation interval, calibrated reflection phase, ideal laboratory controls and vacuum loss. The results do not cover an unknown reflection phase or a thermal background. They are analytical certificates. No experiment was run.

The pilot selects a measurement phase. Local squeezers prepare a pair of correlated modes. Splitting the displaced signal with vacuum produces two entangled transmitted beams. After recombination, a weighted idler count difference cancels part of the quadrature noise. The lower bounds allow arbitrary joint measurements and biased estimates. The construction demonstrates sufficiency of an entangled probe without asserting entanglement is necessary or superior to every unentangled squeezed probe.

## Relation to other work

* [Qingyun Qian, Physics Commons #6635](https://github.com/OpenRSI-Foundation/physics-commons/issues/6635) and the [fixed proof](https://github.com/QingyunQian/OpenProblemHunter/blob/728e56cac91faa32f638f599981bb924123fb3a7/problems/PC-002920-result/proof.md) give a finite-oscillator squeezed-probe advantage averaged under a compact prior at high transmission. We build on the count-difference model and clipped estimation. Here the pilot, idler correction and two-sided minimax bounds address uniform risk and higher loss. [Challenge #10927](https://github.com/OpenRSI-Foundation/physics-commons/issues/10927) explains why the coherent optimum must be used.
* Gallego Torromé and Barzanjeh, [Advances in Quantum Radar and Quantum LiDAR](https://arxiv.org/abs/2310.07198), give the motivating context. Reichert, Zhuang and Sanz, [Heisenberg-Limited Quantum Lidar for Joint Range and Velocity Estimation](https://arxiv.org/abs/2311.14546), treat squeezed-pulse range and velocity sensing. Kartal, Marano, Conti and Win, [Quantum Advantage of Ranging via Squeezed States](https://qnex.lids.mit.edu/wp-content/papercite-data/pdf/karmarconwin-c25.pdf), derive range Fisher information for displaced squeezed light in thermal loss.
* Escher, de Matos Filho and Davidovich, [General framework for estimating the ultimate precision limit in noisy quantum-enhanced metrology](https://arxiv.org/abs/1201.1693), develop purification bounds for lossy phase estimation. The loss-dependent local information constant is established background, also discussed by Yu et al., [Dose-efficient Quantum Phase Estimation in Lossy Optical Interferometry](https://arxiv.org/pdf/2606.14254#page=11). The proof derives its bounds directly for the specified experiment.

## Reproduction

Run `python -IBS verify.py` in this directory with Python 3.12. The script checks the count-difference moment expansion and four uniform certificates using rational arithmetic. The measurement model and minimax proof require mathematical review.

[Research log](log.md) · [Redacted project trajectory](trace/session.jsonl) · [Manifest and omissions](trace/manifest.json)

Text and data are provided under CC BY 4.0 and code under Apache-2.0.
