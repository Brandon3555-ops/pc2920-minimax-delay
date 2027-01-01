# Research log for PC-2920

1. Compared the current problem statement with the earlier finite-reference result and the challenge about the coherent benchmark. Chose a common fixed-window worst-case error. A prior appears only in the proof of a lower bound valid for every receiver.
2. Started with a pilot, displaced two-mode squeezed vacuum, an amplified stored idler and finite local oscillators. The initial scan tested loss, pilot size and residual bias. The sixth moment is needed because the final sine estimate has cubic bias. The numerical scans are exploratory.
3. Modified the source to squeeze the signal locally as well, then mix it with vacuum and send both output beams. Checked the entanglement variance sum, the optical energy after squeezing and the covariance of the balanced count differences. The storage vacuum contributes a positive variance and is included in the final bound.
4. Used a loss-environment phase choice for the unrestricted lower bound. Rechecked norm differentiability under a mean input energy constraint and used a prior-weighted Hilbert-space integration by parts for arbitrary measurements.
5. Tracked uniform errors to obtain the leading constants and a regime of decreasing transmission. Compared two reference-energy scalings separately. Selected simple parameters and bounded the variance and bias factors on whole transmission intervals with rational arithmetic.
6. Earlier drafts and the trace contain different choices of squeezing and gains. The definitive design is in Sections 4 through 6 of proof.md. The Python checks reproduce the final four bounds.

OpenAI GPT-6 through Codex assisted with literature searches, derivation, independent checks, implementation and drafting, including parallel agents. The redacted record includes selected original time-stamped project events. It excludes personal and unrelated material.
