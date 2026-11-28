# Flight Test Data — Autonomous Delivery Drone

## Dataset Origin

These are the raw data points extracted from the Final Year Project Report, Table 4.1.

## Sample Size

**n = 4** flight tests.

## Important Disclosure

The small sample size reflects the real constraints of a final-year project (limited budget, limited flight windows). We do NOT inflate the dataset. The polynomial fits in the analysis script should be interpreted with this limitation in mind.

## Columns

| Column | Unit | Description |
|--------|------|-------------|
| Test_ID | — | Sequential flight test number |
| Payload_kg | kg | Payload mass on board |
| Flight_Time_min | minutes | Total flight duration |
| Energy_Consumption_Wh | Wh | Total energy consumed |
| Delivery_Accuracy_m | meters | Deviation from target drop point |

## Analysis

See `software/analysis/fyp_data_analysis.py` for the visualizations and curve fits.
