# GRACE-based terrestrial water storage dynamics in the Upper Indus Basin

**Status:** completed independent research project, November 2026. Four reproducible source notebooks, five verified analysis CSVs, eight scientific figures, and an editable QGIS project are included. The original executed notebooks are retained in the author's research archive.

![Topography and study area](qgis/upper_indus_elevation_map.png)

## Research question

How do precipitation variability, temperature and snow-cover dynamics relate to terrestrial water storage anomalies in the Upper Indus Basin during 2003–2023?

## Run order (Colab CPU)

1. Open `notebooks/01_data_acquisition.ipynb`, mount Drive, authenticate Earth Engine with a registered Cloud project, inspect the delineation and confirm it. Test January 2003, then submit the annual exports. Wait for all 21 CSVs in the top-level Drive folder `GRACE_Indus_exports`. Run harmonization and inspect QC.
2. Run `02_temporal_analysis.ipynb` only after acquisition succeeds. Inspect observed time series, seasonal components and trend confidence intervals.
3. Run `03_hydroclimate_analysis.ipynb`. Inspect lagged correlations, sample counts and adjusted p-values.
4. Run `04_visualization.ipynb`. Export study area and figures; finish the map layout in QGIS. The optional DEM export requires Earth Engine authentication.

Observed dataset: 252 calendar months per basin (504 rows); 210 valid TWS months per basin. Missing GRACE observations remain missing; the 2017–2018 mission gap is not interpolated.

## Key findings

| Basin | TWS trend (cm/year) | 95% HAC confidence interval |
|---|---:|---:|
| Indus | −0.939 | [−1.131, −0.747] |
| Upper Indus | −0.762 | [−0.972, −0.551] |

Upper Indus detrended snow-detection anomalies were positively associated with same-month TWS residuals (r = 0.271, adjusted p = 0.0152, n = 189). These exploratory associations do not establish causality.

![Lag correlations](figures/lag_correlations.png)

The [research report](report/Research_Report.md) contains the full methods, results and limitations. Open [the QGIS project](qgis/upper_indus_study_area.qgz) with its accompanying layers retained in the same directory.

## Sources

- NASA JPL GRACE/GRACE-FO mascon CRI RL06.3Mv04: https://doi.org/10.5067/TEMSC-3JC634
- Watkins et al. (2015): https://doi.org/10.1002/2014JB011547
- ERA5-Land monthly aggregated: https://developers.google.com/earth-engine/datasets/catalog/ECMWF_ERA5_LAND_MONTHLY_AGGR
- MOD10A1.061: https://developers.google.com/earth-engine/datasets/catalog/MODIS_061_MOD10A1
- HydroBASINS: https://developers.google.com/earth-engine/datasets/catalog/WWF_HydroSHEDS_v1_Basins_hybas_7
- SRTM: https://developers.google.com/earth-engine/datasets/catalog/USGS_SRTMGL1_003
- Related research: Khan et al. (2026), https://doi.org/10.1016/j.ejrh.2026.103278

## Method and limits

Upstream HydroBASINS topology defines an approximate Tarbela catchment. GRACE TWS includes surface water, groundwater, soil moisture and snow/ice mass changes. The 0.5-degree output grid does not represent independent 0.5-degree measurements: effective mascon resolution is approximately 3 degrees. The nested basins share observations and are not independent. MODIS snow detection is an approximate area-frequency indicator, not snow water equivalent. No causal or groundwater-specific inference or independent field validation is made.

## Reproducibility

Google Colab CPU; Earth Engine, pandas, NumPy, SciPy, statsmodels, matplotlib, GeoPandas. QGIS 3.44 for the layout. Public notebooks omit execution outputs and account-specific metadata; results are independently available in the CSVs and figures. Set your own project and export-root paths and confirm validation flags deliberately before rerunning exports. Data attribution is provided above; third-party datasets retain their original terms.
