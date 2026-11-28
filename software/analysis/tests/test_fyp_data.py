"""
Unit tests for FYP data analysis.
Run with: pytest tests/
"""

import pytest
import numpy as np
import pandas as pd
from pathlib import Path

DATA_PATH = Path(__file__).parent.parent.parent / "data" / "flight_data.csv"

@pytest.fixture
def flight_data():
    return pd.read_csv(DATA_PATH)

def test_data_file_exists():
    assert DATA_PATH.exists(), f"Data file not found: {DATA_PATH}"

def test_data_row_count(flight_data):
    assert len(flight_data) == 4, "Expected 4 rows (n=4 test flights)"

def test_data_columns(flight_data):
    expected = ["Test_ID", "Payload_kg", "Flight_Time_min",
                "Energy_Consumption_Wh", "Delivery_Accuracy_m"]
    for col in expected:
        assert col in flight_data.columns, f"Missing column: {col}"

def test_payload_range(flight_data):
    assert flight_data["Payload_kg"].min() >= 0.5
    assert flight_data["Payload_kg"].max() <= 2.0

def test_flight_time_decreases_with_payload(flight_data):
    sorted_data = flight_data.sort_values("Payload_kg")
    times = sorted_data["Flight_Time_min"].values
    for i in range(len(times) - 1):
        assert times[i] > times[i+1], "Flight time should decrease as payload increases"

def test_energy_increases_with_payload(flight_data):
    sorted_data = flight_data.sort_values("Payload_kg")
    energies = sorted_data["Energy_Consumption_Wh"].values
    for i in range(len(energies) - 1):
        assert energies[i] < energies[i+1], "Energy should increase with payload"

def test_no_nulls(flight_data):
    assert not flight_data.isnull().any().any(), "Dataset contains null values"

def test_no_duplicates(flight_data):
    assert flight_data["Test_ID"].is_unique, "Duplicate Test_ID detected"
