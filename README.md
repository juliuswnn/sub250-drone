# sub250-drone
A 3D-printed sub-250 g quadcopter, sized with my own Python tools and quality-checked with a camera inspection bench.


## Progress log

### 2026-12-04 — Printer setup and baseline
- Bambu Lab A1, built-in calibration run.
- Printed a 20 mm XYZ calibration cube (PLA Basic grey, 0.20 mm, 2 walls, 15% infill).
- Caliper (Parkside digital caliper) zero checked (0.00 mm).

| Axis | Measured | Deviation |
|------|----------|-----------|
| X | 19.92 mm | −0.08 mm |
| Y | 19.93 mm | −0.07 mm |
| Z | 20.00 mm | 0.00 mm |

**Finding:** X and Y come out ~0.4% undersize, Z is exact. This looks like a
systematic offset (maybe from shrinkage), probably not random scatter.
I'm leaving the slicer's shrinkage compensation at default for batch 1, so the
effect shows up in the data, compensation is a candidate fix for batch 2.

### 2026-12-06 — Propulsion sizing & first parts ordered
- Re-used my sizing tool from my bachelor design project and adapted it to a sub-250 g quadcopter.
- New sizing loop: for every candidate propeller → required power and torque (momentum theory)
  → battery selection → ESC + motor selection → ranked by mass + price.
- Added physics checks so the result is actually flyable, not just "light":
  - motor KV reaches the rpm needed for max thrust (T/W = 3)
  - motor power and current at full throttle (prop power ∝ rpm³)
  - fully charged pack voltage within motor/ESC limits
  - battery C-rating can deliver all four motors at full throttle
  - final independent PASS/FAIL verification of every selected system
- Formulas backed by literature (Bauersfeld & Scaramuzza 2022; Bangura et al. 2016; Brandt & Selig 2011).
- Result: 4" HQProp T4x2.5 + EMAX ECO 1404 3700KV + SEQURE Blueson A2 4-in-1 + 3S 750 mAh LiPo.
  Propulsion ≈ 119 g, estimated all-up mass ≈ 199 g; all checks pass.
- Avionics chosen: F405 flight controller (INAV), ExpressLRS 2.4 GHz receiver.
- First parts ordered (motors, props, hardware, wiring); electronics follow after the frame design.
- All expensive parts come later because now im broke.

### Next
- Design the unibody frame in CATIA around the selected components.
- Print test coupons and verify dimensional accuracy.
- Build the Raspberry Pi 5 camera inspection bench.