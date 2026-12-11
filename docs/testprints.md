# DSO138mini case — test prints

Model: `cad/scope_case/` (parameters in `params.py`). Decisions and what was considered:
[`design.md`](design.md).

Case parts and test slices print in **Tinmorry PETG-CF Black** (spool #18) on the
**Prusa MINI+** (hardened 0.4 nozzle), at 255 °C (middle of the label range). Cover and
panel slice: purpose `mooi`; back plate, foot and their slice: `sterk`. The controls
(plungers, slide caps) print in a contrasting colour — test their fit in **that**
filament.

`make scope-slices` → `build/scope-slice-<name>-v<N>.stl`, then slice each with
slicer-profiles (see the sliced folders in `build/sliced/`).

**Controls filament** (Roald, 2026-12-05): **eSUN PLA Basic Light Grey**, spool #24 — a
remnant (93 g) without a swatch, first in the swatch campaign; good contrast on matte
black, shows fingerprints less than white. Considered: Cold White #6 (most contrast, gets
dirty), Fire Engine Red #11, Orange #10 (has a swatch). Controls slice `sterk` with
`support_material=1`, `support_material_auto=1` (the base has 0 = enforcers only, which
gives no support at all) and `support_material_buildplate_only=1`: 21 min, 2.7 g, support
only under the three cap stems.

## Round 1 — front panel (positions)

`scope-slice-panel-v1`: the whole 2 mm front panel with the 4 locating columns and pins,
printed face down (~45 min, 13 g). Everything else hangs on these positions.

Lay it on the board, **scope switched on**, pins in the display-board holes:

1. **Pins** drop into the four display-board holes without forcing; the panel doesn't
   rock. The columns stop just above the display board (0.3 mm), they must not press it.
2. **Window**: no pixel row hidden on any side (draw a full-screen trace, look at all four
   edges). The panel covers the black glass border but not much more.
3. **Holes over parts**: every push button in the middle of its hole, every slide-switch
   knob inside its slot in both positions (with room for the 3.9 stem around it), both
   trimmers reachable through their holes.

| Complaint | Parameter (`params.py`) |
|---|---|
| Pins don't go in / panel sits crooked | `PIN_D` down, `PIN_CH` up; check `HOLE_IN` |
| Pixels hidden on one side | glass position `GLASS_L/R/TOP/BOT`; on all sides: `WIN_OVERLAP` down (max 2) |
| Too much glass border visible | `WIN_OVERLAP` up (≤ 2, Roald) |
| Button off-centre | `BTN_X0`, `BTN_X3`, `BTN_Y` |
| Knob off-centre in its slot | `SW_X`, `SW_DOWN`, `SW_TRAVEL` |
| Trimmer not reachable | `TRIM_X`, `TRIM_Y`, `TRIM_HOLE` |

## Round 2 — fits

Print after round 1 passes (positions in these slices follow from round 1).

**`scope-slice-buttons-v1`** — bottom strip of the cover: button row with the guide tubes,
bottom wall, the lowest magnet pocket on each side (~55 min, 11 g). With it: **4 plungers**
(`make scope`, `build/scope-controls.stl`) in the controls filament.

1. Plunger slides freely in its tube, doesn't tilt, the collar stops it at the tube end.
2. Put it over the board: each plunger presses its button with a click, and springs back.
3. Magnet pocket: a 3 × 2 magnet drops in loosely, with room for glue (don't glue yet).

| Complaint | Parameter |
|---|---|
| Plunger sticks / too loose in the tube | `PL_HOLE` (now 5.5 for a 5.0 plunger) |
| Button not pressed far enough / always pressed | `PL_GAP` (now 0.2) |
| Magnet tight / loose | `MAG_POCKET_D` (now 3.5) |

**`scope-slice-back-v1`** — bottom strip of the back plate (tongue, the two lower bosses, the
lowest magnet pockets), back face down, plus the left corner of the foot with the tongue
pocket (~50 min, 14 g).

1. **Heat inserts** (M2, OD 3 × 4): press them in with the iron, straight. They should
   sit firm, no plastic pushed up around them, the hole bottom not pushed through.
2. Bolt the main board on with M2×6 (wormed in between the boards): it pulls tight on
   the boss, the tip doesn't show at the back.
3. **Tongue in the pocket** of the foot corner: goes in by hand with a little play for 2K
   glue (0.15 per side), no rocking.
4. Magnet pockets as above; hold the button strip (round 2) against the back strip with a
   magnet pair in each: they hold, and the cover strip lies flat on the back plate.

| Complaint | Parameter |
|---|---|
| Insert loose / spins | `INSERT_HOLE` down (now 2.9) |
| Insert hard to press, plastic bulges | `INSERT_HOLE` up |
| Tongue tight / sloppy | `GLUE_CL` (now 0.15) |

## Round 3 — slide caps, then the real parts

Slide caps print on their side with **support under the stem only** (build plate only).
Print the three caps; check the support comes off, the stem slides in its slot with the cap
on the knob, both positions. If the support won't come off cleanly: fallback B (cap and stem
as two parts, glued) or C (a groove instead of the ridge) — see design.md.

**Print order of the real parts** (Roald, 2026-12-05), once the caps work: **back plate**
first (board can be mounted and used), then the **cover** (front), then the **foot**. The
controls are already printed (Light Grey).

Back plate printed 2026-12-05 (`build/scope-back.stl`, back v3 geometry): `sterk`, PETG-CF,
back face down, no support (no downward faces), 1h10, 24.9 g. Result (Roald, 2026-12-05): main
board mounted perfectly on the back plate (inserts, bolts, bosses). Back-plate magnets glued
the same evening (one pole up, marked). The display's protective film stays on until the glue
has fully cured (no white bloom on the display); same when the cover magnets are glued.
Cover printed 2026-12-05 (`build/scope-cover.stl`): `mooi`, PETG-CF, face down, support from the
bed under the low block only (option A; up to z 9.65), 2h17, 34.7 g.
Foot printed 2026-12-06 (`build/scope-foot.stl`): `sterk`, PETG-CF, upright on its feet, no
support (steepest overhang 34° from vertical), 3h38, 67.2 g. **Stopped at 3 %** (Roald): the feet have sharp
vertical corners (reach 29.3 mm on the diagonal vs 28.0 for the baseplate pocket's R4 corner →
they ride on the corners instead of dropping in) and no magnet holes. The phone stand's feet
have the same corner problem. Fix proposed: standard Gridfinity foot profile (R3.75, 0.8/1.8/2.15)
with Ø6.5 × 2.4 magnet holes, shared by both projects, plus a one-foot test slice.
Foot reprinted 2026-12-06 with the shared foot (after foot slice v1 passed): `sterk`, 3h46, 65.7 g.

Then the real parts: back plate and foot (tongue in the pocket, strut on the back face) —
**not glued** (Roald, 2026-12-06: the scope sits perfectly in the foot, and loose it can be
placed however it suits; considered: 2K glue as planned, permanent). If it ever rattles: a strip
of tape on the tongue (pocket has 0.15 play per side, `GLUE_CL`). Magnets glued in pairs (stack each pair first so the polarity is right,
glue, close the cover onto them), cover last.

### Finishing the cover (Roald, 2026-12-05)

Everything wet happens **before** the cover goes on the scope: no dust or varnish mist on the
display.

1. **Epoxy**: tape off the label areas (top wall: values; step wall: quantities, or the whole
   front if the panel-slice test says so), scuff + IPA, thin coat of slow 2K epoxy, cover lying
   level. Let it cure fully (24 h is the minimum; longer is better).
2. **Sand** the epoxy patches lightly, clean (IPA), let dry.
3. **Labels**: lay the printed strips flat first (out of the roll shape). Cut lengthwise along
   the ruler ticks, then shorten on the dotted lines. Stick them on so each text sits over its
   switch (all strips have the same width and spacing, so stack the value strips with their
   ends in line). Don't touch the labels with IPA.
4. **Varnish**: several thin coats of spray varnish over the labels, so the edges and seams are
   sealed (tested 2026-12-05/06: no reaction with the thermal print, also hours later). Let each
   coat dry.
5. Only when everything is dry: **mount** the cover on the scope.

## Round 5 — foot in the baseplate

**`scope-slice-foot-v1`** — one foot of the real foot with the base plate above it, cut at the
plate top, on its feet (`sterk`, 37 min, 10.4 g). Foot = the shared standard Gridfinity foot
(`cad/gridfinity.py`: R3.75 corners, 0.8/1.8/2.15 profile, 4 magnet holes Ø6.5 × 2.4).

1. Drops into a baseplate pocket by itself, sits flat, doesn't rock; plate lies on the baseplate.
2. A 6 × 2 magnet drops into each hole with room for glue, its top just below the surface.

| Complaint | Parameter (`cad/gridfinity.py`) |
|---|---|
| Foot tight in the pocket | `CLEAR` up (now 0.5) |
| Magnet tight / loose | `MAGNET_D` (now 6.5) |
| Magnet stands proud | `MAGNET_DEPTH` up (now 2.4) |

## Versions

| Slice | Version | Date | Changed | Result |
|---|---|---|---|---|
| panel | v1 | 2026-12-04 | first: WIN_OVERLAP 1.5, PIN_D 2.0, positions as measured | 2026-12-05: pass, Roald fully satisfied (pins, window, holes) |
| buttons | v1 | 2026-12-04 | first: PL_HOLE 5.5, PL_GAP 0.2, MAG_POCKET_D 3.5 | 2026-12-05: tubes centred over the buttons and don't press them; magnet pockets fine; tube bore measured ~5.3 (calipers; 5.5 drawn). Plunger test pending (Light Grey) |
| back | v1 | 2026-12-04 | first: INSERT_HOLE 2.9, GLUE_CL 0.15, MAG_POCKET_D 3.5 | 2026-12-05: insert holes fine inside, boss wall felt thin. Tongue in pocket: back plate 0.53 in from the foot edge (0.42 designed, centred) → fits, no change. Magnets: fit, button strip + back strip with a pair between them close without a gap. M2×6 bolt fits, clear of the solder joints. Roald removes the board's rubber feet (the bosses carry the board) |
| caps | v1 | 2026-12-05 | in `scope-controls-v1` (Light Grey): STEM_IN 2.3, STEM_SOCKET 3.0 | 2026-12-05: plungers fine. Print orientation (on the side, support under the stem) good (Roald). Caps go only ~halfway onto the knob (socket 3.0 of the 4.9 the knob stands proud) and tilt when pushed instead of moving the switch |
| caps | v2 | 2026-12-05 | STEM_SOCKET 3.0 → 4.4 (stem ends 0.9 above the switch body); fit ladder STEM_IN 2.2 / 2.1 / 2.0 = 1 / 2 / 3 dimples in the underside; pick the tightest that still goes on (with some effort is fine) | 2026-12-05: 2.2 goes on easily, 2.1 snugger, 2.0 snug — all still tilt on a bare switch (no panel to rest on). Stem too long to try with the panel slice (Roald) → 1 mm shorter |
| caps | v3 | 2026-12-05 | STEM_IN 2.0 (the snug one), STEM_SOCKET 4.4 → 3.4 (stem ends 1.9 above the switch body); 3 identical caps, no dimples. Test with the panel slice: cap plate rests on the panel while sliding → no tilt? | |
| caps | — | 2026-12-05 | **dropped**: caps v3 (stem 1 shorter) — the knob top is really 5.03 above a 1.08 PCB (not 10.16 / 1.6), 10.5 below the panel; a stem that long tilts, and the switches are stiff. Replaced by the low block (Roald) | |
| back | v2 | 2026-12-05 | BOSS_D 5.5 → 7.5, cut flat 0.2 from the cover wall (BOSS_WALL_GAP); ≥ 8 free under the board (Roald). Now 2 separate objects | |
| back | v3 | 2026-12-05 | PCB 1.6 → 1.08 (measured): the bolt tip goes 0.52 deeper, its clearance hole too (back face 0.87 closed). Not printed: v2 never printed either; the real back plate goes straight to print (Roald's order) | |
| top | v1 | 2026-12-05 | new: low block over the switch strip (front 7.8 above the PCB, deck 1.5, inside 0.4 above the probe plug 5.9), step wall 1.6 at 0.5 past the display-board edge, tweezer windows (knob + travel + 2.5 around), trimmer holes. Sliced `mooi` with support from the bed under the low block only (option A, Roald: sand it if needed): 1h02, 13 g | |
| foot | v1 | 2026-12-06 | new: shared standard Gridfinity foot (R3.75, stepped profile, 4 magnet holes Ø6.5 × 2.4) instead of square feet with one 2.5 chamfer | 2026-12-06: pass (Roald): fits the baseplate, magnets fit |
