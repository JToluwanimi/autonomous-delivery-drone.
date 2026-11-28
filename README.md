# Design and Development of an Autonomous Delivery Drone for Lightweight Packages

> Final Year Mechatronics Engineering Capstone Project
> **Author:** Toluwanimi Jesusina · **Institution:** Bells University of Technology · **Year:** 2024
> **Supervisor:** Dr. Adewuyi Philip A.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Status](https://img.shields.io/badge/Status-Prototype%20Tested-blue)]()
[![Platform](https://img.shields.io/badge/Platform-Pixhawk%20%7C%20PX4-purple)]()
[![Language](https://img.shields.io/badge/Language-C%2B%2B%20%7C%20Python-blue)]()
[![Evidence](https://img.shields.io/badge/Evidence-Flight%20Tested-teal)]()
[![Sample](https://img.shields.io/badge/Sample-n%3D4-orange)]()

---

## 1. Project at a Glance

| Aspect | Summary |
|--------|---------|
| **Objective** | Design, prototype, and test a modular UAV for lightweight package delivery |
| **Key Results** | 20-min flight with 1 kg payload · 95% static obstacle avoidance · 92% delivery accuracy in calm conditions |
| **Hardware Stack** | DJI F450 frame · Pixhawk · A2212/13T 1000KV motors · HC-SR04 ultrasonic · MG996R servo |
| **Software Stack** | PX4/ArduPilot · QGroundControl · MAVLink · Arduino companion controller |
| **Evidence Level** | Designed · Prototyped · Tested · Documented |
| **Limitations** | GPS-dependent (no SLAM/CV) · battery-limited endurance · wind-sensitive accuracy |

---

## 2. What Is This?

A final-year Mechatronics Engineering capstone project focused on designing, prototyping, and testing a cost-effective autonomous delivery drone optimized for lightweight packages in urban environments. The system integrates a modular DJI F450 frame, Pixhawk autopilot, GPS waypoint navigation, ultrasonic obstacle detection, and a custom servo-actuated payload delivery mechanism.

**Honest Terminology Note:** This project uses **GPS waypoint navigation** and **ultrasonic obstacle detection**. It does **not** implement SLAM, computer vision, or fully autonomous dynamic path planning. Those technologies were investigated during the literature review but were not implemented in the final prototype due to budget and time constraints.

---

## 3. Why Was It Built?

Traditional last-mile delivery methods are inefficient for lightweight packages:

- **Urban congestion** — Vans struggle in dense environments
- **High overhead** — Labor and vehicle maintenance costs outweigh small package value
- **Environmental impact** — Carbon emissions from inefficient routing
- **Remote access** — Difficulty reaching poor road infrastructure

Existing commercial drones are optimized for photography, surveillance, or mapping — not for precise, affordable lightweight package delivery. This project addresses that gap.

---

## 4. Objectives

| # | Objective | Status |
|---|-----------|:------:|
| 1 | Design an autonomous delivery drone optimized for lightweight packages (< 2 kg) | ✅ |
| 2 | Implement precise navigation and delivery systems | ✅ |
| 3 | Ensure regulatory compliance and safety standards | ✅ Documented |
| 4 | Evaluate performance and feasibility in real-world scenarios | ✅ Tested |

---

## 5. System Architecture

```mermaid
%%{init: {'theme':'base'}}%%
graph TB
    accTitle: Autonomous Delivery Drone System Architecture
    accDescr: Block diagram showing inputs (GPS, RC, ultrasonic, telemetry) flowing into Pixhawk autopilot, which processes signals and outputs to ESCs, payload servo, and ground control station.

    subgraph INPUTS
        GPS[Ublox NEO-M8N GPS]
        RC[Futaba RC Transmitter]
        US[HC-SR04 Ultrasonic]
        TELEM[3DR Telemetry 915MHz]
    end

    subgraph PROCESSING
        PIX[Pixhawk Autopilot]
        EKF[Extended Kalman Filter]
    end

    subgraph CONTROL
        ESC[4x ESCs]
        SERVO[Payload Servo]
        GCS[QGroundControl]
    end

    subgraph ACTUATION
        MOT[4x BLDC Motors]
        DOOR[Payload Door]
    end

    GPS --> PIX
    RC --> PIX
    US --> PIX
    TELEM --> GCS
    PIX --> EKF
    EKF --> PIX
    PIX --> ESC
    PIX --> SERVO
    PIX --> TELEM
    ESC --> MOT
    SERVO --> DOOR
```

### Payload Release Architecture (Dual-Controller)

```
┌─────────────┐   PWM     ┌──────────────┐   PWM    ┌─────────────┐
│  Pixhawk    │─────────▶│ Arduino UNO   │────────▶│ MG996R      │
│  (AUX out)  │  1000-    │ (Companion)  │          │ Servo       │
│             │  2000µs   │              │          │ (Door)      │
└─────────────┘           └──────────────┘          └─────────────┘
```

---

## 6. Hardware

| Component | Specification | Purpose |
|-----------|--------------|---------|
| Frame | DJI F450 Flame Wheel | X-frame chassis |
| Motors | BLDC A2212/13T 1000KV | Propulsion |
| ESCs | 30A | Motor speed control |
| Battery | TCB 5200mAh 35C 14.8V LiPo | Power source |
| Autopilot | Pixhawk | Navigation & control |
| GPS | Ublox NEO-M8N | Position estimation |
| Telemetry | 3DR Radio 915 MHz | Ground communication |
| Ultrasonic | HC-SR04 | Obstacle detection |
| Servo | MG996R | Payload door |
| Payload Box | Custom 3D-printed | Water-resistant containment |

**Full BOM:** [`hardware/BOM.csv`](hardware/BOM.csv)

---

## 7. Software & Firmware

| Layer | Software | Purpose |
|-------|----------|---------|
| Firmware | PX4 / ArduPilot | Flight control, sensor fusion |
| Ground Station | QGroundControl | Mission planning, telemetry |
| Communication | MAVLink | Telemetry protocol |
| Payload Control | Arduino UNO (companion) | Servo actuation with failsafe |
| Data Analysis | Python (pandas, matplotlib) | Flight data visualization |

---

## 8. Engineering Design Decisions

| Decision | Rationale | Trade-off |
|----------|-----------|-----------|
| X-frame F450 | Affordable, portable, sufficient thrust | Less redundancy than hexacopter |
| Ultrasonic (HC-SR04) | Low-cost, simple interface | ~4 m range, no 3D mapping |
| Servo door | Precise release, no CoG shift | Single point of failure |
| GPS waypoints | Reliable outdoor navigation | No indoor capability |
| Companion controller | Isolates payload from flight | Extra hardware weight |

Detailed analysis: [`docs/Design_Decisions.md`](docs/Design_Decisions.md)

---

## 9. Implementation

Milestones completed:

1. Frame assembly (F450 arms, PDB, landing gear)
2. Motor & ESC integration (soldered, calibrated)
3. Autopilot installation (Pixhawk, GPS, telemetry, RC)
4. Payload mechanism (3D-printed box + MG996R servo)
5. Sensor integration (HC-SR04 ultrasonic)
6. Software configuration (PX4 flash, QGroundControl setup)
7. Test flights (hover → waypoint → payload)

---

## 10. Testing & Results

### Flight Performance Data (n = 4)

| Test | Payload (kg) | Flight Time (min) | Energy (Wh) | Delivery Accuracy (m) |
|:---:|:---:|:---:|:---:|:---:|
| 1 | 0.5 | 25 | 200 | 1.5 |
| 2 | 1.0 | 20 | 220 | 1.2 |
| 3 | 1.5 | 18 | 240 | 1.8 |
| 4 | 2.0 | 15 | 260 | 1.0 |

**Raw data:** [`data/flight_data.csv`](data/flight_data.csv)
**Analysis:** [`software/analysis/fyp_data_analysis.py`](software/analysis/fyp_data_analysis.py)

![Flight Time vs Payload](media/performance_graphs/flight_time_vs_payload.png)
![Energy Consumption vs Payload](media/performance_graphs/energy_consumption.png)

### Obstacle Avoidance

| Scenario | Success Rate | Avg Evasion Time |
|----------|:---:|:---:|
| Static | 95% | 1.2 s |
| Dynamic (Slow) | 90% | 1.5 s |
| Dynamic (Fast) | 85% | 1.8 s |

### Delivery Accuracy vs Wind

| Wind (m/s) | Deviation (m) | Accuracy |
|:---:|:---:|:---:|
| 0 | 0.5 | 99% |
| 0.5 | 0.7 | 98% |
| 1.0 | 0.9 | 95% |
| 1.5 | 1.0 | 90% |

Detailed testing notes: [`docs/Testing_and_Results.md`](docs/Testing_and_Results.md)

---

## 11. Limitations

### Implemented vs. Explored

| Technology | Status |
|------------|--------|
| GPS Waypoint Navigation | ✅ Implemented |
| Ultrasonic Obstacle Detection | ✅ Implemented |
| Servo-Actuated Payload Door | ✅ Implemented |
| Pixhawk / PX4 Autopilot | ✅ Implemented |
| SLAM | ❌ Not Implemented (Literature only) |
| Computer Vision | ❌ Not Implemented (Literature only) |
| LiDAR | ❌ Not Implemented (Literature only) |

### System Limitations

1. **Battery Technology** — 25 min max (no payload), 15 min (2 kg payload)
2. **Environmental** — Wind > 1.5 m/s degrades accuracy
3. **Sensor Range** — Ultrasonic ~4 m, no small/soft obstacle detection
4. **Regulatory** — BVLOS restricted by NCAA (Nigeria) framework
5. **Indoor** — GPS-dependent, no indoor capability

---

## 12. Future Development

| Priority | Enhancement |
|----------|-------------|
| 1 | Integrate Raspberry Pi + OpenMV for vision-based landing (ArUco detection) |
| 2 | Upgrade to LiDAR/Time-of-Flight sensors |
| 3 | Implement SLAM for GPS-denied environments |
| 4 | Explore hydrogen fuel cells or solar augmentation |
| 5 | Automated battery swapping station |

---

## 13. Lessons Learned

1. **Systems Integration is Non-Trivial** — Bridging payload mechanics with flight software required careful PWM signal mapping and failsafe configuration.
2. **Data-Driven Design** — The inverse payload/time relationship demonstrates unavoidable trade-offs in UAV logistics.
3. **Safety is Paramount** — Rigorous pre-flight checklists, ESC calibration, and failsafe configuration are non-negotiable.
4. **Documentation Saves Time** — Calibration logs prevented hours of troubleshooting.
5. **Constraints Drive Innovation** — Using ultrasonic instead of LiDAR forced deeper understanding of sensor limitations.

---

## 14. Author's Note

This project taught me more about failure than any course. My first four ESC calibrations failed silently. The fifth worked. My first three flight tests ended in emergency disarm. The fourth hovered for six seconds. I spent three weeks reading through the Pixhawk source code trying to understand why the sensor fusion behaved the way it did — and it took me another two weeks to accept that the answer was "within spec." The drone flies. It doesn't fly autonomously the way I imagined at the start. But it flies honestly, and that matters more.

---

## 15. Repository Structure

```
autonomous-delivery-drone/
├── README.md
├── LICENSE
├── .gitignore
├── .gitattributes
├── .github/
│   └── workflows/
│       ├── python-lint.yml
│       └── markdown-check.yml
├── docs/
│   ├── Final_Year_Project_Report.pdf
│   ├── System_Architecture.md
│   ├── Design_Decisions.md
│   ├── Testing_and_Results.md
│   └── Regulatory_Considerations.md
├── hardware/
│   ├── BOM.csv
│   ├── schematics/
│   └── datasheets/
├── firmware/
│   └── payload_servo/
│       └── payload_servo.ino
├── software/
│   └── analysis/
│       ├── requirements.txt
│       ├── fyp_data_analysis.py
│       └── tests/
│           └── test_fyp_data.py
├── data/
│   ├── flight_data.csv
│   └── README.md
└── media/
    ├── photos/
    ├── videos/
    └── performance_graphs/
```

---

## 16. License & Contact

MIT License — see [LICENSE](LICENSE).

**Toluwanimi Jesusina** · [LinkedIn](https://www.linkedin.com/in/toluwanimi-jesusina-30b547241/) · [jesusinatoluwanimi@gmail.com](mailto:jesusinatoluwanimi@gmail.com)
```
