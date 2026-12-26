# Two output modes and triangular order

[Research note](proof.pdf) · [Checks and scope](audit.md) · [Development record](log.md)

How much can independent input polarizations amplify an event in which all photons enter two chosen output modes? The note derives a limiting coefficient and reduces equality with a triangular benchmark to comparisons on square cells. Optimality of the triangular arrangement remains open.

![Three periodic intensities at the same zero density](cells.png)

## Reproduction

Run **sh run.sh** with Python assertions enabled. Compare with [output.txt](output.txt). Tested with Python 3.12.3, NumPy and python-flint 0.9.0. Floating diagnostics can vary slightly. Generate the graphic with **python3 figure.py** using Matplotlib and NumPy, then run **pdflatex proof.tex** twice with newtx installed. The optional **python3 search.py** uses SciPy and NumPy and prints one rationalized local trial per cell size along with an interval recheck. Local minima and their order can vary with library versions.

## Testing a counterexample

Run **python3 verify.py trial.json** on one JSON array of the form

    [5, 128, [[0, 0, 1], [2, -4, 7], [1, 5, 9]]]

The first two integers are the Fourier cutoff (at least 1) and precision in bits (at least 64). The nonempty list gives the shifts. Each triple of integers [a,b,d] with d positive specifies (a+ib)/d. Coordinates reduce modulo one. The example should be rejected. Acceptance requires a positive enclosure strictly below the triangular value. Rejection can reflect inadequate precision or cutoff. The check takes space proportional to (kM+1)² for k shifts and cutoff M and is intended for small trusted input sizes. See Section 11 for the error analysis.

## Attribution

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal proposer contributions of 50% each including supervision and computing resources. OpenAI Codex (gpt-6.3-astra high) assisted with literature, mathematical work, code, tests, illustration and writing. Original text, data and figures are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), code under [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0).
