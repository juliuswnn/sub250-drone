"""Battery and ESC + motor pickers from my DSE sizing tool, kept as they were.

Changed: imports for the new folder layout (data/ holds the catalogues), and
best_esc_motor_system returns None instead of a text when nothing fits.
"""
from typing import List, Optional, Tuple

from data.battery_dataclasses import NON_DJI_BATTERIES, DroneBatteryPack
from data.motor_dataclass import DRONE_MOTORS, ESC_SYSTEMS, DroneMotor, EscSystem


##############################################################
#                   Mission Calculations                     #
##############################################################



def mission_energy(max_power: float, average_power: float, average_flight_time_s: float, 
                   number_of_flights: int, fraction_flight_max_power: float) -> float:
    if max_power <= 0.0:
        raise ValueError("max_power must be > 0.")
    if average_power < 0.0:
        raise ValueError("average_power must be >= 0.")
    if average_flight_time_s <= 0.0:
        raise ValueError("average_flight_time_s must be > 0.")
    if number_of_flights < 1:
        raise ValueError("number_of_flights must be >= 1.")
    if not (0.0 <= fraction_flight_max_power <= 1.0):
        raise ValueError("fraction_flight_max_power must be in [0, 1].")

    total_time_s = average_flight_time_s * number_of_flights
    total_time_h = total_time_s / 3600.0

    t_max_h = total_time_h * fraction_flight_max_power
    t_avg_h = total_time_h * (1.0 - fraction_flight_max_power)

    e = max_power * t_max_h + average_power * t_avg_h
    if e <= 0.0:
        raise ValueError("Computed mission energy is non-positive.")
    return e


def eff(eta_esc: float, eta_motor: float) -> float:
    """Makes the efficiency of the whole system.

    Raises:
        ValueError: If any efficiency is outside [0, 1].
    """
    for name, eta in (("eta_esc", eta_esc), ("eta_motor", eta_motor)):
        if not (0.0 <= eta <= 1.0):
            raise ValueError(f"{name} must be between 0 and 1.")

    eff_sys = eta_esc * eta_motor
    if eff_sys <= 0.0:
        raise ValueError("Overall system efficiency must be > 0.")

    return eff_sys


def compute_pack_energy(max_power: int, average_power: int, average_flight_time: int, number_of_flights: int,
                        percentage_flight_max_power: int, m_reserve: float, eta_esc: float, 
                        eta_motor: float, f_usable: float) -> float:
    """
    Compute required nominal pack energy [Wh], including reserve, system losses,
    and the usable fraction of capacity.

    Args:
        phases: Mission profile.
        m_reserve: Mission energy reserve factor (e.g. 0.2 for +20%).
        eta_esc, eta_motor, eta_prop: Component efficiencies (0–1).
        f_usable: Usable fraction of pack energy (0–1), e.g. 0.8 if you only use 80%.

    Returns:
        Required nominal battery pack energy in watt-hours.

    Raises:
        ValueError: For invalid reserve, efficiencies, or usable fraction.
    """
    if m_reserve < 0.0:
        raise ValueError("m_reserve must be >= 0.")
    if not (0.0 < f_usable <= 1.0):
        raise ValueError("f_usable must be in (0, 1].")

    e_mission = mission_energy(max_power, average_power, average_flight_time, number_of_flights,
                        percentage_flight_max_power)
    eff_sys = eff(eta_esc, eta_motor)

    required = (e_mission * (1.0 + m_reserve)) / (eff_sys * f_usable)
    if required <= 0.0:
        raise ValueError("Computed required pack energy is non-positive.")

    return required


def compute_required_current(max_power_needed: float, batt_voltage_v: float, 
                             eta_esc: float, eta_motor: float) -> float:
    """
    Approximate required battery current [A] for a given mechanical power demand.

    Args:
        max_power_needed: Mechanical power demand [W] (total).
        batt_voltage_v: Battery pack voltage [V].
        eta_esc, eta_motor, eta_prop: Component efficiencies (0–1).

    Returns:
        Required electrical current from the battery [A].

    Raises:
        ValueError: For invalid power, voltage, or efficiencies.
    """
    if max_power_needed <= 0.0:
        raise ValueError("max_power_needed must be > 0.")
    if batt_voltage_v <= 0.0:
        raise ValueError("batt_voltage_v must be > 0.")

    P_elec = max_power_needed / eff(eta_esc, eta_motor)
    current = P_elec / batt_voltage_v

    if current <= 0.0:
        raise ValueError("Computed required current is non-positive.")

    return current


##############################################################
#                   Battery Picker                           #
##############################################################
def pick_non_dji_batteries(
    max_power: int,
    average_power: int,
    average_flight_time: int,
    number_of_flights: int,
    percentage_flight_max_power: float,
    m_reserve: float,
    eta_esc: float,
    eta_motor: float,
    f_usable: float,
    v_bus: Optional[float] = None,
    voltage_tol: float = 0.0,
    max_weight_g: Optional[float] = None
) -> List[DroneBatteryPack]:
    """
    Select suitable NON-DJI batteries for the mission.

    Conditions:
    - Pack energy >= required mission energy (including reserve, losses, usable SOC window).
    - For every mission phase: I_phase <= I_max_cont (from C-rating).
    - Worst-case/peak current (based on max_power_needed) <= peak_current_factor * I_max_cont.
    - Optional: pack nominal voltage close to v_bus within voltage_tol.
    - Optional: mass <= max_weight_g.

    Returns a list sorted by mass_g (lightest first).
    """

    required_wh = compute_pack_energy(max_power, average_power, average_flight_time, number_of_flights,
                                    percentage_flight_max_power, m_reserve, eta_esc, eta_motor, f_usable)

    candidates: List[DroneBatteryPack] = []

    for pack in NON_DJI_BATTERIES:
        # 1) Energy capability
        pack_capacity_Ah = pack.capacity_mAh / 1000.0
        pack_energy_Wh = pack.voltage_V * pack_capacity_Ah
        if pack_energy_Wh < required_wh:
            continue

        # 2) Continuous current capability from C-rating against max required peak current
        I_max_cont = pack_capacity_Ah * pack.c_rating_cont
        I_peak_req = compute_required_current(max_power, pack.voltage_V, 
                                                eta_esc, eta_motor)
        if I_peak_req > I_max_cont:
            continue

        # 5) Voltage compatibility with desired DC bus (optional)
        if v_bus is not None:
            if abs(pack.voltage_V - v_bus) <= voltage_tol:
                continue

        # 6) Weight limit (optional)
        if max_weight_g is not None and pack.mass_g > max_weight_g:
            continue

        candidates.append(pack)

    # Sort by mass (lightest first)
    candidates.sort(key=lambda p: p.mass_g)
    return candidates


def print_candidates(candidates) -> None:
    """Print candidate battery options.

    Args:
        candidates: List of candidates batteries.
    """

    if not candidates:
        print("No candidate batteries found.")
        return  
    else:
        for i in range(0, 1):
            battery = candidates[i]
            print(f"Product: {battery.brand}, ")
            print(f"Model: {battery.name}, ")
            print(f"Energy: {battery.capacity_mAh/1000 * battery.voltage_V} Wh, ")
            print(f"Capacity: {battery.capacity_mAh} mAh, ")
            print(f"Voltage: {battery.voltage_V} V, ")
            print(f"Weight: {battery.mass_g} g,")
            print(f"Length: {battery.length_mm} mm,")
            print(f"Width {battery.width_mm} mm,")
            print(f"Height {battery.height_mm} mm,")
            print(f"Cost Battery {battery.price} euro")
            print()









##############################################################
#                   MOTOR Picker                             #
##############################################################

def compute_required_current_per_motor(max_power_needed: float, n_rotors: int, batt_voltage_v: float, 
                                       eta_esc: float, eta_motor: float) -> float:
    """
    Approximate continuous current per motor [A] needed at hover.
    eff_sys lumps ESC+motor+prop efficiency.
    """
    if n_rotors < 1:
        raise ValueError("n_rotors must be >= 1.")
    if max_power_needed <= 0.0:
        raise ValueError("max_power_needed must be > 0.")
    if batt_voltage_v <= 0.0:
        raise ValueError("batt_voltage_v must be > 0.")
    if not (0.0 < eta_esc <= 1.0):
        raise ValueError("eta_esc must be in (0, 1].")
    if not (0.0 < eta_motor <= 1.0):
        raise ValueError("eta_motor must be in (0, 1].")

    eff_sys = eff(eta_esc, eta_motor)
    if eff_sys <= 0.0:
        raise ValueError("Overall efficiency is non-positive.")

    P_mech = max_power_needed / n_rotors
    P_elec = P_mech / eff_sys
    return P_elec / batt_voltage_v


def motor_torque_calculation(motor: DroneMotor) -> float:
    """Compute the motor's maximum continuous torque from KV and current limit.

    This uses the BLDC torque constant conversion:
        Kt [N·m/A] = 9.55 / Kv [rpm/V]
    and then estimates maximum continuous torque as:
        T [N·m] = Kt * Imax_cont [A]

    Args:
        motor: DroneMotor instance containing:
            - kv_rpm_per_V: Motor velocity constant Kv in rpm/V (must be > 0).
            - max_cont_current_A: Maximum continuous current in A (must be > 0).

    Returns:
        Estimated maximum continuous torque in N·m.

    Raises:
        ValueError: If kv_rpm_per_V <= 0, max_cont_current_A <= 0,
            or if the computed torque is non-positive.
    """
    if motor.kv_rpm_per_V <= 0.0:
        raise ValueError("motor.kv_rpm_per_V must be > 0.")
    if motor.max_cont_current_A <= 0.0:
        raise ValueError("motor.max_cont_current_A must be > 0.")

    k_t = 9.55 / motor.kv_rpm_per_V
    torque = k_t * motor.max_cont_current_A
    if torque <= 0.0:
        raise ValueError("Computed motor torque is non-positive.")
    return torque


def battery_full_voltage(battery) -> float:
    """Voltage of a fully charged pack: 4.35 V/cell for HV LiPo, else 4.2 V/cell."""
    v_cell = 4.35 if "HV" in battery.chemistry.upper() else 4.2
    return battery.cells_s * v_cell


def esc_motor_compatible(esc: EscSystem, motor: DroneMotor, battery, n_rotors: int, max_power_needed_W: float, 
                         eta_esc: float, eta_motor: float, max_torque: int, torque_safety: int,
                         n_max_rpm: Optional[float] = None, kv_load_factor: float = 0.75) -> bool:
    """Return True if ESC+motor+battery is electrically feasible for the mission."""

    # 1) Voltage Check
    V_bus = battery.voltage_V

    # ESC voltage window
    if not (esc.min_voltage_V <= V_bus <= esc.max_voltage_V):
        return False

    # Motor max voltage
    if V_bus > motor.max_voltage_V:
        return False

    # Fully charged pack must stay within motor and ESC voltage ratings
    V_full = battery_full_voltage(battery)
    if V_full > motor.max_voltage_V or V_full > esc.max_voltage_V:
        return False

    # 2) Required current per motor at worst-case power
    I_req_motor = compute_required_current_per_motor(max_power_needed_W, n_rotors, V_bus, eta_esc, 
                                                     eta_motor)

    if I_req_motor > esc.max_cont_current_A:
            return False

    # Motor current limit
    if I_req_motor > motor.max_cont_current_A:
        return False

    # 3) Motor power limit (conservative: mechanical per motor vs motor max power)
    P_mech_per_motor = max_power_needed_W / n_rotors
    if P_mech_per_motor > motor.max_power_W:
        return False
    
    # 4) Torque check
    motor_torque = motor_torque_calculation(motor)
    max_torque_with_safety = max_torque * (1 + torque_safety)
    if max_torque_with_safety > motor_torque:
        return False

    # 5) KV checks (only when the required rotor speed is given)
    if n_max_rpm is not None:
        n_full_rpm = motor.kv_rpm_per_V * V_bus * kv_load_factor  # loaded speed at full throttle

        # 5a) Fast enough: motor must reach the rpm needed for max thrust
        if n_full_rpm < n_max_rpm:
            return False

        # 5b) Not too fast: prop power scales with rpm^3 (C_P = P / (rho n^3 D^5)),
        #     so at full throttle the prop asks P_max * (n_full / n_max)^3
        p_full_throttle = P_mech_per_motor * (n_full_rpm / n_max_rpm) ** 3
        if p_full_throttle > motor.max_power_W:
            return False

        # 5c) ...and the current at full throttle must stay within motor and ESC limits
        i_full_throttle = compute_required_current_per_motor(
            p_full_throttle * n_rotors, n_rotors, V_bus, eta_esc, eta_motor)
        if i_full_throttle > motor.max_cont_current_A or i_full_throttle > esc.max_cont_current_A:
            return False

        # 5d) ...and the battery must deliver all motors at full throttle (C-rating)
        i_batt_max = battery.capacity_mAh / 1000.0 * battery.c_rating_cont
        if i_full_throttle * n_rotors > i_batt_max:
            return False

    return True


def esc_motor_combinations(battery, n_rotors: int, max_power_needed_W: float, eta_esc: float,
                           eta_motor: float, max_torque: int, torque_safety: int,
                           n_max_rpm: Optional[float] = None,
                           kv_load_factor: float = 0.75) -> List[Tuple[EscSystem, DroneMotor]]:
    """Return all ESC–motor combinations that are electrically feasible."""

    combinations: List[Tuple[EscSystem, DroneMotor]] = []

    for esc in ESC_SYSTEMS:
        for motor in DRONE_MOTORS:
            if esc_motor_compatible(esc, motor, battery, n_rotors,
                                    max_power_needed_W, eta_esc, eta_motor, max_torque, torque_safety,
                                    n_max_rpm, kv_load_factor):
                combinations.append((esc, motor))

    return combinations


def best_esc_motor_system(battery, n_rotors: int, max_power_needed_W: float,
                          eta_esc: float, eta_motor: float, max_torque: int, torque_safety: int) -> Optional[Tuple[EscSystem, DroneMotor]]:
    """Return the lightest feasible ESC–motor combination for this drone."""

    candidates = esc_motor_combinations(battery=battery, n_rotors=n_rotors,
                                            max_power_needed_W=max_power_needed_W, eta_esc=eta_esc, 
                                            eta_motor=eta_motor, max_torque= max_torque, torque_safety=torque_safety)

    if not candidates:
        return None

    def total_mass_g(pair: Tuple[EscSystem, DroneMotor]) -> float:
        esc, motor = pair
        if "4-in-1" in esc.model:
            esc_mass = esc.weight_g
        else:
            esc_mass = esc.weight_g * n_rotors
        motors_mass = motor.weight_g * n_rotors
        return esc_mass + motors_mass

    candidates.sort(key=total_mass_g)
    return candidates[0]


def print_prop_system_option(option, n_rotors: int) -> None:
    """Nicely formatted printout for a selected propulsion system (DJI or ESC+motor)."""

    # Generic ESC + motor combination: option is a (EscSystem, DroneMotor) tuple
    if isinstance(option, tuple) and len(option) == 2 \
       and isinstance(option[0], EscSystem) and isinstance(option[1], DroneMotor):

        esc, motor = option
        if "4-in-1" in esc.model:
            esc_mass = esc.weight_g
        else:
            esc_mass = esc.weight_g * n_rotors
        motors_mass = motor.weight_g * n_rotors
        total_mass_g = esc_mass + motors_mass

        esc_price = esc.price_eur
        motor_price = motor.price_eur
        total_price = esc_price + motor_price

        print(f"  ESC model      : {esc.model}")
        print(f"  Motor model    : {motor.model}")
        print(f"  Bus voltage    : {esc.min_voltage_V:.1f}–{esc.max_voltage_V:.1f} V")
        print(f"  ESC cont. curr : {esc.max_cont_current_A:.1f} A")
        print(f"  Motor KV       : {motor.kv_rpm_per_V:.0f} rpm/V")
        print(f"  Motor max I    : {motor.max_cont_current_A:.1f} A")
        print(f"  Motor max P    : {motor.max_power_W:.0f} W")
        print(f"  ESC mass total : {esc_mass:.0f} g")
        print(f"  ESC length_mm  : {esc.length_mm:.0f} mm")
        print(f"  ESC width_mm   : {esc.width_mm:.0f} mm")
        print(f"  ESC height_mm  : {esc.height_mm:.0f} mm")
        print(f"  Motors mass    : {motors_mass:.0f} g")
        print(f"  Motors diameter_mm: {motor.diameter_mm:.0f} mm")
        print(f"  Motors height_mm: {motor.height_mm:.0f} mm")
        print(f"  Mass total     : {total_mass_g:.0f} g")
        print(f"  total price    : {total_price:.0f} Euro")
        return

    # Fallback
    raise TypeError("print_prop_system_option: unsupported option type")
