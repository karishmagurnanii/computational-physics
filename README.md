# Computational physics | Karishma Gurnani

Three questions about what can be inferred from noisy measurements. The first two studies use public observations. The third uses a simulation with a known signal so that the cost of foreground removal can be measured directly.

[Portfolio](https://karishmagurnanii.github.io/computational-physics/)

## Which halo fits NGC 2403?

The median absolute speed residual falls from 4.28 km/s for the pseudo-isothermal model to 2.31 km/s for NFW. Even for NFW, 16 measurements differ by more than three quoted errors, compared with 29 for the alternative.

NFW gives a smaller reduced chi-square (10.01 versus 14.36). Both values are far above one. The next test would let the stellar mass-to-light ratio vary and examine how it trades off against halo scale radius.

[Notebook](rotation.ipynb) · [Research note](rotation.pdf) · [SPARC mass models, Lelli, McGaugh & Schombert (2016)](https://zenodo.org/records/16284118)

![Which halo fits NGC 2403?](rotation.png)

## Matter density from supernova distances

The chain accepted 29% of proposals. After discarding 1,000 steps, the remaining 14,000 samples gave a mean within 0.000132 of the grid estimate. Four successive block means ranged from 0.2845 to 0.2856.

The posterior median is 0.285 with a central 68% interval of 0.273 to 0.298. Agreement with the grid checks the sampler under this likelihood. Systematic covariance is omitted, so the interval captures only the supplied diagonal errors.

[Notebook](posterior.ipynb) · [Research note](posterior.pdf) · [Pantheon, Scolnic et al. (2018), lcparam_full_long.txt](https://github.com/dscolnic/Pantheon)

![Matter density from supernova distances](posterior.png)

## Integration time and 21-cm sensitivity

At 1, 10 and 100 hours, the measured ratios were 0.20, 0.63 and 2.00. Removing two of 64 modes should retain 96.875% of white signal variance. The measured fraction was 96.89%.

Doubling the ratio requires four times the exposure under the assumed noise law. The same filter also removes two signal modes. A real observation would need a beam model, correlated foregrounds and a test for calibration errors.

[Notebook](signal.ipynb) · [Research note](signal.pdf) · [Synthetic data, random seed 21. Source and model parameters](https://github.com/karishmagurnanii/computational-physics/blob/main/studies.py)

![Integration time and 21-cm sensitivity](signal.png)

## Reproduce the figures

Use Python 3.11 in a fresh virtual environment. From the repository directory run

    python -m pip install -r requirements.txt
    python studies.py

For interactive use, install JupyterLab in the same environment with `python -m pip install jupyterlab`, launch `python -m jupyterlab` and run a notebook from top to bottom. Each notebook includes the model and additional diagnostics.

The first run downloads the observational inputs and checks their SHA-256 hashes. A changed archive will stop execution. Inspect the upstream version before changing the hash. The simulation uses seed 21 and the sampler uses seed 19.
