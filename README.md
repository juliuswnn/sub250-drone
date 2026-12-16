# sub250-drone
<img src="img/drone_v2.jpg" width="420" alt="Frame v2 with motors and props">

3D-printed quad under 250 g. Sized with my own Python tools, parts checked with a camera station.
My logbook, newest first.

**Now:** frame v2 printed, motors fit · 37 test coupons printed · station being built

## TODO
- list your print settings from the V2 pirnted frame and report in cad folder readme
- weigh V2 frame without the motors on it

## The drone
| | |
### Electronics and Hardware
|---|---|
| Props | HQProp Durable T4x2.5 (4") |
| Motors | EMAX ECO 1404 3700KV |
| ESC | SEQURE Blueson A2 65A 4-in-1 |
| Battery | Tattu R-Line 750 mAh 3S 95C, 62 g |
| FC / receiver | GEPRC F405 HD V3 (INAV) / RadioMaster XR1 ELRS |
| Frame | PLA, one piece, 34 g (v1) |
| Motor diagonal | 185 mm |
| Arm | 12 × 6 mm, 60 mm free length |
| Motor mount | dia 24 × 6 mm, M2 × 8 on 6.3 mm square |
| Battery tub | 62 × 33 × 23 mm inside |
| Mass | propulsion 119 g · ~174 g total · ~194 g with camera · limit 250 g |
| Power | hover 27 W · max 142 W · 22 519 rpm max |
| Battery energy | 8.32 Wh, need 7.23 Wh for 5 min |

### Sizing
From `python3 -m sizing.main_sizing`. Inputs: 250 g design mass, T/W 1.3 avg / 3.0 max, 5 min flight, FM 0.5, C_T 0.10.

**Propulsion** (best of 238 125 feasible systems, ranked on mass + price)
| | |
|---|---|
| Parts | HQProp T4x2.5 · EMAX ECO 1404 3700KV · Blueson A2 65A 4-in-1 · Tattu 750 mAh 3S |
| Mass / price | 119.2 g · €109.65 |
| Power | hover 27.2 W · avg 40.4 W · max 141.5 W |
| Rotor | max 22 519 rpm · 15.0 mN m per rotor |
| Battery energy | 8.32 Wh, need 7.23 Wh |

**Arm** (cantilever, 60 mm, printed shell: 4 walls + 5 top/bottom, infill ignored)
| | |
|---|---|
| Loads | flight 1.84 N · crash 24.5 N (10 g on one arm) |
| Allowed | 30.4 MPa (76 MPa × 0.6 knockdown / 1.5 SF) |
| 12 × 6 mm | crash 26.0 MPa · tip deflection 0.28 mm · f1 118 Hz (rotor hover 217 Hz) |


## Code

**Sizing** (repo root)
```bash
python3 -m sizing.main_sizing   # propulsion + arm table
python3 -m pytest               # 22 tests
```

**Inspection** (from `qc_detector/`)
```bash
python3 -m dataset.bolt_test --coupons 37   # Mac: empty sheet, fill in 1/0 per hole
python3 -m station.capture                  # Pi: one photo per coupon
python3 -m dataset.make_labels              # Mac
python3 -m dataset.split_dataset            # Mac
python3 -m model.train                      # Mac
python3 -m model.evaluate                   # Mac: threshold + test score
python3 -m model.export                     # Mac: NCNN for the Pi
python3 -m station.inspect                  # Pi: button → green / red / yellow
python3 -m pytest                           # 16 tests
```

### Detector Code Diagrams
<img src="img/detector_code.jpg" alt="Step by step how functions are called.">
<img src="img/detector_function_layout.png" alt="Which function calls which functions">

## Log
**16 Dec Pipeline diagrams and finsihed pipline**
- Some changes to the code and added tests to the pipeline.
- Dropped the drone/turntable mode: one photo per coupon → PASS / REJECT / DOUBT.
- Made two diagrams of how the code runs.


**13 Dec — frame v2 + coupons**
- Frame v2 printed, all 4 motors + props fit. Prop clearance tight but ok.
- Deck bridge over the battery tub sags worse than v1. Need to dig into bridging, else a screwed-on lid.
- 37 coupons on one plate: hole 2.3 / 2.4 / 2.5 mm, numbered, plate position noted.
- Defect detector almost done pipeline

**12 Dec — wider arms**
- Frame v1 wasn't solid: slicer prints a shell + infill. My arm sizing assumed solid.
- Way under the mass budget, so room to go bigger: arm 12 × 6 full length → 26.0 MPa. Mount 6 mm thick, bolts M2 × 8.
- Print profile: 4 walls, 5 top/bottom, 30 % gyroid, thick bridges, bridge 25–30 mm/s.

**11 Dec — station design**
- Rim around the light pad, a mold per part that clicks in with dovetails, LED strip on the sides, camera ~110 mm up.

**10 Dec — first drawing, the 9 mm was the diagonal**
- CAD in Fusion: mount, arm, body → combined into one printable frame.
- Motor diagonal 160 → 185 mm: the tub sits at prop height, at 160 the props hit it.
- First coupon: motor didn't fit. Spec says "9 × 9 mm".
- Measured over the bolt shanks: 6.27 mm side, 8.91 mm diagonal. So 9 mm = diagonal.
- New pattern 6.3 mm square, centre hole → dia 4.4 × 2.4 mm pocket. Second coupon fits. Hole size 2.4 mm.
- Frame v1 printed: **34 g** (budget 65 g). Whole drone ~174 g of 250 g.
- Deck bridge sags → tub cavity 22 → 23 mm for v2, so it doesn't pinch the battery.

**9 Dec — arm sizing**
- Rerun for 300 s flight: 9/9 checks pass.
- Arm loop as cantilever: PLA 2750 MPa / 76 MPa, knockdown 0.6, SF 1.5, crash 10 g on one arm.
- Picked 10 × 6 mm solid (24.5 MPa), tapering to 4 mm at the motor.
- Windows PC died → CAD in Fusion now.

**6 Dec — propulsion sizing**
- Took my DSE sizing tool, adapted it to a sub-250.
- Loop: prop → power + torque → battery → ESC + motor → rank on mass + price.
- Added checks: KV reaches max-thrust rpm, power/current at full throttle (P ∝ rpm³), full-charge voltage, battery C-rating.
- Picked: T4x2.5 + ECO 1404 3700KV + Blueson A2 + 3S 750 mAh. 119 g.
- FC F405 (INAV), ELRS receiver. Ordered motors, props, wiring. Electronics later, budget first.

**4 Dec — printer setup**
- Bambu A1, calibration run, 20 mm cube.

| Axis | Measured | Off |
|---|---|---|
| X | 19.92 mm | −0.08 |
| Y | 19.93 mm | −0.07 |
| Z | 20.00 mm | 0.00 |

- X/Y ~0.4 % small, Z spot on. Looks systematic, not scatter. Leaving shrink compensation at default for now.

---
Formulas: Bauersfeld & Scaramuzza 2022 · Bangura et al. 2016 · Brandt & Selig 2011.
