# Asian Options Pricing (Monte Carlo)

Interactive web app that **prices arithmetic Asian options by Monte Carlo simulation** under a geometric Brownian motion, **validates the engine against the geometric Asian closed-form solution**, and **compares variance reduction techniques**.

**Live demo:** https://asian-options-monte-carlo.streamlit.app/

![alt text](image.png)

![alt text](image-1.png)

![alt text](image-2.png)

## Features

- **Instrument** — Fixed-strike, average-price **arithmetic Asian call**, whose payoff depends on the average of the underlying over a set of monitoring dates (no closed form exists for the arithmetic average).
- **Underlying** — Modeled as a **geometric Brownian motion**, simulated exactly on the monitoring grid.
- **Pricing** — Estimates the discounted expected payoff over many simulated paths, reporting the **standard error** and a **95% confidence interval**; the estimator converges at rate O(1/√M).
- **Validation** — Prices the **geometric** Asian both by Monte Carlo and by its **closed form**, and checks that the closed-form price falls inside the Monte Carlo confidence interval, confirming the engine is correct.
- **Variance reduction** — Compares **crude Monte Carlo**, **antithetic variates**, and the **control variate** (geometric Asian as control), reporting price, standard error, variance reduction factor, time, and efficiency.
- **Interactive** — Inputs for spot, strike, risk-free rate, volatility, maturity, number of monitoring dates, and number of simulations; Plotly visualizations of the simulated paths and the convergence of each estimator.
- **Self-contained narrative** — Tabs for introduction, problem, methodology, implementation, and conclusions, so the app doubles as a full explanation of the method.

## Run locally

```bash
git clone https://github.com/xJCAVx/Monte_Carlo_para_Opciones_Asiaticas.git
cd Monte_Carlo_para_Opciones_Asiaticas
pip install streamlit numpy pandas scipy plotly
streamlit run Archivo_Streamlit.py
```

## Project structure

- `Archivo_Streamlit.py` — Streamlit UI (entry point): the five tabs and the interactive calculator
- `Implementacion.py` — core logic: GBM path simulation, arithmetic/geometric averages, Monte Carlo estimators (crude, antithetic, control variate), the geometric closed-form price, and the Plotly figures