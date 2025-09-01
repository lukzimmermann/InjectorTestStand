import streamlit as st
import matplotlib.pyplot as plt
import numpy as np
from utils import calculate_total_fuel_flow_with_dead_time

st.set_page_config(layout="wide")
st.title('Injector Test Stand')

# --- Inputs ---
col1, col2, col3, col4 = st.columns(4)

with col1:
    injector_dead_time = st.number_input(
        label="Injector dead time (ms)",
        value=2.0,
        min_value=0.0,
        step=1.0,
        format="%.1f")

with col2:
    flow_rate = st.number_input(
        label="Flow rate (cm³/min)",
        value=200.0,
        min_value=10.0,
        step=1.0,
        format="%.1f")

with col3:
    engine_speed = st.number_input(
        label="Engine speed (1/min)",
        value=3000,
        min_value=1000,
        max_value=7000,
        step=100)

with col4:
    duty_cycle = st.number_input(
        label="Duty cycle (%)",
        value=25,
        min_value=0,
        max_value=100)

# --- Plot generation ---
rpm_range = np.arange(1000, 7100, 100)  # 1000 to 7000 in steps of 100
flow_values = []

for rpm in rpm_range:
    flow = calculate_total_fuel_flow_with_dead_time(
        injector_dead_time_ms=injector_dead_time,
        flow_rate_cm3_per_min=flow_rate,
        engine_speed_rpm=rpm,
        duty_cycle_percent=duty_cycle,
        num_cylinders=1,
        engine_stroke=2  # Assuming 2-stroke engine
    )
    flow_values.append(flow)

# Calculate the actual point
actual_flow = calculate_total_fuel_flow_with_dead_time(
    injector_dead_time_ms=injector_dead_time,
    flow_rate_cm3_per_min=flow_rate,
    engine_speed_rpm=engine_speed,
    duty_cycle_percent=duty_cycle,
    num_cylinders=1,
    engine_stroke=2
)

col_left, col_center, col_right = st.columns([1, 3, 1])

with col_center:
    fig, ax = plt.subplots()
    ax.plot(rpm_range, flow_values, label="Fuel Flow (cm³/min)", color="blue")
    ax.scatter(engine_speed, actual_flow, color="red", label=f"@ {engine_speed} RPM", zorder=5)
    ax.set_xlabel("Engine Speed (RPM)")
    ax.set_ylabel("Fuel Volume (cm³/min)")
    ax.set_title("Fuel Volume vs. Engine Speed")
    ax.set_ylim(-5.0, )
    ax.grid(True)
    ax.legend()
    st.pyplot(fig)

# --- Optional: Display actual value ---
st.markdown(f"##### 🔍 Flow at {engine_speed} RPM = **{actual_flow:.2f} cm³/min**")
