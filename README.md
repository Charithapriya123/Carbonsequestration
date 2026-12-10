# Multi-Temporal Individual-Tree Carbon Sequestration Estimation

An end-to-end multimodal pipeline for individual-tree crown delineation, cross-year tree matching, and direct dynamic carbon sequestration estimation using multi-temporal airborne LiDAR, 10 cm RGB imagery, and field inventory data from the **NEON Ordway-Swisher Biological Station (OSBS)** (2016 and 2021 campaigns).

## Repository Structure

```text
carbonsequestration/
├── notebooks/      # Step-by-step experimental pipeline (Step 1 to Step 14)
├── results/        # Evaluation tables, model runs, and paired comparison CSVs
├── figures/        # System architecture and benchmark result plots
├── scripts/        # Figure generation script
├── .gitignore
└── README.md
```

## Pipeline Overview

1. **Data Screening & Field Alignment (`step1`–`step2`, `step6`–`step9`)**
   - Site screening across NEON domains and selection of OSBS (46 permanent plots, 193 quality-filtered repeat-measured trees between 2016 and 2021).
   - Quality filtering of field DBH measurements and Jenkins et al. (2003) / IPCC (2006) allometric biomass and $\mathrm{CO_2e}$ conversion.
2. **Individual-Tree Crown Delineation (`step3`, `step4c`, `step5`)**
   - Benchmarks **DeepForest (PyTorch RetinaNet)** on 10 cm aerial RGB imagery against **Dalponte LiDAR CHM region-growing**.
   - DeepForest + LiDAR improves trunk DBH prediction ($R^2 = 0.740$ vs. $0.570$) and longleaf pine biomass estimation ($R^2 = 0.819$ vs. $0.670$).
3. **Cross-Temporal Tree Matching (`step13`–`step14`)**
   - Automated **Hungarian bipartite spatial matching** with distance and height-consistency gating across 2016 and 2021 flights.
4. **Direct Dynamic Carbon Modeling & Robustness (`step10`–`step12`)**
   - Demonstrates that conventional **Indirect Differencing** ($B_{2021} - B_{2016}$) collapses under noise compounding ($R^2 = -3.482$).
   - Formulates a **Direct Dynamic Ridge Regression** model over multi-temporal structural deltas ($\Delta H_{\max}, H_{\mathrm{mean},2016}, \Delta \mathrm{CA}, \Delta \mathrm{CD}$, Species), achieving $R^2 = +0.141$ and Spearman $\rho = +0.471$ ($p < 0.001$) under plot-blocked 5-fold CV.
   - Evaluates multimodal feature-set ablations ($S_0\text{--}S_4$) and operational sensor-noise perturbations (altitude bias, height noise, and matching mismatch).

## Key Results Summary

| Task | Method | Metric | Result |
| :--- | :--- | :--- | :--- |
| **DBH Allometry (2016)** | Dalponte LiDAR CHM | $R^2$ / MAE | $0.570$ / $6.42\text{ cm}$ |
| **DBH Allometry (2016)** | **DeepForest RGB + LiDAR** | $R^2$ / MAE | **$0.740$ / $5.08\text{ cm}$** |
| **Longleaf Pine Biomass** | **DeepForest RGB + LiDAR** | $R^2$ | **$0.819$** (vs. $0.670$ LiDAR) |
| **5-Year Growth ($\Delta B$)** | Indirect Differencing (RF) | $R^2$ / Spearman $\rho$ | $-3.482$ / $+0.082$ |
| **5-Year Growth ($\Delta B$)** | **Direct Dynamic Ridge (Ours)** | $R^2$ / Spearman $\rho$ | **$+0.141$ / $+0.471$** |

## Tech Stack

- **Language:** Python
- **Deep Learning & Vision:** PyTorch, DeepForest (RetinaNet)
- **Geospatial & Point Clouds:** `rasterio`, `geopandas`, LiDAR CHM processing
- **ML & Statistics:** `scikit-learn`, `numpy`, `pandas`, `scipy`
