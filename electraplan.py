from math import sqrt

def three_phase_current(power_kw, voltage_v, power_factor):
    if voltage_v <= 0 or not 0 < power_factor <= 1 or power_kw < 0:
        raise ValueError('Check power, voltage and power factor inputs')
    return power_kw * 1000 / (sqrt(3) * voltage_v * power_factor)

def voltage_drop_percent(current_a, length_m, voltage_v, resistance_ohm_km, reactance_ohm_km, power_factor):
    if min(length_m, voltage_v) <= 0:
        raise ValueError('Length and voltage must be positive')
    sin_phi = sqrt(max(0, 1-power_factor**2))
    drop_v = sqrt(3)*current_a*(length_m/1000)*(resistance_ohm_km*power_factor+reactance_ohm_km*sin_phi)
    return drop_v/voltage_v*100

def transformer_loading_percent(total_kw, power_factor, transformer_kva):
    if transformer_kva <= 0:
        raise ValueError('Transformer rating must be positive')
    return total_kw/power_factor/transformer_kva*100