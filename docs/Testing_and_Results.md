# Testing & Results

## Test Protocol

### Flight Performance Tests

- **Condition:** Calm wind (0–1.5 m/s), outdoor open field
- **Duration:** 4 flights with varying payload
- **Measurement:** Flight time (stopwatch), energy consumed (battery telemetry), delivery accuracy (GPS log vs. target)

### Obstacle Avoidance Tests

- **Static:** Box placed at 3 m ahead
- **Dynamic (Slow):** Walking obstacle at ~1 m/s
- **Dynamic (Fast):** Walking obstacle at ~2 m/s
- **Measurement:** Success rate (avoided without collision), evasion time

### Delivery Accuracy Tests

- **Condition:** Delivery marker at known GPS coordinate; drone released payload from 5 m altitude
- **Measurement:** Distance between actual landing point and target (GPS differential)

## Results Summary

| Test | Payload (kg) | Flight Time (min) | Energy (Wh) | Accuracy (m) |
|:---:|:---:|:---:|:---:|:---:|
| 1 | 0.5 | 25 | 200 | 1.5 |
| 2 | 1.0 | 20 | 220 | 1.2 |
| 3 | 1.5 | 18 | 240 | 1.8 |
| 4 | 2.0 | 15 | 260 | 1.0 |

## Analysis & Observations

1. **Linear-inverse relationship** between payload and flight time
2. **Quadratic growth** in energy consumption with payload (drag + weight)
3. **Accuracy degrades non-linearly** with wind speed (control loop struggles > 1 m/s)
4. **Obstacle avoidance succeeds** most often on static obstacles

## Limitations of Testing

- **n = 4** — Small sample size limits statistical confidence
- **Environmental** — Tests conducted under specific weather conditions only
- **GPS accuracy** — ±2 m inherent GPS error affects reported delivery accuracy

## Verification Steps

1. Run `python software/analysis/fyp_data_analysis.py`
2. Confirm plots match FYP report Figures 4.4, 4.5, 4.7, 4.8, 4.9
3. Run `pytest tests/` — all tests must pass
