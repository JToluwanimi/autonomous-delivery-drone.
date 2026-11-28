# System Architecture

## High-Level Data Flow

1. **Pre-flight** — ESC calibration, GPS lock acquisition, home position setting
2. **Takeoff** — Vertical ascent to cruise altitude (30 m typical)
3. **Navigation** — GPS waypoints (S1 → S2 → S3 → S4 → S5 sectors)
4. **Obstacle Detection** — Continuous ultrasonic scan during cruise
5. **Delivery** — At waypoint, Pixhawk triggers Arduino via PWM; Arduino actuates servo door
6. **Return-to-Home** — Reverse path or straight line to home
7. **Landing** — Descent and disarm

## Sector-Based Path Planning

| Sector | Description |
|--------|-------------|
| S1 | Vertical ascent from launch point |
| S2 | Transition arc to cruise altitude |
| S3 | Horizontal cruise toward destination |
| S4 | Transition arc to descent |
| S5 | Vertical descent and landing |

## Signal Flow Table

| Signal | Source | Destination | Protocol |
|--------|--------|-------------|----------|
| GPS Position | Ublox NEO-M8N | Pixhawk | UART |
| Telemetry | Pixhawk | Ground Station | MAVLink (915 MHz) |
| RC Commands | Futaba TX | Pixhawk | PWM |
| Motor Control | Pixhawk | ESCs | PWM (1000–2000 µs) |
| Obstacle Distance | HC-SR04 | Pixhawk | GPIO / I2C |
| Payload Trigger | Pixhawk AUX | Arduino UNO | PWM Rising Edge |
| Payload Actuation | Arduino | MG996R Servo | PWM |

## Dual-Controller Architecture

The payload release mechanism uses a companion controller approach:
