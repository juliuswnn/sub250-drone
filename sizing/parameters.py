"""Inputs for the sub-250 g sizing loop (main_sizing.py)."""

# Vehicle
DESIGN_MASS_KG = 0.250        # all-up mass used for thrust [kg]
N_ROTORS = 4
TW_AVG = 1.3                  # average thrust-to-weight [-]
TW_MAX = 3.0                  # maximum thrust-to-weight [-]

# Propeller aerodynamics
FIGURE_OF_MERIT = 0.5         # [-]
CT_STATIC = 0.10              # static thrust coefficient [-]

# Mission
AVG_FLIGHT_TIME_S = 300       # [s]
NUMBER_OF_FLIGHTS = 1
FRACTION_FLIGHT_MAX_POWER = 0.10
M_RESERVE = 0.2               # +20 % energy reserve
F_USABLE = 0.8                # usable fraction of pack energy

# Efficiencies and margins
ETA_ESC = 0.97
ETA_MOTOR = 0.90
TORQUE_SAFETY_FACTOR = 0.1

# Motor KV match
KV_LOAD_FACTOR = 0.75         # loaded rpm / (KV x V), rule of thumb

# Ranking: score = mass [g] + price [EUR] / EUR_PER_GRAM
EUR_PER_GRAM = 1.0            # 1 g lighter is worth 1 euro extra

# Search settings
MAX_BATTERY_MASS_G = None     # e.g. 120.0 to cap battery mass
N_TOP = 5                     # number of systems to print
