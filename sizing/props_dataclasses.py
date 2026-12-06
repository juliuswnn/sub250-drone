"""Two-blade propeller options from droneshop.nl (catalogue read on 2026-12-06).

Diameter, pitch and blade count come from the droneshop.nl product attributes;
weight (per propeller) from the product description. TODO (= float("nan")) means
droneshop did not show it. price_eur is for the whole pack.
Folding props and ducted/whoop props (< 2.5 inch) are left out.
"""
import math
from dataclasses import dataclass
from typing import List, Optional

TODO = float("nan")  # placeholder: value still to be looked up
INCH = 25.4


@dataclass
class Propeller:
    brand: str
    model: str
    diameter_in: float
    pitch_in: float
    blades: int
    weight_g: Optional[float]      # per propeller
    n_per_pack: int
    price_eur: float               # per pack
    in_stock: bool

    @property
    def diameter_mm(self) -> float:
        return self.diameter_in * INCH


DRONESHOP_PROPS: List[Propeller] = [
    # ---------------- 3 inch ----------------
    Propeller("HQProp", "T3x2",                    3.0, 2.0, 2, 0.95, 4, 2.50, True),
    Propeller("HQProp", "Durable T3x2",            3.0, 2.0, 2, TODO, 4, 2.50, False),
    Propeller("EMAX", "Nanohawk X Avia 3 inch",    3.0, TODO, 2, TODO, 4, 3.95, False),
    # ---------------- 4 inch ----------------
    Propeller("HQProp", "4x2.5",                   4.0, 2.5, 2, 1.7, 4, 2.95, True),
    Propeller("HQProp", "Durable T4x2.5",          4.0, 2.5, 2, 1.45, 4, 2.95, True),
    Propeller("Gemfan", "LR 4024",                 4.0, 2.4, 2, 1.6, 4, 2.95, False),  # 1.5 mm shaft
    Propeller("Eachine", "4045",                   4.0, 4.5, 2, TODO, 4, 3.95, True),
    Propeller("DALprop", "4045 Indestructible Bullnose", 4.0, 4.5, 2, TODO, 4, 1.79, False),
    # ---------------- 5 inch ----------------
    Propeller("Gemfan", "Long Range 5126 Durable", 5.1, 2.6, 2, 2.6, 4, 2.95, True),
    Propeller("Gemfan", "LR 5126",                 5.1, 2.6, 2, 3.8, 4, 2.95, False),  # 1.5 mm shaft
    Propeller("Gemfan", "5030",                    5.0, 3.0, 2, TODO, 4, 2.95, False),
    Propeller("Eachine", "5045",                   5.0, 4.5, 2, TODO, 4, 3.95, True),
    Propeller("Azure", "5050",                     5.0, 5.0, 2, TODO, 4, 2.49, False),
    Propeller("Gemfan", "5x5 Vortex",              5.0, 5.0, 2, 3.7, 2, 6.95, False),
    # ---------------- 6-7 inch (reference) ----------------
    Propeller("Gemfan", "Hurricane LR 6026",       6.0, 2.6, 2, 3.04, 4, 2.95, True),
    Propeller("HQProp", "6x4.3",                   6.0, 4.3, 2, 4.7, 4, 3.50, True),   # 5 mm shaft
    Propeller("Gemfan", "6030",                    6.0, 3.0, 2, TODO, 4, 3.95, False),
    Propeller("Gemfan", "6x4 Vortex",              6.0, 4.0, 2, 5.2, 2, 7.95, False),
    Propeller("Gemfan", "Long Range 7035 Durable", 7.0, 3.5, 2, 4.2, 4, 3.50, True),
    Propeller("Gemfan", "7042 Flash Durable",      7.0, 3.6, 2, 5.48, 4, 3.95, True),  # page lists pitch 3.6
    Propeller("HQProp", "Durable 7x4.5 POPO",      7.0, 4.5, 2, 6.6, 4, 3.50, True),
]


if __name__ == "__main__":
    for p in DRONESHOP_PROPS:
        w = "TODO" if math.isnan(p.weight_g) else f"{p.weight_g:.2f} g"
        print(f"  {p.diameter_in:4.1f}\" ({p.diameter_mm:5.1f} mm) x {p.pitch_in}  {w:>8s}  "
              f"{'IN ' if p.in_stock else 'OUT'}  {p.brand} {p.model}")