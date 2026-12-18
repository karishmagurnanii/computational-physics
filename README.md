# Data analysis and computational physics | Karishma Gurnani

[Open the portfolio](https://karishmagurnanii.github.io/computational-physics/) · [Explore the delivery dashboard](https://karishmagurnanii.github.io/computational-physics/dashboard.html)

## Data analysis

### Where do late orders hurt most?

Of 96,470 delivered orders, 6,534 arrived late. Among reviewed orders, 62.4% of late deliveries received one or two stars, compared with 9.3% of on-time deliveries.

São Paulo accounted for 1,820 delays, but Rio de Janeiro had a much higher late rate (12.1% versus 4.5%). I would investigate carrier handoffs in Rio first and track both late volume and rate. Compare similar sellers and product categories before attributing poor reviews to delivery alone. The analysis excludes 646 unrated deliveries from the ratings comparison.

[Notebook](delivery.ipynb) · [Dashboard](https://karishmagurnanii.github.io/computational-physics/dashboard.html) · [Olist · Brazilian E-Commerce Public Dataset (CC BY-NC-SA 4.0)](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)

### When do customers buy again?

Across nine cohorts with 90 days of follow-up, 18.8% of 3,317 shoppers bought again within 30 days and 45.3% within 90 days.

Leaving out December 2010 reduces the 90-day estimate to 40.7%. Some December shoppers may have been existing buyers. I would test a day-30 reminder among customers with no repeat visit, randomly hold out a comparison group and measure incremental purchases by day 90. Missing customer IDs prevent linking 135,080 invoice lines.

[Notebook](retention.ipynb) · [Excel cohorts](https://karishmagurnanii.github.io/computational-physics/cohorts.xlsx) · [Daqing Chen · Online Retail, UCI (CC BY 4.0)](https://archive.ics.uci.edu/dataset/352/online+retail)

### Can yesterday help predict tomorrow?

Across 8,758 hourly predictions, a gradient boosting model reduced mean absolute error from 3,593 to 1,904 MW, a 47.0% improvement over repeating the same hour last week.

The model beat the baseline in each of four quarterly tests. Error still averaged 3,311 MW during the highest 10% of loads. A peak planning team should test weather forecasts available at prediction time before relying on this model. Missing clock hours and unavailable weekly comparisons are excluded.

[Notebook](demand.ipynb) · [Forecast CSV](https://karishmagurnanii.github.io/computational-physics/forecast.csv) · [PJM East · Hourly Energy Consumption, Rob Mulla](https://www.kaggle.com/datasets/robikscube/hourly-energy-consumption)

### Reproduce the analyses

Install the packages in requirements.txt and JupyterLab. Run delivery.ipynb, retention.ipynb and demand.ipynb independently from top to bottom. Each downloads a public archive and checks its SHA-256 checksum. If Kaggle prompts for sign-in, download the original zip from the source above and save it as olist.zip or energy.zip beside the notebook. Retail uses retail.zip. No raw customer files are included here.

The delivery notebook runs [orders.sql](orders.sql) in SQLite. Export g with g.to_csv("delivery.csv", index=False) for the [Power BI setup](powerbi.md). The [web dashboard](dashboard.html) contains a snapshot of this same aggregate. Olist-derived data and graphics are shared under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). The retail workbook summarises the original transactions by acquisition month under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## Computational physics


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
