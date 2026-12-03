# Spatiotemporal PM2.5 Forecasting

Forecasting fine particulate matter (PM2.5) using historical air-quality measurements, temporal trends and spatial relationships between monitoring stations. The workflow combines sensor quality assessment in Kanpur with 24-hour-ahead forecasting and spatial visualization across 468 stations in Bihar.

## Approach

- Sensor data cleaning, quality flagging and calibration analysis.
- 58 features covering hourly lags, neighboring stations, spatial radius averages, network statistics, rolling averages, exponentially weighted history and calendar signals.
- Equal-weight ensemble of standardized Ridge regression, log-target Ridge with smearing correction, and Extra Trees predicting the change from the current observation.
- Final predictions blend the ensemble with 10% persistence.
- Lead-time evaluation at 1, 3, 6, 12 and 24 hours, with spatial heatmaps and error analysis.

## Results

Model selection used January–August 2024 training targets and held-out noon targets from September–November 2024 (42,588 predictions). Errors are in µg/m³.

| Model | RMSE | MAE |
|---|---:|---:|
| Persistence | 32.75 | 17.47 |
| Ridge baseline (29 features) | 29.58 | 18.16 |
| Selected ensemble | **28.22** | **15.81** |

The selected model reduced RMSE by approximately 13.8% and MAE by 9.5% relative to persistence. The final exported model was refitted through November 30, 2024; its November predictions are not independent test results. December targets are unavailable.

### Lead-time analysis

![RMSE versus forecast lead time](outputs/part3_rmse_vs_lead.png)

### Spatial error analysis

![Spatial forecast metrics](outputs/part4_map_metrics.png)

## Repository structure

```text
notebook.ipynb          # Executed analysis and model development
forecast.py             # Standalone prediction implementation
restore_model.py        # Reassemble fitted model parameters
model/                  # Two parts of the fitted model archive
bihar_stations.csv      # Station identifiers and coordinates
kanpur_hourly_clean.csv # Cleaned hourly measurements
outputs/                # Evaluation tables and plots
requirements.txt        # Python dependencies
```

## Run standalone inference

```bash
python -m pip install -r requirements.txt
python restore_model.py
```

The restore step reconstructs the original `model_arrays.npz` with a SHA-256 integrity check. It is split only to accommodate browser upload limits. The forecasting implementation uses NumPy and pandas without refitting the model.

```python
from forecast import forecast
# history: hourly pandas DataFrame indexed by timestamps,
# with station IDs as columns and observations through issue_time.
# issue_time: timezone-naive timestamp representing noon IST.
# predictions = forecast(history, issue_time)
```

The function returns a pandas Series of 468 station forecasts for 24 hours after issue time. Supply nonempty hourly history in local time; up to 14 days are used. Actual historical Bihar readings are not included.

## Reproduce the notebook

The original source data are not bundled in full. Obtain authorized access to these input CSVs and set `DATA_DIR` in the first notebook cell:

- `kanpur_pm25_raw_jul_aug_2026.csv`
- `bihar_pm25_hourly_jan_nov_2024.csv`
- `bihar_stations.csv` (included)
- `bihar_grid_005deg.csv`
- `bihar_boundary.csv`

Run Parts 0–5 in order. Set `OUTPUT_DIR` as needed. Step 35 checks the exported model against notebook predictions. Skip optional Step 36 unless the separate submission checker is available. The saved notebook retains its original experimental outputs.

## Technologies

Python, NumPy, pandas, scikit-learn, SciPy, Matplotlib, Jupyter.
