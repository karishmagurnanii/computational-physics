# Karishma Gurnani | Computational physics

Open index.html locally to explore the plots. To reproduce them, use Python 3.11 and run the following in this directory.

    python -m pip install -r requirements.txt
    python studies.py

The first run downloads the public datasets and checks SHA-256 hashes. Fixed seeds make the sampling reproducible. Assertions check the optimizer, posterior mean, foreground subtraction and noise scaling.

## Galaxy rotation curves

Across 73 SPARC measurements, the NFW fit gave a reduced chi-square of 10.01, compared with 14.36 for a pseudo-isothermal halo.

Both fits leave large discrepancies relative to the quoted errors. The comparison fixes distance, inclination and stellar mass-to-light ratios (0.5 for disk and 0.7 for bulge). Each halo has a free scale radius and speed normalization. One galaxy cannot establish a universal halo profile.

[SPARC · Lelli, McGaugh & Schombert](https://zenodo.org/records/16284118)

![Galaxy rotation curves](rotation.png)

## Supernova cosmology

A flat Lambda-CDM fit to 1,048 Pantheon supernovae gave a median matter density parameter of 0.285. The central 68% interval was 0.273 to 0.298.

The calculation uses diagonal magnitude errors only and omits systematic covariance. The model fits a common magnitude offset at each density with a uniform density prior from 0.01 to 0.99. After discarding 1,000 steps, the mean of 14,000 Metropolis samples agreed with numerical integration within 0.003.

[Pantheon · Scolnic et al.](https://github.com/dscolnic/Pantheon)

![Supernova cosmology](posterior.png)

## 21-cm signal simulation

Increasing integration time from 1 to 100 hours raised the simulated signal-to-noise ratio from 0.20 to 2.00. At 10 hours it reached 0.63.

This controlled test assumes independent Gaussian signal voxels in a 64 × 64 × 64 cube and noise amplitude proportional to the inverse square root of time. A linear fit removes the smooth foreground along each spectrum and some signal. The ratio compares filtered signal and residual noise standard deviations. This is a toy model without telescope effects.

[Simulation source](studies.py)

![21-cm signal simulation](signal.png)

Python analyses developed with AI assistance.
