# Minimax delay estimation with a stored entangled idler and finite local oscillators

## Result

For PC-2920 the answer is yes in the calibrated, pure-loss interferometer specified below. Write $\theta=\Omega(\tau-\tau_0)$ for the unknown round-trip delay relative to a known nominal value, in phase units at the highest available angular frequency $\Omega$. Take worst-case ordinary squared error over $|\theta|\le a$. For every fixed round-trip power transmission $0<\eta<1$ and fixed reference-storage power efficiency $0<\rho\le1$, the optimal coherent and quantum risks obey

$$
\lim_{N\to\infty}4\eta N\,\mathcal R_{\rm coh}(N)=1,\qquad
\lim_{N\to\infty}4\eta N\,\mathcal R_{\rm q}(N)=1-\eta .
$$

Here $N$ is the transmitted mean energy in units of $\hbar\Omega$. Both limits use the same bandwidth, observation interval, prior window and reference budget. The limits take $R=N^{4/3}$ and $J=(N^{1/3}-1)/4$ in the reference cap of Section 1. The upper bound uses an entangled signal and retained idler, a coherent pilot, balanced beam splitters, finite coherent local oscillators and photon counting. The two transmitted main beams are themselves entangled. A lower-frequency pilot allows the window to span multiple carrier cycles. For a finite example at a single carrier, $N=10^6$, $a=\pi/3$, $1/50\le\eta<1$ and $1/2\le\rho\le1$, the receiver's worst-case risk is less than $0.999$ times a lower bound on the coherent optimum.

The delay risks are these phase risks divided by $\Omega^2$. For range $c\tau/2$ multiply the delay risks by $c^2/4$. The protocol returns an estimate on every trial.

## 1. Channel and equal resources

Fix a positive integer $K$ and an observation period $T$ for a periodic multitone interferometer. Use a finite, fixed set of orthogonal modes with frequencies $\omega_j$ on the $2\pi/T$ grid, in a fixed band with $0<\omega_j\le\Omega$. Include a pilot at $\Omega/K$ and two distinct main modes at $\Omega$. For $K=1$ use three orthogonal modes at $\Omega$, for example three spatial modes with identical delays and transmissions. For example one can take $T=4\pi K/\Omega$ and include all positive harmonics through $\Omega$. These choices stay fixed as $N$ grows. Choose $0<a<K\pi/2$ and $\tau_0>a/\Omega$.

The signal undergoes one parallel use of the delay channel. In a convention with positive phase for delay, after a known phase correction its mode transformation is

$$
a_j\longmapsto\sqrt\eta\,e^{i w_j\theta}a_j+\sqrt{1-\eta}\,v_j,
\qquad w_j=\omega_j/\Omega ,
$$

where the $v_j$ are independent vacuum modes. There is no extra unknown reflection phase. This model measures the periodic steady-state phase response over one period, with no time-of-arrival cue from a pulse edge. All transmitted modes, including the pilot, are prepared before observation. Both sides may use arbitrary joint readout and feed-forward at the receiver. The main returns and stored idler can wait in an ideal local delay line during the pilot readout. This adds the same available fixed processing interval on both sides and no further target exposure. All optical losses are the specified channel and storage losses. The optical elements and counting detectors at readout are ideal.

The signal budget is $\sum_j w_j\langle a_j^\dagger a_j\rangle\le N$. Both sides also have the same local reference modes, with two oscillators and an idler at $\Omega$ and one oscillator at $\Omega/K$. Each stored mode undergoes independent vacuum loss with transmission $\rho$. In units of $\hbar\Omega$ the initial reference energy cap is

$$
\mathcal B_N=(2+1/K)R/\rho+J .
$$

In the construction each oscillator starts with $R/\rho$ mean photons and arrives with $R$. The idler enters storage with $J$ mean photons, computed below **after** phase-sensitive amplification. Storage costs are therefore charged even for the amplification. This is a mean optical energy comparison. As usual in the ideal optical model, laboratory control electronics, phase settings and state-preparation apparatus are available equally to both sides. The comparison does not price pump work or impose a peak-power limit.

The source locks the relative preparation phases, including the squeezing axes and oscillator phases. The measurement uses only the three stored oscillators as optical references. A common unknown phase rotation at each frequency, applied to all modes at that frequency after preparation, leaves the measured statistics unchanged. The loss channels are phase covariant and every beam splitter and phase shifter used in readout conserves total photon number at its frequency, as do the final count measurements. This also holds with settings chosen from earlier counts. Hence one may average over such phase rotations without changing the achieved risk. In the lower bounds we even grant the receiver the preparation phase convention.

For each class take the infimum of the supremum over $|\theta|\le a$ of $\mathbb E_\theta(\widehat\theta-\theta)^2$. The coherent class allows any multimode coherent signal in the band, any independent reference, and random mixtures with a retained classical record and reference state depending on that record. Its energy need only obey the cap on average. This includes arbitrary positive mixtures of coherent signals with classical side information. The quantum class permits general joint input states of the signal and retained systems under the same caps. Both classes allow biased, randomized estimators.

## 2. Lower bounds for every measurement

We give the integrated squared-error argument so the bounds apply directly to this finite window. Suppose the observed experiment can be realized by measuring a differentiable unit vector $\Psi_\theta$ in a larger space, allowing the measurement to ignore inaccessible systems. Write

$$
p(\theta)=a^{-1}\cos^2(\pi\theta/(2a)),\qquad
J_a=\pi^2/a^2 .
$$

Clip the estimate to $[-a,a]$, which can only decrease the loss. Let $E(dz)$ be the resulting POVM, including all data processing, with first moment $A=\int zE(dz)$. For every vector $u$,

$$
\|(A-\theta)u\|^2\le\int(z-\theta)^2\langle u,E(dz)u\rangle.
$$

Indeed, bound $\langle v,(A-\theta)u\rangle$ by Cauchy–Schwarz for the positive operator measure and take the supremum over unit $v$. With $u_\theta=\sqrt{p(\theta)}\Psi_\theta$, integrate the derivative of $\langle u_\theta,(A-\theta)u_\theta\rangle$. The boundary terms vanish, giving

$$
1=2\operatorname{Re}\int_{-a}^{a}\langle u_\theta',(A-\theta)u_\theta\rangle\,d\theta .
$$

Cauchy–Schwarz and $\operatorname{Re}\langle\Psi_\theta',\Psi_\theta\rangle=0$ give the bound on the prior-averaged risk, and hence on worst-case risk,

$$
\mathcal R\ \ge\
\left[J_a+4\int_{-a}^a p(\theta)\|\Psi_\theta'\|^2\,d\theta\right]^{-1}.
$$

Here $4\int|(\sqrt p)'|^2=J_a$. The argument uses no local unbiasedness or asymptotic efficiency assumption.

**Coherent probes.** For a fixed amplitude vector $\beta$, the returned modes are coherent with amplitudes $\sqrt\eta\,e^{iw_j\theta}\beta_j$. Multiply their state vector by the irrelevant global phase that subtracts the mean of the generator $\sum_j w_j\widehat n_j$. Independent Poisson number statistics yield

$$
\|\Psi_\theta'\|^2=\eta\sum_j w_j^2|\beta_j|^2
\le\eta\sum_j w_j|\beta_j|^2 .
$$

Any independent retained system can be purified without a derivative contribution. For randomly chosen amplitudes, condition on the record, average the resulting **prior-averaged** risk bounds and use convexity of $x\mapsto1/(J_a+4\eta x)$. This already grants knowledge of the randomization to the receiver. Thus

$$
\mathcal R_{\rm coh}(N)\ge (4\eta N+J_a)^{-1}.
$$

**General probes.** Purify the joint input and write it as $\sum_{\mathbf m}|\mathbf m\rangle|r_{\mathbf m}\rangle$ in the signal number basis. The squared norms of the unnormalized reference vectors are the input number probabilities. In the loss dilation, conditioned on $\mathbf m$, let $\ell_j$ be independent binomials with parameters $(m_j,1-\eta)$. A purification of the observed state before reference attenuation is

$$
\sum_{\mathbf m,\boldsymbol\ell}
\sqrt{\Pr(\boldsymbol\ell\mid\mathbf m)}
\,e^{i\theta G(\mathbf m,\boldsymbol\ell)}
|\mathbf m-\boldsymbol\ell\rangle|\boldsymbol\ell\rangle|r_{\mathbf m}\rangle,
\qquad
G=\sum_j w_j\left(m_j-\frac{\ell_j}{1-\eta}\right).
$$

Relative to phase before loss this applies a phase only to the discarded loss modes. Reference attenuation can be included in the measurement. The two displayed number registers jointly determine $\mathbf m,\boldsymbol\ell$, so distinct branches are orthogonal. The conditional mean of $G$ is zero and its conditional second moment is $\eta\sum_j w_j^2m_j/(1-\eta)$. Averaging gives $\|\Psi_\theta'\|^2\le\eta N/(1-\eta)$. This finite second moment also justifies norm differentiation by dominated convergence even with unbounded input photon number. Therefore

$$
\mathcal R_{\rm q}(N)\ge \big[4\eta N/(1-\eta)+J_a\big]^{-1}.
$$

## 3. Finite oscillators and estimation of the coarse phase

Use the quadratures $Q=b+b^\dagger$ and $P=(b-b^\dagger)/i$, each of vacuum variance one. For a mode $b$ and an independent oscillator $l$ of coherent amplitude $i\sqrt R$, a balanced beam splitter and photon-number difference give $D=b^\dagger l+l^\dagger b$. Writing $l=i\sqrt R+v$ with $v$ in vacuum gives exactly

$$
\mathbb E[D/\sqrt R]=\langle P\rangle,\quad
\operatorname{Var}(D/\sqrt R)=\operatorname{Var}(P)+\langle b^\dagger b\rangle/R .
$$

The additional term comes from $\langle b^\dagger v v^\dagger b\rangle/R$. With different independent oscillators, the covariance of two normalized differences is precisely the covariance of the corresponding quadratures, also for entangled inputs.

Allocate energy $M$ to a coherent pilot of amplitude $\sqrt{KM}$ at $\Omega/K$. The two pilot output counts are independent Poissons. Their sum of means is $S=\eta KM+R$, and their difference of means is $2\sqrt{\eta KMR}\sin(\theta/K)$. For the measured difference $D_p$ let

$$
\theta_p=K\arcsin\left(\operatorname{clip}_{[-\sin(a/K),\sin(a/K)]}
\frac{D_p}{2\sqrt{\eta KMR}}\right),
\qquad \delta=\theta-\theta_p.
$$

The map from the difference to the estimate has Lipschitz constant $1/\sqrt B$ for $B=4\eta KMR\cos^2(a/K)/K^2$ and maps the true mean to $\theta$. Consequently

$$
\mathbb E_\theta\delta^2\le C_2=\frac S B,\qquad
\mathbb E_\theta\delta^6\le C_6=\frac{S+25S^2+15S^3}{B^3}.
$$

For the second bound, the log moment generating function of the centered difference is $S(\cosh t-1)+\mathbb E D_p(\sinh t-t)$. Expanding its exponential gives sixth central moment $S+15S^2+10(\mathbb E D_p)^2+15S^3$. Use $|\mathbb E D_p|\le S$. These inequalities include all mistaken pilot estimates, including wrong carrier fringes.

## 4. Entangled transmitter and receiver

Let $V>1$, $W=\sqrt{V^2-1}$, $h^2=1/(2V)$ and $g^2=V$, using positive square roots. Independently of the pilot, prepare a two-mode squeezed vacuum at $\Omega$ with $u=(V-1)/2$ mean photons per mode,

$$
 (1+u)^{-1/2}\sum_{k\ge0}\left(\frac{u}{1+u}\right)^{k/2}|k,k\rangle.
$$

Use subscripts $s,i$ for the initial signal and idler quadratures. Both modes have variance $V$ on each quadrature, with $\operatorname{Cov}(P_s,P_i)=-W$ and all centered $Q,P$ covariances zero (symmetrized within a mode). These follow by summing the geometric number distribution and evaluating $\langle b_s b_i\rangle=\sqrt{u(1+u)}$. Scale the signal quadratures to $(Q_s/h,hP_s)$ and the idler quadratures to $(Q_i/g,gP_i)$ by local squeezers. From $4b^\dagger b=Q^2+P^2-2$, the respective mean photon counts are

$$
 n=\frac{V(h^2+h^{-2})-2}{4}=\frac{4V^2-3}{8},
 \qquad J=\frac{V(g^2+g^{-2})-2}{4}=\frac{V^2-1}{4}.
$$

Store the idler. Displace the signal by a real amplitude $\alpha=\sqrt{N-M-n}$, assuming $0<M<N-n$, then mix it with vacuum on a balanced splitter. Transmit **both** output modes. The total transmitted energy, including the pilot, is exactly $N$ in the specified units. The input is Gaussian and involves no fixed-number path superposition.

These two transmitted modes are entangled even after tracing out the idler. Denote the output annihilators by $b_\pm=(b\pm b_{\rm vac})/\sqrt2$ where $b$ is the displaced signal. Then

$$
 \operatorname{Var}(P_++P_-)+\operatorname{Var}(Q_+-Q_-)=2h^2 V+2=3.
$$

The left side is at least 4 on product states by the single-mode uncertainty bound $\operatorname{Var}P+\operatorname{Var}Q\ge2$, and mixing cannot decrease the average variance. The idler is also entangled with the transmitted pair before loss by the initial Schmidt expansion and local unitarity across that cut. All statements about preparation refer to the specified phase convention. The split demonstrates entanglement of the transmitted subsystem. It need not be the cause of the advantage.

Undo the balanced splitter after the common phase and independent losses. This exactly recovers the attenuated displaced signal and an independent vacuum output, because the two loss vacua mix to independent vacua. Rotate the recovered main mode by $-\theta_p$. Its measured quadrature contains

$$
 \sqrt\eta\,[hP_s\cos\delta+(Q_s/h+2\alpha)\sin\delta]
$$

plus independent vacuum noise of variance $1-\eta$. The stored idler quadrature is $\sqrt\rho\,g P_i$ plus independent vacuum noise of variance $1-\rho$. Measure both modes with the two remaining balanced detectors. From the two count differences set

$$
 Z=\frac{D_s}{\sqrt R}+\frac{\sqrt\eta\,h}{g\sqrt\rho}\frac{D_i}{\sqrt R},
 \qquad \widehat\theta=\theta_p+\frac{Z}{2\sqrt\eta\,\alpha}.
$$

The pilot is independent of these inputs. Conditional on its counts, $\mathbb E[Z\mid D_p]=2\sqrt\eta\,\alpha\sin\delta$. Direct covariance addition gives

$$
\begin{aligned}
 \operatorname{Var}(Z\mid D_p)
 &=1-\eta+\eta\left[2h^2(V-W)+V(h^{-2}-h^2)\sin^2\delta
       +2h^2 W(1-\cos\delta)\right]\\
 &\quad+\frac{\eta h^2(1-\rho)}{g^2\rho}
       +\frac{\eta(N-M)}R+\frac{\eta h^2 J}{g^2R}.
\end{aligned}
$$

The last two terms are the oscillator noise from the actual received populations $\eta(N-M)$ and $\rho J$. The two phase-dependent terms in brackets sum to at most $[V/h^2-h^2(V-W)]\delta^2\le 2V^2\delta^2$. Using $V-W=1/(V+W)$ and the conditional bias bound $|\delta-\sin\delta|\le|\delta|^3/6$ yields

$$
\begin{aligned}
 A&=1-\eta+\eta\left[\frac{1}{V(V+W)}+2V^2 C_2
 +\frac{h^2}{g^2}\left(\frac{1-\rho}{\rho}+\frac{J}{R}\right)+\frac{N-M}{R}\right],\\
 \sup_{|\theta|\le a}\mathbb E_\theta(\widehat\theta-\theta)^2
 &\le U=\frac{A}{4\eta(N-M-n)}+\frac{C_6}{36}.
\end{aligned}
$$

The receiver always gives an estimate, including when the return yields no signal photons. One can clip the final estimate to the window. All squeezings, displacements and oscillator energies are finite at each finite budget.

## 5. Sharp limits, including a high-loss regime

Fix $K,a,\rho$. For large $N$ take

$$
 M=N^{2/3},\qquad V=N^{1/6},\qquad R=N^{4/3}.
$$

Now $n,J=O(N^{1/3})$. The pilot bounds give $C_2=O((\eta M)^{-1})$, $C_6=O((\eta M)^{-3})$, uniformly for $0<\eta\le1$. Consequently

$$
 4\eta N U =1-\eta+O(N^{-1/3}+\eta^{-2}N^{-1}).
$$

Indeed $\eta V^2 C_2=O(N^{-1/3})$, each remaining noise correction is $O(N^{-1/3})$ or smaller, $N/(N-M-n)=1+O(N^{-1/3})$, and $\eta N C_6=O(\eta^{-2}N^{-1})$.

For the coherent upper bound, use the same pilot and an independent main coherent amplitude $\sqrt{N-M}$, with the stored signal oscillator and no idler correction. This fits the same reference and signal budgets. The calculation gives

$$
 \mathcal R_{\rm coh}(N)\le
 \frac{1+\eta(N-M)/R}{4\eta(N-M)}+\frac{C_6}{36}.
$$

In both classes the normalized lower bounds of Section 2 differ from their claimed leading expressions by $O((\eta N)^{-1})$ at most. At $\eta=1$ use the trivial quantum lower bound zero. This proves both fixed-transmission limits and more. For any known sequence $0<\eta=\eta_N\le1$ such that $\eta N^{1/3}\to\infty$,

$$
 4\eta N\mathcal R_{\rm coh}=1+o(\eta),\qquad
 4\eta N\mathcal R_{\rm q}=1-\eta+o(\eta).
$$

In particular the displayed receiver beats the coherent infimum eventually even along such sequences with $\eta\to0$. Whether this rate condition on transmission can be relaxed remains open here.

**Linear reference energy also suffices for a strict advantage.** Take $R=\lambda N$ with a fixed $\lambda>1$ and keep $M,V$ unchanged. For fixed transmission and storage efficiency, $C_2=O(N^{-2/3})$ and $C_6=O(N^{-2})$ still hold. Only the main oscillator term survives among the noise corrections, giving
$$
 \limsup_{N\to\infty}4\eta N U\le 1-\eta+\eta/\lambda<1.
$$
The coherent lower bound of Section 2 still applies. Thus the entangled receiver eventually beats all coherent strategies even under this smaller reference cap. The sharp two-limit statement above uses the larger cap.

## 6. Finite certificates for a common delay window

Take $K=1$, $a=\pi/3$, $\rho\ge1/2$, $\eta\ge e>0$. Both transmission parameters are known to the receiver. Here $J_a=9$. With

$$
 b=1/M+1/R,\qquad k=15+25/R+1/R^2,
$$

we have $C_2=1/(\eta M)+1/R\le b/\eta$ and $C_6\le k(b/\eta)^3$. Since $W>V-1$, define the rational bound

$$
 d=\frac{1}{V(2V-1)}+\frac{1+J/R}{2V^2}+\frac{N-M}{R}.
$$

For the cases below $d<1$. Thus $A\le1-(1-d)\eta+2V^2b$ and each positive factor on the right of the following comparison takes its worst bound at $e$.

$$
 (4\eta N+9) U\le
 \frac{N+9/(4e)}{N-M-n}\left[1-(1-d)e+2V^2 b\right]
 +\frac{(4N+9/e)\,k b^3}{36 e^2}.
$$

The left side upper-bounds the ratio of the receiver's worst-case risk to the infimum coherent worst-case risk. Exact rational substitution gives the following strict upper bounds.

| $N$ | $M$ | $V$ | $R$ | Minimum transmission $e$ | Ratio below |
|---:|---:|---:|---:|---:|---:|
| $10^6$ | $10^4$ | 3 | $10^8$ | 0.02 | 0.999 |
| $10^6$ | $10^4$ | 3 | $10^8$ | 0.05 | 0.974 |
| $10^6$ | $10^4$ | 3 | $10^8$ | 0.50 | 0.590 |
| $10^8$ | $10^5$ | 5 | $10^{10}$ | 0.01 | 0.994 |

See [the rational checks](verify.py) and [their output](check_output.txt). The bounds hold simultaneously over each stated rectangle. They do not estimate the exact risk ratio. The sharp limits charge reference energy separately and allow it to grow faster than the transmitted energy. No assumption of a single total-energy budget is made. The channel model excludes uncalibrated reflector phase, background photons and delay uncertainty outside the chosen window.
