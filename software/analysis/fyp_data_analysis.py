"""
FYP Data Analysis — Autonomous Delivery Drone
Author: Toluwanimi Jesusina
Date: 2024
Description: Analysis of flight test data including payload vs. flight time,
             energy efficiency, obstacle avoidance, and delivery accuracy.
"""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import os

# Create output directory
os.makedirs("media/performance_graphs", exist_ok=True)

# =============================================================================
# DATASET 1: FLIGHT TIME VS PAYLOAD
# =============================================================================
flight_data = pd.DataFrame({
    "Payload_kg":      [0.5, 1.0, 1.5, 2.0],
    "Flight_Time_min": [25,  20,  18,  15],
    "Energy_Wh":       [200, 220, 240, 260],
    "Delivery_Acc_m":  [1.5, 1.2, 1.8, 1.0]
})

coeffs_time = np.polyfit(flight_data["Payload_kg"], flight_data["Flight_Time_min"], 2)
poly_time = np.poly1d(coeffs_time)

# Plot 1: Flight Time vs Payload
plt.figure(figsize=(10, 6))
plt.scatter(flight_data["Payload_kg"], flight_data["Flight_Time_min"],
            color="darkblue", s=100, label="Measured Data", zorder=5)
x_smooth = np.linspace(0.4, 2.1, 100)
plt.plot(x_smooth, poly_time(x_smooth), "r--", linewidth=2,
         label=f"Quadratic Fit")
plt.xlabel("Payload Capacity (kg)", fontsize=12)
plt.ylabel("Flight Time (minutes)", fontsize=12)
plt.title("Flight Time vs. Payload Capacity", fontsize=14, fontweight="bold")
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig("media/performance_graphs/flight_time_vs_payload.png", dpi=300)
plt.close()

# Plot 2: Energy Consumption
plt.figure(figsize=(10, 6))
plt.plot(flight_data["Payload_kg"], flight_data["Energy_Wh"],
         "o-", color="darkgreen", linewidth=2, markersize=10)
plt.xlabel("Payload (kg)", fontsize=12)
plt.ylabel("Energy Consumption (Wh)", fontsize=12)
plt.title("Energy Consumption vs. Payload", fontsize=14, fontweight="bold")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("media/performance_graphs/energy_consumption.png", dpi=300)
plt.close()

# Plot 3: Obstacle Avoidance
obstacle_data = pd.DataFrame({
    "Scenario": ["Static", "Dynamic Slow", "Dynamic Fast"],
    "Success_Rate": [95, 90, 85],
    "Evasion_Time_s": [1.2, 1.5, 1.8]
})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
bars1 = ax1.bar(obstacle_data["Scenario"], obstacle_data["Success_Rate"],
                color=["#2ecc71", "#f39c12", "#e74c3c"], edgecolor="black")
ax1.set_ylabel("Success Rate (%)", fontsize=12)
ax1.set_title("Obstacle Avoidance Success Rate", fontsize=13, fontweight="bold")
ax1.set_ylim(0, 100)

bars2 = ax2.bar(obstacle_data["Scenario"], obstacle_data["Evasion_Time_s"],
                color=["#3498db", "#9b59b6", "#e67e22"], edgecolor="black")
ax2.set_ylabel("Average Evasion Time (s)", fontsize=12)
ax2.set_title("Average Evasion Time", fontsize=13, fontweight="bold")

plt.tight_layout()
plt.savefig("media/performance_graphs/obstacle_avoidance.png", dpi=300)
plt.close()

# Plot 4: Delivery Accuracy vs Wind
wind_data = pd.DataFrame({
    "Wind_Speed_ms": [0, 0.5, 1.0, 1.5],
    "Accuracy_pct":  [99, 98, 95, 90]
})

plt.figure(figsize=(10, 6))
plt.plot(wind_data["Wind_Speed_ms"], wind_data["Accuracy_pct"],
         "o-", color="#c0392b", linewidth=2, markersize=10)
plt.xlabel("Wind Speed (m/s)", fontsize=12)
plt.ylabel("Delivery Accuracy (%)", fontsize=12)
plt.title("Delivery Accuracy vs. Wind Speed", fontsize=14, fontweight="bold")
plt.ylim(85, 100)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("media/performance_graphs/delivery_accuracy.png", dpi=300)
plt.close()

# Plot 5: Thrust vs Power Input
power_input = np.array([100, 200, 300, 400, 500, 600, 700, 800, 900, 1000])
velocity = 5.0
efficiencies = [0.70, 0.75, 0.80, 0.85, 0.90]
colors = ["#3498db", "#f39c12", "#2ecc71", "#e74c3c", "#9b59b6"]

plt.figure(figsize=(10, 6))
for eff, color in zip(efficiencies, colors):
    thrust = (power_input * eff) / velocity
    plt.plot(power_input, thrust, "o-", color=color, linewidth=2,
             markersize=5, label=f"Efficiency = {int(eff*100)}%")

plt.xlabel("Power Input (W)", fontsize=12)
plt.ylabel("Thrust (N)", fontsize=12)
plt.title("Thrust vs. Power Input at Varying Efficiencies (V = 5 m/s)",
          fontsize=14, fontweight="bold")
plt.grid(True, alpha=0.3)
plt.legend(loc="upper left")
plt.tight_layout()
plt.savefig("media/performance_graphs/thrust_vs_power.png", dpi=300)
plt.close()

print("All FYP analysis plots generated successfully.")
print(f"Flight time at 1kg payload: {poly_time(1.0):.1f} minutes")
print(f"Total dataset points: {len(flight_data) + len(obstacle_data) + len(wind_data)}")
