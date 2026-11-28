# Engineering Design Decisions

## 1. Frame Selection: DJI F450 X-Frame

**Chosen:** DJI F450 quadcopter frame.
**Rationale:** Low cost, wide availability, sufficient thrust-to-weight ratio, well-documented ecosystem.
**Alternatives Considered:** DJI M600 (too expensive), custom carbon frame (no fabrication shop).
**Trade-off:** Less payload capacity than hexacopter; no redundancy if one motor fails.

## 2. Obstacle Sensing: Ultrasonic (HC-SR04)

**Chosen:** Ultrasonic sensor.
**Rationale:** Low cost ($2), simple GPIO interface, adequate for forward-facing obstacle detection.
**Alternatives Considered:** LiDAR (too expensive ~$100+), Computer Vision (beyond project scope), Time-of-Flight (~$40+).
**Trade-off:** ~4 m range, sensitive to environmental noise, cannot detect soft/transparent obstacles.

## 3. Payload Release: Servo Door

**Chosen:** MG996R servo-actuated door on custom 3D-printed box.
**Rationale:** Precise control, minimal weight, does not shift center of gravity mid-flight.
**Alternatives Considered:** Winch mechanism (heavier), electromagnetic release (single-use).
**Trade-off:** Single point of failure; servo jam would prevent release.

## 4. Navigation: GPS Waypoints

**Chosen:** GPS waypoint navigation via Pixhawk.
**Rationale:** Reliable outdoor navigation, industry-standard, well-supported by QGroundControl.
**Alternatives Considered:** SLAM (not feasible within budget/time), visual odometry (required hardware not available).
**Trade-off:** No indoor capability; fails in GPS-denied environments.

## 5. Battery: LiPo 5200 mAh 4S

**Chosen:** TCB 5200mAh 35C 14.8V LiPo.
**Rationale:** High discharge rate, high energy density, standard for UAVs.
**Alternatives Considered:** Li-Ion (lower discharge rate), NiMH (heavier).
**Trade-off:** Limited flight time (~20–25 min); requires careful handling and charging.

## 6. Companion Controller for Payload

**Chosen:** Arduino UNO as companion controller.
**Rationale:** Isolates payload actuation from flight-critical PX4 stack; allows independent failsafe logic.
**Alternatives Considered:** Direct Pixhawk AUX control (fewer parts but riskier).
**Trade-off:** Extra hardware weight (~30 g), extra code to maintain.

## 7. Ultrasonic vs. LiDAR

Investigated both. LiDAR offers superior range (up to 40 m) and 3D mapping. However, project budget constrained the sensor choice to ultrasonic. This is a documented limitation of the delivered prototype, not a limitation of the design intent.
