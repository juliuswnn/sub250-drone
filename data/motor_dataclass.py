from dataclasses import dataclass
from typing import List, Optional

# ---------------------------------------------------------------------------
# Data classes
# ---------------------------------------------------------------------------

@dataclass
class EscSystem:
    """Represent one ESC option for multirotor / fixed-wing.

    Attributes
    ----------
    brand :
        Manufacturer name (e.g. "T-MOTORHOBBY").
    model :
        ESC model name (e.g. "F55A PRO III 6–8S 4IN1").
    max_cont_current_A :
        Maximum continuous current per ESC channel [A].
    max_peak_current_A :
        Maximum peak/burst current per ESC channel [A].
    min_voltage_V :
        Minimum operating voltage [V].
    max_voltage_V :
        Maximum operating voltage [V].
    cells_min :
        Minimum supported LiPo cell count.
    cells_max :
        Maximum supported LiPo cell count.
    firmware :
        Firmware / protocol family (e.g. "BLHeli_32", "AM32").
    weight_g :
        ESC mass [g], including cables if relevant.
    price_eur :
        Unit price [EUR].
    """
    brand: str
    model: str
    max_cont_current_A: float
    max_peak_current_A: float
    min_voltage_V: float
    max_voltage_V: float
    cells_min: int
    cells_max: int
    firmware: str
    weight_g: float
    length_mm: float
    width_mm: float
    height_mm: float
    price_eur: float


@dataclass
class DroneMotor:
    """Represent one brushless drone motor option.

    Attributes
    ----------
    brand :
        Manufacturer name (e.g. "T-MOTORHOBBY").
    model :
        Motor model name (e.g. "F40 PRO IV 2306.5 1950KV").
    kv_rpm_per_V :
        Motor KV rating [rpm/V].
    max_voltage_V :
        Maximum recommended operating voltage [V].
    max_cont_current_A :
        Maximum continuous current [A].
    max_power_W :
        Maximum continuous electrical power [W].
    weight_g :
        Motor mass [g], without prop.
    application :
        Intended use (e.g. "FPV racing", "cinematic", "fixed-wing").
    price_eur :
        Unit price [EUR].
    """
    brand: str
    model: str
    kv_rpm_per_V: float
    max_voltage_V: float
    max_cont_current_A: float
    max_power_W: float
    weight_g: float
    diameter_mm:float
    height_mm: float
    application: str
    price_eur: float


# ---------------------------------------------------------------------------
# ESC list
# ---------------------------------------------------------------------------

ESC_SYSTEMS: List[EscSystem] = [

    # --- F Series Racing Power (category 180) ---

    EscSystem(
        brand="HolyBro",
        model="Tekko32 F4 Metal 4-in-1 65A ESC (AM32)",
        max_cont_current_A=65.0,
        max_peak_current_A=75.0,
        min_voltage_V=11.1,
        max_voltage_V=25.2,
        cells_min=4,
        cells_max=6,
        firmware="AM32",
        weight_g=15.8,
        length_mm =43.0,
        width_mm=44.0,
        height_mm=5.0, 
        price_eur=75.61,
    ),

    EscSystem(
        brand="T-MOTORHOBBY",
        model="F35A 3–6S AM32 Single ESC",
        max_cont_current_A=35.0,
        max_peak_current_A=45.0,
        min_voltage_V=11.1,
        max_voltage_V=22.2,
        cells_min=3,
        cells_max=6,
        firmware="AM32",
        weight_g=4.3,
        length_mm =29.0,
        width_mm=17.0,
        height_mm=5.0, 
        price_eur=24.33,
    ),

    EscSystem(
        brand="T-MOTORHOBBY",
        model="F55A Pro II 3–6S AM32 4-in-1 ESC w/ BEC",
        max_cont_current_A=55.0,
        max_peak_current_A=75.0,
        min_voltage_V=11.1,
        max_voltage_V=22.2,
        cells_min=3,
        cells_max=6,
        firmware="AM32",
        weight_g=17.5,
        length_mm=45.0,
        width_mm=41.0,
        height_mm=7.3,
        price_eur=84.84,
    ),

    EscSystem(
        brand="T-MOTORHOBBY",
        model="F60A 8S 4IN1 20×20 Racing ESC",
        max_cont_current_A=60.0,
        max_peak_current_A=70.0,
        min_voltage_V=14.8,
        max_voltage_V=29.6,
        cells_min=4,
        cells_max=8,
        firmware="BLHeli_32",
        weight_g=14.0,
        length_mm=47.1,
        width_mm=36.3,
        height_mm=5.18,
        price_eur=75.48,
    ),

    EscSystem(
        brand="T-MOTORHOBBY",
        model="F66A MINI 6S 4IN1",
        max_cont_current_A=66.0,
        max_peak_current_A=77.0,
        min_voltage_V=11.1,
        max_voltage_V=22.2,
        cells_min=3,
        cells_max=6,
        firmware="BLHeli_32",
        weight_g=21.0,
        length_mm=43.0,
        width_mm=34.0,
        height_mm=13.5,
        price_eur=116.71,
    ),

    EscSystem(
        brand="T-MOTORHOBBY",
        model="F45A 6S Individual ESC",
        max_cont_current_A=45.0,
        max_peak_current_A=55.0,
        min_voltage_V=7.4,
        max_voltage_V=22.2,
        cells_min=2,
        cells_max=6,
        firmware="BLHeli_32",
        weight_g=17.5,
        length_mm=39.0,
        width_mm=18.0,
        height_mm=5.0,
        price_eur=28.55,
    ),

    # --- P & Cinematic series ESCs ---

    EscSystem(
        brand="T-MOTORHOBBY",
        model="P60A V2 ESC",
        max_cont_current_A=60.0,
        max_peak_current_A=70.0,
        min_voltage_V=11.1,
        max_voltage_V=22.2,
        cells_min=3,
        cells_max=6,
        firmware="BLHeli_32",
        weight_g=22.0,
        length_mm=41.0,
        width_mm=45.0,
        height_mm=7.2,
        price_eur=83.88,
    ),

    EscSystem(
        brand="T-MOTORHOBBY",
        model="C80A 5–12S ESC",
        max_cont_current_A=80.0,
        max_peak_current_A=100.0,
        min_voltage_V=18.5,
        max_voltage_V=44.4,
        cells_min=5,
        cells_max=12,
        firmware="BLHeli_32",
        weight_g=32.0,
        length_mm=55.0,
        width_mm=28.0,
        height_mm=10.0,
        price_eur=117.47,
    ),

    # --- Fixed-wing (F3P) ESCs ---

    EscSystem(
        brand="T-MOTORHOBBY",
        model="AM06A 1–2S F3P plane ESC",
        max_cont_current_A=6.0,
        max_peak_current_A=8.0,
        min_voltage_V=3.7,
        max_voltage_V=7.4,
        cells_min=1,
        cells_max=2,
        firmware="Unknown",
        weight_g=1.1,
        length_mm=18.55,
        width_mm=9.45,
        height_mm=4.0,
        price_eur=18.39,
    ),

    EscSystem(
        brand="T-MOTORHOBBY",
        model="AM16A 2–4S F3P plane ESC 3D/4D",
        max_cont_current_A=16.0,
        max_peak_current_A=25.0,
        min_voltage_V=0.0,
        max_voltage_V=0.0,
        cells_min=2,
        cells_max=4,
        firmware="Unknown",
        weight_g=8.5,
        length_mm=12.0,
        width_mm=24.0,
        height_mm=6.2,
        price_eur=16.71,
    ),

    # --- ESCs: droneshop.nl (read 2026-12-06) ---
    EscSystem(
        brand='Aikon',
        model='SEFM 20A 2-4S',
        max_cont_current_A=20.0,
        max_peak_current_A=30.0,
        min_voltage_V=7.4,
        max_voltage_V=16.8,
        cells_min=2,
        cells_max=4,
        firmware='BLHeli_S',
        weight_g=6.0,
        length_mm=22.0,
        width_mm=11.0,
        height_mm=float("nan"),
        price_eur=12.95,
    ),

    EscSystem(
        brand='Aikon',
        model='AK32 35A 2-4S',
        max_cont_current_A=35.0,
        max_peak_current_A=45.0,
        min_voltage_V=7.4,
        max_voltage_V=16.8,
        cells_min=2,
        cells_max=4,
        firmware='BLHeli_32',
        weight_g=9.0,     # Incl. kabels
        length_mm=26.0,
        width_mm=14.0,
        height_mm=float("nan"),
        price_eur=24.95,
    ),

    EscSystem(
        brand='T-Motor',
        model='F35A 32bit 3-6S',
        max_cont_current_A=35.0,
        max_peak_current_A=45.0,
        min_voltage_V=11.1,
        max_voltage_V=25.2,
        cells_min=3,
        cells_max=6,
        firmware='AM32',
        weight_g=4.3,     # Excl. kabels (6.7g - 8.1g incl. kabels)
        length_mm=29.0,
        width_mm=17.0,
        height_mm=5.0,
        price_eur=29.95,
    ),

    EscSystem(
        brand='Foxeer',
        model='Reaper Mini 45A 128K 4-in-1',
        max_cont_current_A=45.0,
        max_peak_current_A=65.0,
        min_voltage_V=11.1,
        max_voltage_V=25.2,
        cells_min=3,
        cells_max=6,
        firmware='BLHeli_32',
        weight_g=10.0,
        length_mm=40.5,
        width_mm=33.0,
        height_mm=5.5,
        price_eur=99.0,
    ),

    EscSystem(
        brand='HDZero',
        model='Halo 70A 4-in-1',
        max_cont_current_A=70.0,
        max_peak_current_A=100.0,
        min_voltage_V=11.1,
        max_voltage_V=33.6,
        cells_min=3,
        cells_max=8,
        firmware='AM32',
        weight_g=13.4,
        length_mm=43.0,
        width_mm=33.0,
        height_mm=float("nan"), 
        price_eur=85.0,
    ),

    EscSystem(
        brand='TBS',
        model='Lucid 6S 60A 4-in-1',
        max_cont_current_A=60.0,
        max_peak_current_A=70.0,
        min_voltage_V=11.1,
        max_voltage_V=25.2,
        cells_min=3,
        cells_max=6,
        firmware='AM32',
        weight_g=13.81,
        length_mm=44.0,
        width_mm=34.0,
        height_mm=float("nan"),   # Niet gepubliceerd door TBS
        price_eur=59.95,
    ),

    EscSystem(
        brand='SEQURE',
        model='Blueson A2 65A 2-6S 4-in-1',
        max_cont_current_A=65.0,
        max_peak_current_A=120.0,
        min_voltage_V=7.4,
        max_voltage_V=25.2,
        cells_min=2,
        cells_max=6,
        firmware='AM32',
        weight_g=17.0,
        length_mm=45.5,
        width_mm=42.5,
        height_mm=6.0,
        price_eur=39.95,
    ),

    EscSystem(
        brand='T-Motor',
        model='V50A SE 4-in-1',
        max_cont_current_A=50.0,
        max_peak_current_A=60.0,
        min_voltage_V=11.1,
        max_voltage_V=25.2,
        cells_min=3,
        cells_max=6,
        firmware='BLHeli_32',
        weight_g=12.3,
        length_mm=44.4,
        width_mm=41.0,
        height_mm=5.8,
        price_eur=72.95,
    ),


    EscSystem(
        brand='T-Motor',
        model='Velox V45A Lite 4-in-1',
        max_cont_current_A=45.0,
        max_peak_current_A=55.0,  # Burst (10s)
        min_voltage_V=11.1,
        max_voltage_V=25.2,
        cells_min=3,
        cells_max=6,
        firmware='BLHeli_S',
        weight_g=13.0,
        length_mm=41.6,
        width_mm=39.4,
        height_mm=6.3,
        price_eur=52.95,
    ),

    EscSystem(
        brand='T-Motor',
        model='Velox V50A 3-6S 4-in-1',
        max_cont_current_A=50.0,
        max_peak_current_A=55.0,
        min_voltage_V=11.1,
        max_voltage_V=25.2,
        cells_min=3,
        cells_max=6,            # Let op: wordt ook met BLHeli_32 geleverd
        firmware='BLHeli_S',
        weight_g=18.5,            # Incl. kabel (18.45g)
        length_mm=45.4,
        width_mm=43.8,
        height_mm=8.0,
        price_eur=69.5,
    ),

    EscSystem(
        brand='SpeedyBee',
        model='BL32 50A 4-in-1',
        max_cont_current_A=50.0,
        max_peak_current_A=55.0,
        min_voltage_V=11.1,
        max_voltage_V=25.2,
        cells_min=3,
        cells_max=6,
        firmware='BLHeli_32',
        weight_g=19.2,
        length_mm=45.6,
        width_mm=40.0,
        height_mm=8.8,
        price_eur=79.95,
    ),

    EscSystem(
        brand='T-Motor',
        model='Pacer 60A V2 4-in-1',
        max_cont_current_A=60.0,
        max_peak_current_A=70.0,
        min_voltage_V=11.1,
        max_voltage_V=25.2,
        cells_min=3,
        cells_max=6,
        firmware='BLHeli_32',
        weight_g=22.0,
        length_mm=45.0,
        width_mm=41.0,
        height_mm=7.2,
        price_eur=105.0,
    ),
]


# ---------------------------------------------------------------------------
# Motor
# ---------------------------------------------------------------------------

DRONE_MOTORS: List[DroneMotor] = [

    # --- F Series Racing Power ---

    DroneMotor(
        brand="T-MOTORHOBBY",
        model="F40 PRO IV 2306.5 1950",
        kv_rpm_per_V=1950.0,
        max_voltage_V=25.2,
        max_cont_current_A=42.0,
        max_power_W=1012.0,
        weight_g=30.8,
        diameter_mm=27.9,
        height_mm=29.8,
        application="FPV racing/freestyle",
        price_eur=21.75,
    ),

    DroneMotor(
        brand="T-MOTORHOBBY",
        model="F50 5'' Racing Motor",
        kv_rpm_per_V=2150.0,
        max_voltage_V=25.2,
        max_cont_current_A=54.8,
        max_power_W=435.0,
        weight_g=28.56,
        diameter_mm=27.0,
        height_mm=29.5,
        application="FPV racing",
        price_eur=24.26,
    ),

    DroneMotor(
        brand="T-MOTORHOBBY",
        model="F40PROV 2306.5 Advanced Extreme Flight Racing",
        kv_rpm_per_V=1950.0,
        max_voltage_V=25.2,
        max_cont_current_A=55.5,
        max_power_W=1354.0,
        weight_g=34.5,
        diameter_mm=27.8,
        height_mm=31.4,
        application="FPV racing",
        price_eur=21.75,
    ),

    DroneMotor(
        brand="T-MOTORHOBBY",
        model="F60 Pro V 2207.5 1750",
        kv_rpm_per_V=1950.0,
        max_voltage_V=25.2,
        max_cont_current_A=49.3,
        max_power_W=1216.0,
        weight_g=33.9,
        diameter_mm=26.8,
        height_mm=31.7,
        application="FPV racing",
        price_eur=22.59,
    ),

    DroneMotor(
        brand="T-MOTORHOBBY",
        model="F60 Pro V-LV 2207.5 1950",
        kv_rpm_per_V=1950.0,
        max_voltage_V=25.2,
        max_cont_current_A=48.3,
        max_power_W=1191.0,
        weight_g=32.4,
        diameter_mm=26.8,
        height_mm=30.8,
        application="FPV racing",
        price_eur=23.43,
    ),

    DroneMotor(
        brand="T-MOTORHOBBY",
        model="F60 PRO IV V2.0 2207.5 1750",
        kv_rpm_per_V=1950.0,
        max_voltage_V=22.2,
        max_cont_current_A=42.0,
        max_power_W=949.0,
        weight_g=33.4,
        diameter_mm=26.8,
        height_mm=32.7,
        application="FPV racing",
        price_eur=22.59,
    ),

    DroneMotor(
        brand="T-MOTORHOBBY",
        model="F80 PRO 2408 1900",
        kv_rpm_per_V=1900.0,
        max_voltage_V=22.2,
        max_cont_current_A=49.2,
        max_power_W=1122.0,
        weight_g=39.7,
        diameter_mm=29.0,
        height_mm=33.1,
        application="FPV long range/power",
        price_eur=22.59,
    ),

    DroneMotor(
        brand="T-MOTORHOBBY",
        model="F90 2806.5 1300",
        kv_rpm_per_V=1950.0,
        max_voltage_V=22.2,
        max_cont_current_A=53.6,
        max_power_W=1302.0,
        weight_g=46.6,
        diameter_mm=33.4,
        height_mm=34.7,
        application="FPV long range",
        price_eur=25.10,
    ),

    # --- P Series Freestyle Power ---

    DroneMotor(
        brand="T-MOTORHOBBY",
        model="P1604 3.5\" freestyle sub 250g",
        kv_rpm_per_V=2850.0,
        max_voltage_V=25.2,
        max_cont_current_A=15.8,
        max_power_W=394.6,
        weight_g=11.6,
        diameter_mm=20.8,
        height_mm=15.5,
        application="FPV freestyle (3.5\")",
        price_eur=16.71,
    ),

    DroneMotor(
        brand="T-MOTORHOBBY",
        model="P1804",
        kv_rpm_per_V=2400.0,
        max_voltage_V=22.2,
        max_cont_current_A=16.0,
        max_power_W=379.8,
        weight_g=14.3,
        diameter_mm=22.9,
        height_mm=25.2,
        application="FPV freestyle (4\")",
        price_eur=17.55,
    ),

    DroneMotor(
        brand="T-MOTORHOBBY",
        model="PACER V2 P2207",
        kv_rpm_per_V=1950.0,  # 1750/1950 KV variants in reality
        max_voltage_V=22.2,
        max_cont_current_A=39.3,
        max_power_W=878.0,
        weight_g=33.7,
        diameter_mm=28.1,
        height_mm=31.0,
        application="FPV freestyle",
        price_eur=18.39,
    ),

    DroneMotor(
        brand="T-MOTORHOBBY",
        model="PACER V2 P2306 1950",
        kv_rpm_per_V=1950.0,
        max_voltage_V=25.2,
        max_cont_current_A=39.7,
        max_power_W=949.0,
        weight_g=31.7,
        diameter_mm=28.6,
        height_mm=30.0,
        application="FPV freestyle",
        price_eur=18.39,
    ),

    DroneMotor(
        brand="T-MOTORHOBBY",
        model="F2004 racing/long range motor",
        kv_rpm_per_V=1700.0,
        max_voltage_V=25.2,
        max_cont_current_A=21.2,
        max_power_W=432.37,
        weight_g=16.4,
        diameter_mm=24.3,
        height_mm=17.25,
        application="FPV freestyle",
        price_eur=17.96,
    ),

    # --- V Series / VELOX ---

    DroneMotor(
        brand="T-MOTORHOBBY",
        model="V3115 Cinematic FPV Motor",
        kv_rpm_per_V=900.0,
        max_voltage_V=50.4,
        max_cont_current_A=83.0,
        max_power_W=1894.0,
        weight_g=113.1,
        diameter_mm=37.20,
        height_mm=51.10,
        application="cinematic",
        price_eur=41.90,
    ),

    DroneMotor(
        brand="T-MOTORHOBBY",
        model="V3120 Cinematic FPV Drone Motor",
        kv_rpm_per_V=700.0,
        max_voltage_V=48.0,
        max_cont_current_A=79.4,
        max_power_W=2453.0,
        weight_g=148.1,
        diameter_mm=37.20,
        height_mm=56.10,
        application="cinematic",
        price_eur=47.91,
    ),

    DroneMotor(
        brand="T-MOTORHOBBY",
        model="VELOX V2 V2207 1750",
        kv_rpm_per_V=1950.0,
        max_voltage_V=25.2,
        max_cont_current_A=45.8,
        max_power_W=1003.0,
        weight_g=35.2,
        diameter_mm=27.5,
        height_mm=31.35,
        application="budget FPV",
        price_eur=11.75,
    ),

    DroneMotor(
        brand="T-MOTORHOBBY",
        model="VELOX V2306 V2.0",
        kv_rpm_per_V=1950.0,
        max_voltage_V=16.8,
        max_cont_current_A=34.1,
        max_power_W=850.0,
        weight_g=32.0,
        diameter_mm=27.9,
        height_mm=30.3,
        application="budget FPV",
        price_eur=11.75,
    ),

    DroneMotor(
        brand="T-MOTORHOBBY",
        model="VELOX VELOCE V2207.5 1750",
        kv_rpm_per_V=1950.0,
        max_voltage_V=25.2,
        max_cont_current_A=39.0,
        max_power_W=873.0,
        weight_g=35.3,
        diameter_mm=27.6,
        height_mm=31.45,
        application="budget FPV",
        price_eur=14.69,
    ),

    DroneMotor(
        brand="T-MOTORHOBBY",
        model="VELOX VELOCE V2208 1750",
        kv_rpm_per_V=1950.0,
        max_voltage_V=25.2,
        max_cont_current_A=43.2,
        max_power_W=980.0,
        weight_g=37.2,
        diameter_mm=27.6,
        height_mm=31.95,
        application="budget FPV",
        price_eur=14.69,
    ),

    DroneMotor(
        brand="T-MOTORHOBBY",
        model="VELOX V2307 V2 1950",
        kv_rpm_per_V=1950.0,
        max_voltage_V=25.2,
        max_cont_current_A=40.4,
        max_power_W=974.0,
        weight_g=35.1,
        diameter_mm=28.6,
        height_mm=30.95,
        application="budget FPV",
        price_eur=14.69,
    ),

    DroneMotor(
        brand="T-MOTORHOBBY",
        model="VELOX VELOCE V2306.5 V2",
        kv_rpm_per_V=1950.0,
        max_voltage_V=25.2,
        max_cont_current_A=37.4,
        max_power_W=902.0,
        weight_g=33.2,
        diameter_mm=28.6,
        height_mm=30.45,
        application="budget FPV",
        price_eur=14.69,
    ),

    # --- Cinematic Power motors ---

    DroneMotor(
        brand="T-MOTORHOBBY",
        model="Cine77",
        kv_rpm_per_V=977.0,
        max_voltage_V=25.2,
        max_cont_current_A=92.8,
        max_power_W=2019.0,
        weight_g=134.8,
        diameter_mm=43.8,
        height_mm=48.2,
        application="cinematic",
        price_eur=55.3,
    ),

    DroneMotor(
        brand="T-MOTORHOBBY",
        model="Cine66 2812 Professional Cinematic",
        kv_rpm_per_V=925.0,
        max_voltage_V=25.2,
        max_cont_current_A=50.5,
        max_power_W=1237.0,
        weight_g=76.4,
        diameter_mm=37.4,
        height_mm=39.95,
        application="cinematic",
        price_eur=38.54,
    ),

    # --- Micro Power motors ---
    DroneMotor(
        brand="T-MOTORHOBBY",
        model="M0803",
        kv_rpm_per_V=22000.0,  # multiple KV variants exist
        max_voltage_V=4.2,
        max_cont_current_A=5.46,
        max_power_W=22.66,
        weight_g=2.47,
        diameter_mm=10.6,
        height_mm=15.7,
        application="tinywhoop/micro FPV",
        price_eur=9.15,
    ),

    DroneMotor(
        brand="T-MOTORHOBBY",
        model="M0802 22000",
        kv_rpm_per_V=22000.0,
        max_voltage_V=4.2,
        max_cont_current_A=4.4,
        max_power_W=18.1,
        weight_g=1.91,
        diameter_mm=10.6,
        height_mm=12.2,
        application="tinywhoop/micro FPV",
        price_eur=9.15,
    ),

    DroneMotor(
        brand="T-MOTORHOBBY",
        model="M1103 Micro Motor",
        kv_rpm_per_V=8000.0,
        max_voltage_V=12.6,
        max_cont_current_A=18.4,
        max_power_W=284.0,
        weight_g=4.64,
        diameter_mm=14.5,
        height_mm=13.55,
        application="micro FPV",
        price_eur=9.99,
    ),

        DroneMotor(
        brand="T-MOTORHOBBY",
        model="F60 Pro V 2207.5 Brushless Racing Motor",
        kv_rpm_per_V=1750.0,
        max_voltage_V=25.2,
        max_cont_current_A=40.5,
        max_power_W=1002.8,
        weight_g=34.3,
        diameter_mm=26.8,
        height_mm=31.7,
        application="micro FPV",
        price_eur=23.10,
    ),

        DroneMotor(
        brand="T-MOTORHOBBY",
        model="F60 IV V2.0 For top racing",
        kv_rpm_per_V=1750.0,
        max_voltage_V=25.2,
        max_cont_current_A=31.07,
        max_power_W=709.3,
        weight_g=35.8,
        diameter_mm=26.8,
        height_mm=32.7,
        application="micro FPV",
        price_eur=23.10,
    ),

        DroneMotor(
        brand="T-MOTORHOBBY",
        model="F60 IV V2.0 For top racing",
        kv_rpm_per_V=1750.0,
        max_voltage_V=25.2,
        max_cont_current_A=31.07,
        max_power_W=709.3,
        weight_g=35.8,
        diameter_mm=26.8,
        height_mm=32.7,
        application="micro FPV",
        price_eur=23.10,
    ),

        DroneMotor(
        brand="T-MOTORHOBBY",
        model="F90 2806.5 Long Range Motor - 1300KV",
        kv_rpm_per_V=1300.0,
        max_voltage_V=25.2,
        max_cont_current_A=45.1,
        max_power_W=1059.0,
        weight_g=46.6,
        diameter_mm=33.4,
        height_mm=34.7,
        application="micro FPV",
        price_eur=29.90,
    ),

        DroneMotor(
        brand="T-MOTORHOBBY",
        model="F90 2806.5 Long Range Motor - 1500KV",
        kv_rpm_per_V=1500.0,
        max_voltage_V=25.2,
        max_cont_current_A=47.1,
        max_power_W=1089.0,
        weight_g=46.7,
        diameter_mm=33.4,
        height_mm=34.7,
        application="micro FPV",
        price_eur=29.90,
    ),

        DroneMotor(
        brand="T-MOTORHOBBY",
        model="Pacer V2 P2207 Powerful Freestyle 1750KV",
        kv_rpm_per_V=1750.0,
        max_voltage_V=25.2,
        max_cont_current_A=35.7,
        max_power_W=794.0,
        weight_g=33.3,
        diameter_mm=28.1,
        height_mm=31.0,
        application="micro FPV",
        price_eur=18.81,
    ),

        DroneMotor(
        brand="T-MOTORHOBBY",
        model="ITS 2306.5 6s 1750kv Freestyle FPV Motor",
        kv_rpm_per_V=1750.0,
        max_voltage_V=25.2,
        max_cont_current_A=36.0,
        max_power_W=849.0,
        weight_g=33.4,
        diameter_mm=29.3,
        height_mm=30.25,
        application="micro FPV",
        price_eur=24.90,
    ),

        DroneMotor(
        brand="T-MOTORHOBBY",
        model="ITS 2208 1750kv Smooth Freestyle FPV Motor",
        kv_rpm_per_V=1750.0,
        max_voltage_V=25.2,
        max_cont_current_A=39.0,
        max_power_W=922.0,
        weight_g=36.6,
        diameter_mm=28.74,
        height_mm=31.95,
        application="micro FPV",
        price_eur=25.76,
    ),

        DroneMotor(
        brand="T-MOTORHOBBY",
        model="FPV X Slattfpv Co-branded BrushlessFreestyle Motor 2306.3 - 1700KV",
        kv_rpm_per_V=1700.0,
        max_voltage_V=25.2,
        max_cont_current_A=34.7,
        max_power_W=856.7,
        weight_g=34.1,
        diameter_mm=28.6,
        height_mm=30.3,
        application="micro FPV",
        price_eur=22.25,
    ),

    # --- Motors: droneshop.nl (read 2026-12-06) ---
    DroneMotor(
        brand='T-Motor',
        model='M1103 8000KV',
        kv_rpm_per_V=8000.0,
        max_voltage_V=12.6,       # Let op: T-Motor geeft voor de 8000KV 2-4S (tot 16.8V) op
        max_cont_current_A=18.4,  # Peak current (10s)
        max_power_W=284.0,        # Max power (10s)
        weight_g=4.61,            # Sommige spec-sheets vermelden 4.64g incl. kabel
        diameter_mm=14.5,
        height_mm=13.55,
        application='1.6-2 inch toothpick / whoop, 1.5 mm shaft',
        price_eur=12.95,
    ),

    DroneMotor(
        brand='EMAX',
        model='ECO 1106 4500KV',
        kv_rpm_per_V=4500.0,
        max_voltage_V=12.6,
        max_cont_current_A=11.6,  # Peak current (3S)
        max_power_W=146.0,        # Max power (3S)
        weight_g=6.7,             # Excl. kabels
        diameter_mm=14.2,
        height_mm=18.6,           # Totale lengte incl. as is 19.9mm
        application='2.5-3 inch micro, 1.5 mm shaft',
        price_eur=11.95,
    ),

    DroneMotor(
        brand='GEPRC',
        model='SPEEDX2 1104 7500KV',
        kv_rpm_per_V=7500.0,
        max_voltage_V=12.6,
        max_cont_current_A=13.2,
        max_power_W=155.0,
        weight_g=5.2,
        diameter_mm=14.0,
        height_mm=11.0,
        application='2-2.5 inch micro',
        price_eur=13.95,
    ),

    DroneMotor(
        brand='EMAX',
        model='ECO 1404 3700KV',
        kv_rpm_per_V=3700.0,
        max_voltage_V=16.8,
        max_cont_current_A=12.0,
        max_power_W=170.0,
        weight_g=8.6,
        diameter_mm=18.8,
        height_mm=18.2,
        application='2.5-4 inch, M2 on 6.3 mm square (spec "9x9" = diagonal), 1.5 mm shaft',
        price_eur=12.95,
    ),

    DroneMotor(
        brand='Foxeer',
        model='Datura 1404 3850KV',
        kv_rpm_per_V=3850.0,
        max_voltage_V=16.8,
        max_cont_current_A=15.3,
        max_power_W=226.0,
        weight_g=9.0,
        diameter_mm=19.2,
        height_mm=16.9,
        application='3-3.5 inch toothpick, 9x9 M2 mount',
        price_eur=16.95,
    ),

    DroneMotor(
        brand='T-Motor',
        model='F1404 3800KV',
        kv_rpm_per_V=3800.0,
        max_voltage_V=16.8,
        max_cont_current_A=20.0,  # Peak current (60s)
        max_power_W=304.0,        # Nieuwste revisie vermeldt 316.0W
        weight_g=9.3,
        diameter_mm=17.9,
        height_mm=16.6,
        application='2.5-4 inch micro long range',
        price_eur=17.95,
    ),

    DroneMotor(
        brand='VCI',
        model='Spark 1408 2750KV',
        kv_rpm_per_V=2750.0,
        max_voltage_V=25.2,       # Aanbevolen: 6S
        max_cont_current_A=17.2,  # Max current (6S, GF D75-3)
        max_power_W=412.8,        # Max power (6S, GF D75-3)
        weight_g=16.4,            # Incl. kabels
        diameter_mm=19.0,
        height_mm=20.0,           # Spec-sheets vermelden 20.0 - 20.4mm
        application='3.5-4 inch',
        price_eur=14.95,
    ),

    DroneMotor(
        brand='EMAX',
        model='ECO 1407 3300KV',
        kv_rpm_per_V=3300.0,
        max_voltage_V=16.8,       # 2-4S
        max_cont_current_A=17.7,  # Peak current (10s)
        max_power_W=280.0,        # Max power (10s)
        weight_g=13.7,            # Excl. kabels
        diameter_mm=18.8,
        height_mm=25.5,           # Totale lengte incl. M5-as is 31.2mm
        application='3-4 inch',
        price_eur=12.95,
    ),

    DroneMotor(
        brand='T-Motor',
        model='P1604 2850KV',
        kv_rpm_per_V=2850.0,
        max_voltage_V=25.2,       # 6S
        max_cont_current_A=15.8,  # Peak current (10s/60s)
        max_power_W=394.6,        # Max power (10s/60s)
        weight_g=11.6,            # Incl. kabels
        diameter_mm=20.8,
        height_mm=15.5,
        application='3.5-4 inch, sub-250',
        price_eur=19.95,
    ),

    DroneMotor(
        brand='EMAX',
        model='ECO II 2004 3000KV',
        kv_rpm_per_V=3000.0,
        max_voltage_V=25.2,
        max_cont_current_A=32.0,
        max_power_W=810.0,
        weight_g=16.4,
        diameter_mm=24.7,
        height_mm=19.2,
        application='3-5 inch, 12x12 M2 mount, 1.5 mm T-mount shaft',
        price_eur=15.95,
    ),

    DroneMotor(
        brand='EMAX',
        model='ECO II 2004 2400KV',
        kv_rpm_per_V=2400.0,
        max_voltage_V=25.2,
        max_cont_current_A=25.0,
        max_power_W=630.0,
        weight_g=16.6,
        diameter_mm=24.7,
        height_mm=19.2,
        application='4-5 inch, 12x12 M2 mount, 1.5 mm T-mount shaft',
        price_eur=15.95,
    ),

    DroneMotor(
        brand='T-Motor',
        model='F2004 3000KV',
        kv_rpm_per_V=3000.0,
        max_voltage_V=21.0,
        max_cont_current_A=30.1,
        max_power_W=460.0,
        weight_g=16.4,
        diameter_mm=24.3,
        height_mm=17.25,
        application='3 inch cinewhoop / 4-5 inch toothpick, 12x12 mount',
        price_eur=22.95,
    ),

    DroneMotor(
        brand='T-Motor',
        model='F2004 1700KV',
        kv_rpm_per_V=1700.0,
        max_voltage_V=25.2,
        max_cont_current_A=21.2,
        max_power_W=503.0,
        weight_g=16.4,
        diameter_mm=24.3,
        height_mm=17.25,
        application='4-5 inch 6S ultralight, 12x12 mount',
        price_eur=22.95,
    ),

    DroneMotor(
        brand='BrotherHobby',
        model='VY 2004 Ultralight 2100KV',
        kv_rpm_per_V=2100.0,
        max_voltage_V=25.2,
        max_cont_current_A=13.4,
        max_power_W=214.0,
        weight_g=14.9,
        diameter_mm=24.6,
        height_mm=16.4,
        application='5 inch sub-250, 12x12 M2 mount, 1.5 mm shaft',
        price_eur=23.95,
    ),

    DroneMotor(
        brand='T-Motor',
        model='F2203.5 2850KV',
        kv_rpm_per_V=2850.0,
        max_voltage_V=16.8,
        max_cont_current_A=31.4,
        max_power_W=734.0,
        weight_g=17.4,
        diameter_mm=26.8,
        height_mm=26.45,
        application='3.5-5 inch',
        price_eur=20.95,
    ),

    DroneMotor(
        brand='EMAX',
        model='ECO II 2207 1900KV',
        kv_rpm_per_V=1900.0,
        max_voltage_V=25.2,
        max_cont_current_A=45.0,
        max_power_W=1130.0,
        weight_g=33.4,
        diameter_mm=27.5,
        height_mm=33.2,
        application='5-5.5 inch freestyle, 16x16 M3 mount, M5 shaft',
        price_eur=18.95,
    ),

    DroneMotor(
        brand='EMAX',
        model='ECO III 2306 1900KV',
        kv_rpm_per_V=1900.0,
        max_voltage_V=25.2,
        max_cont_current_A=46.0,
        max_power_W=1160.0,
        weight_g=29.4,
        diameter_mm=28.9,
        height_mm=31.8,
        application='5-5.5 inch freestyle',
        price_eur=19.95,
    ),

    DroneMotor(
        brand='EMAX',
        model='ECO III 2807 1300KV',
        kv_rpm_per_V=1300.0,
        max_voltage_V=25.2,
        max_cont_current_A=55.0,
        max_power_W=1390.0,     # was 1.390 (typo)
        weight_g=49.6,
        diameter_mm=34.8,
        height_mm=34.9,
        application='7 inch long range',
        price_eur=23.95,
    ),
]