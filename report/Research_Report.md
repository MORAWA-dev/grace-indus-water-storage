# Terrestrial water storage dynamics in the Upper Indus Basin, 2003–2023

Ibrahim Kabore | Independent research project | November 2026

## Abstract

This exploratory analysis combines GRACE/GRACE-FO satellite gravimetry, ERA5-Land and MODIS to characterize terrestrial water storage (TWS) changes in the Upper Indus and the larger Indus Basin from 2003 to 2023. A calendar-month fixed-effects regression with autocorrelation-robust confidence intervals estimates significant declines in both basins: −0.762 cm/year (95% CI −0.972 to −0.551) in the Upper Indus and −0.939 cm/year (−1.131 to −0.747) in the full basin. The Upper Indus displays a larger seasonal storage range and a positive same-month association between detrended snow-cover and TWS anomalies (r = 0.271, Benjamini–Hochberg adjusted p = 0.0152). Precipitation associations are positive and temperature associations negative in both basins. These findings describe regional mass variability; they do not isolate groundwater or establish causality.

## 1. Context and objective

The Upper Indus is a mountainous catchment with snow and glacier influence. Monitoring its total water storage can complement climate observations. Khan et al. (2026) integrated downscaled GRACE, land-surface information and groundwater modelling in Bari Doab. The present study addresses a different question at native regional gravimetry scales: how do climate and snow-cover anomalies relate to observed TWS variability?

## 2. Study area and methods

HydroBASINS level 7 topology was used to identify the upstream network of the outlet polygon containing 72.70°E, 34.12°N near Tarbela. The resulting operational Upper Indus domain covers 208,285 km² (104 polygons); the connected full basin covers 864,625 km² (361 polygons). The delimitation is approximate and the basin series are nested, not independent.

Monthly observations from January 2003 to December 2023 were retrieved in Google Earth Engine: NASA JPL GRACE/GRACE-FO CRI mascons RL06.3Mv04 (equivalent water thickness in cm, nominal 0.5° grid), ERA5-Land monthly precipitation and 2 m temperature, and Terra MOD10A1 v6.1 daily snow detection. EPSG:4326 sampling with explicit physical pixel-area weighting was performed at approximate scales of 55.66 km, 11 km and 2 km respectively. MODIS pixels were screened for valid NDSI values and basic QA 0–1; snow detection (>0) was averaged across valid days, requiring ten valid days per pixel and valid basin coverage of at least 70%. This is an observed snow-detection frequency, not snow water equivalent.

The 252 calendar months per basin were retained. Missing GRACE observations were not interpolated. TWS was decomposed by ordinary least squares into a linear trend, fixed monthly seasonal components and residuals; a Bartlett HAC covariance estimator used 12 calendar-month lags and zero scores for missing observations. Climate predictors were deseasonalized and detrended; Pearson correlations with TWS residuals were calculated for predictor leads of 0–6 months. HAC regression p-values were adjusted across 42 comparisons using Benjamini–Hochberg. Lag associations are exploratory.

## 3. Results

![Study area and topography](../qgis/upper_indus_elevation_map.png)

*Figure 1. SRTM topography and nested HydroBASINS study domains; the outlet is approximate.*

| Metric | Indus | Upper Indus |
|---|---:|---:|
| Available TWS months | 210 | 210 |
| Precipitation and temperature months (each) | 252 | 252 |
| Valid snow months | 250 | 229 |
| TWS trend (cm/year) | −0.939 | −0.762 |
| 95% HAC CI (cm/year) | −1.131 to −0.747 | −0.972 to −0.551 |
| Mean snow detection (%) | 21.81 | 49.79 |
| Mean temperature (°C) | 10.56 | −6.55 |
| Seasonal TWS peak | March | April |
| Seasonal TWS minimum | November | November |

Both estimated trends are negative with confidence intervals excluding zero. The Upper Indus has a seasonal peak-to-trough range of approximately 9.4 cm versus 7.2 cm in the larger domain. Recent observations in both basins are predominantly below the fitted trend after 2021. This is descriptive evidence of departures from the linear model, not a formally tested change point.

| Same-month association | Indus r | Indus adjusted p | Upper Indus r | Upper Indus adjusted p |
|---|---:|---:|---:|---:|
| Precipitation | 0.358 | 0.0000324 | 0.245 | 0.00100 |
| Temperature | −0.350 | 0.000628 | −0.234 | 0.00617 |
| Snow detection | 0.172 | 0.0537 | 0.271 | 0.0152 |

The snow analysis uses 208 paired observations in the Indus and 189 in the Upper Indus. Precipitation and temperature same-month correlations each use 210 pairs. Upper Indus snow also shows a significant one-month lead (r = 0.189, adjusted p = 0.0435; n = 190). The strongest absolute same-month coefficient is 0.358, so individual predictors have limited explanatory power.

![Seasonal cycles](../figures/seasonal_cycles.png)

*Figure 2. Estimated fixed monthly seasonal components.*

![Lagged correlations](../figures/lag_correlations.png)

*Figure 3. Pearson correlations of detrended, deseasonalized predictors with TWS residuals; outlined points indicate adjusted p < 0.05.*

## 4. Discussion and limitations

The relationships are consistent with hydroclimatic variability modulating regional storage, while the larger seasonal amplitude and higher snow-detection frequency indicate a distinctive mountain regime. Temperature affects several processes, including melt and evaporative demand; a negative correlation does not identify the dominant mechanism. Snow detection is cloud-sensitive and not snow mass. Glacier storage, groundwater abstraction, runoff and surface water were not separated. The spatial average of mascon uncertainty is a quality indicator, not a propagated basin-level error estimate. The effective mascon resolution is approximately 3°, much coarser than the distributed grid, and leakage may affect these nested domains. Seasonal-dependent missing snow observations, reanalysis uncertainty in mountainous terrain and possible nonlinear trends constrain interpretation. Neither the difference between basin trends nor the difference between correlations has been formally tested. No field validation, groundwater modelling, streamflow analysis or causal inference was performed.

## 5. Conclusion

From 2003 to 2023 both study domains exhibited a statistically detectable negative linear TWS trend. Hydroclimatic anomaly correlations were strongest at zero lag, with a detectable positive snow relationship in the Upper Indus. The workflow demonstrates integration of satellite gravimetry, climate reanalysis, snow remote sensing, watershed topology and calendar-aware time series statistics. Further work should include independent hydrological observations, sensitivity to basin definitions and mascon products, and component-specific storage estimates.

## Data and references

- Khan, A. H., Rahman, K. U., Ejaz, N., Ali, M. Z., Jadoon, K. Z., Mao, D., & Shang, S. (2026). Understanding groundwater dynamics of the depleted aquifer in the Indus Basin based on the downscaled GRACE data and groundwater modelling. Journal of Hydrology: Regional Studies. https://doi.org/10.1016/j.ejrh.2026.103278
- JPL GRACE/GRACE-FO Mascon CRI RL06.3Mv04. https://doi.org/10.5067/TEMSC-3JC634
- Watkins et al. (2015). Improved methods for observing Earth's time variable mass distribution with GRACE. https://doi.org/10.1002/2014JB011547
- ECMWF ERA5-Land monthly aggregated. https://developers.google.com/earth-engine/datasets/catalog/ECMWF_ERA5_LAND_MONTHLY_AGGR
- MODIS Terra MOD10A1 v6.1. https://developers.google.com/earth-engine/datasets/catalog/MODIS_061_MOD10A1
- HydroBASINS level 7. https://developers.google.com/earth-engine/datasets/catalog/WWF_HydroSHEDS_v1_Basins_hybas_7
- SRTM elevation, exported at 1 km for cartography. https://developers.google.com/earth-engine/datasets/catalog/USGS_SRTMGL1_003

GRACE land data are available at https://grace.jpl.nasa.gov, supported by the NASA MEaSUREs Program.
