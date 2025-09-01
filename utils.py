def calculate_total_fuel_flow_with_dead_time(
    injector_dead_time_ms: float,
    flow_rate_cm3_per_min: float,
    engine_speed_rpm: int,
    duty_cycle_percent: float,
    num_cylinders: int = 1,
    engine_stroke: int = 2
) -> float:

    if duty_cycle_percent <= 0 or flow_rate_cm3_per_min <= 0 or engine_stroke not in [2, 4]:
        return 0.0

    if engine_stroke == 4:
        injections_per_min = engine_speed_rpm / 2
    else:
        injections_per_min = engine_speed_rpm
    ms_per_minute = 60_000
    time_per_event_ms = ms_per_minute / injections_per_min
    signal_on_time_ms = time_per_event_ms * (duty_cycle_percent / 100.0)
    effective_open_time_ms = max(signal_on_time_ms - injector_dead_time_ms, 0.0)
    effective_duty_fraction = effective_open_time_ms / time_per_event_ms
    effective_flow_per_injector = flow_rate_cm3_per_min * effective_duty_fraction
    total_flow = effective_flow_per_injector * num_cylinders

    return total_flow

