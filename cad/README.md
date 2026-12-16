# CAD

Fusion. Three parts (motor mount, arm, body) → combined into one printable frame with Derive + Combine.
No bolts between parts, no seam at the arm root.

# Dimensions — frame v2 (current)

One printed part (PLA Basic), modelled in Fusion. Units mm unless noted.

## Overall
| | |
|---|---|
| Motor diagonal (centre to centre) | 185 |
| Motor centres from middle | ±65.4 in x and y |
| Frame span over the motor mounts | 209 |
| Prop tip to prop tip (4", diagonal) | ~287 |
| Body height (bottom to top of deck) | 27.2 |

## Body (battery tub + deck)
| | |
|---|---|
| Tub inside | 62 × 33 × 23 (battery 60 × 31 × 21) |
| Tub wall / bottom | 1.6 / 1.2 |
| Wall where the arms join | 2.5 |
| Back | open (battery slides in from the back) |
| Deck | 65 × 36 × 3, spans 33 over the tub |
| Stack holes | 4 × M3 heat-set inserts, 30.5 × 30.5 |

## Arm
| | |
|---|---|
| Section | 12 × 6, constant over the length |
| Free length (body → motor centre) | ~60 |
| Bottom | flush with the tub bottom (flat on the print bed) |

## Motor mount
| | |
|---|---|
| Pad | dia 24 × 6 |
| Bolt pattern | 4 × M2 on a 6.3 × 6.3 square |
| Motor holes | dia 2.4 |
| Centre pocket | dia 4.4 × 2.4 deep (shaft clip), 3.6 solid below |
| Motor bolts | M2 × 8 |

## Printed with
0.2 mm layers · 4 walls · 5 top / 5 bottom layers · 30 % gyroid · thick bridges, bridge 25–30 mm/s, fan 100 % · no support

## Mass
| | |
|---|---|
| CAD volume v1 | 36 614 mm³ → 45.4 g if solid |
| Weighed v1 | 34 g |
| Weighed v2 | not yet |

## Not in the model yet
Pi Zero 2 W + camera mount (front) · antenna tab (back) · strap slots for the battery

# CAD LOG
**13 Dec — frame v2**
- Printed, motors and props fit. Prop clearance tight but ok.

**12 Dec — wider arms**
- Frame v1 is a shell with infill, not solid.
- Plenty of mass left, so: arm **12 × 6 over the full length** .

**10 Dec — first drawing**
- Motor diagonal 160 → **185**. The battery tub sits at prop height.
- Bolt pattern 9 × 9 → **6.3 × 6.3**. Spec's "9 × 9" turned out to be the diagonal (measured: 6.27 side, 8.91 diagonal).
- Centre hole dia 5 through → **dia 4.4 × 2.4 pocket**, so the holes that moved inwards keep material around them.
- Motor holes **2.4** after a test print with 2.3 / 2.4 / 2.5.
- Frame v1 printed: **34 g**, budget 65 g. Whole drone ~174 g of the 250 g design mass → lots of margin.
- Deck sagged over the tub.

**9 Dec — first sizing**
- Arm loop in `main_sizing.py`.
- Picked 10 × 6 at the body, tapering to 4 at the motor.
- Motor mount 4 thick, M2 × 6.
