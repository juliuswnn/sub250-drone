"""Sizing inputs for the sub-250 g drone: flight conditions, material, loads.

Change a number, rerun `python3 -m sizing.main_sizing`.
The actual design dimensions live in cad.
"""

# --- Vehicle
DESIGN_MASS_KG = 0.250        # all-up mass used for thrust [kg]
N_ROTORS = 4
TW_AVG = 1.3                  # average thrust-to-weight [-]
TW_MAX = 3.0                  # maximum thrust-to-weight [-]

# --- Propeller aerodynamics
FIGURE_OF_MERIT = 0.5         # [-]
CT_STATIC = 0.10              # static thrust coefficient [-]

# --- Mission
AVG_FLIGHT_TIME_S = 300       # [s]
NUMBER_OF_FLIGHTS = 1
FRACTION_FLIGHT_MAX_POWER = 0.10
M_RESERVE = 0.2               # +20 % energy reserve
F_USABLE = 0.8                # usable fraction of pack energy

# --- Efficiencies and margins
ETA_ESC = 0.97
ETA_MOTOR = 0.90
TORQUE_SAFETY_FACTOR = 0.1
KV_LOAD_FACTOR = 0.75         # loaded rpm / (KV x V), rule of thumb

# --- Ranking: score = mass [g] + price [EUR] / EUR_PER_GRAM
EUR_PER_GRAM = 1.0            # 1 g lighter is worth 1 euro extra
MAX_BATTERY_MASS_G = None     # e.g. 120.0 to cap battery mass

# --- Material: Bambu PLA Basic
PLA_BENDING_MODULUS_PA = 2750e6
PLA_BENDING_STRENGTH_PA = 76e6
PLA_DENSITY_KG_M3 = 1240.0
PRINT_KNOCKDOWN = 0.6         # printed part vs test bar
ARM_SAFETY_FACTOR = 1.5       # on the crash case

# --- Arm (cantilever, motor load at the tip)
ARM_LENGTH_M = 0.060          # body edge -> motor centre
CRASH_LOAD_FACTOR_G = 10.0    # assumption: hard landing on one arm
ARM_TIP_MASS_KG = 0.0086 + 0.00145 + 0.001   # motor + prop + screws
# Rayleigh: share of the arm mass that moves with the tip in mode 1 (33/140)
CANTILEVER_EFFECTIVE_MASS_FACTOR = 33.0 / 140.0

# Arm sections to try [mm]
ARM_WIDTHS_MM = (8, 10, 12)
ARM_HEIGHTS_MM = (3, 4, 5, 6, 8)

# --- Print process (Bambu A1, 0.4 mm nozzle):
PRINT_LINE_WIDTH_MM = 0.42
PRINT_LAYER_HEIGHT_MM = 0.20
PRINT_WALL_LOOPS = 4
PRINT_TOP_BOTTOM_LAYERS = 5
PRINT_INFILL_FRACTION = 0.30  # gyroid only counted for mass, not for strength


# =============================================================================
# Physical constants and unit conversions
# =============================================================================
G0 = 9.80665                  # [m/s^2]
RHO = 1.225                   #[kg/m^3]
INCH = 25.4
INCH_TO_M = 0.0254
MM_TO_M = 1e-3
M_TO_MM = 1e3
PA_TO_MPA = 1e-6
KG_TO_G = 1e3
RPS_TO_RPM = 60.0
