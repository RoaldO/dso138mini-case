---
# Printables listing for the DSO138mini case. `make scope-printables` copies this file and
# the part STLs to build/printables/dso138mini-case/. Text below the front matter is the
# description, in English (Printables audience).
name: Gridfinity case for the DSO138mini oscilloscope (2×2, leaning back 20°)
license: Creative Commons — Attribution — Noncommercial — Share Alike (CC BY-NC-SA 4.0)
category: Gadgets > Electronics
tags: [gridfinity, DSO138, DSO138mini, oscilloscope, case, enclosure, JYE Tech, workbench, PETG-CF]
---

A case for the JYE Tech **DSO138mini** oscilloscope kit that stands on a Gridfinity 2×2
base, leaning back 20° so you can read the display from your chair. All the controls work
from outside: the four push buttons through plungers, the three slide switches through a
window each (a tweezer tip moves them), and the two trimmers through small holes. The probe
plug and the micro-USB stay free.

The board is bolted to the back plate. The cover lifts off: it is held on by magnets and
located by pins in the display board's spare holes.

## Parts

| File | Qty | Notes |
|---|---|---|
| `back-plate.stl` | 1 | Carries the board on 4 bosses with M2 heat inserts |
| `cover.stl` | 1 | Front panel with the display window, the plunger guides and a lower block over the slide switches |
| `foot.stl` | 1 | Gridfinity 2×2 base with a wedge; the back plate stands in a pocket in it |
| `plungers-x4.stl` | 1 | The four button plungers, one file. Print them in a contrasting colour |

## Hardware

- 4 × heat insert M2, OD 3 × 4 mm long
- 4 × M2×6 bolt (M2×8 also fits)
- 20 × magnet 3 × 2 mm (10 in the back plate, 10 in the cover)
- Optional: 4 × magnet 6 × 2 mm in the Gridfinity feet
- Glue for the magnets (2K epoxy or CA)

The board's rubber feet come off: the bosses carry the board.

## Printing

- PETG or PETG-CF for the case parts (mine: matte black PETG-CF; a hardened nozzle for
  CF). PLA works too, the parts carry no real load. 0.2 mm layers.
- **Cover:** face down. It needs support only under the lower block over the switches,
  from the build plate. Use a support enforcer there; nothing else needs support.
- **Back plate:** flat on its back face, no support.
- **Foot:** upright on its Gridfinity feet, no support (steepest overhang 34° from
  vertical).
- **Plungers:** any filament; mine are light grey PLA, which stands out against the black.
- No brim normally.

## Assembly

1. Remove the board's rubber feet. Press the heat inserts into the bosses from the front.
2. Bolt the main board onto the back plate: the M2×6 bolts go in from the front of the main
   board, between the main board and the display board.
3. Glue the magnets in pairs: stack each pair first so the polarity is right, put a little
   glue in the pockets, then close the cover onto them and let it cure. Keep the protective
   film on the display until the glue is fully cured, otherwise CA fumes can leave a white
   bloom on it.
4. Drop the plungers into their guide tubes from inside the cover, then put the cover on.
5. Stand the back plate in the foot's pocket. I didn't glue it: it sits snugly, and loose
   it can stand wherever it suits.

**Labels (optional):** I put labels from a label printer on the cover for the buttons and
switches. Paper labels don't stick to textured PETG-CF, so I filled the label areas with a
thin coat of 2K epoxy first, stuck the labels on, and sealed them with a few thin coats of
spray varnish.

## Design

Modelled in build123d (Python), fully parametric, from measurements of the real board.
Every fit was checked on test slices first (panel positions, button guides, slide-switch
windows, back plate bosses, foot in the baseplate).

Want to adapt it? Source, design notes and the test slices:
https://github.com/RoaldO/dso138mini-case
