# DSO138mini case — design and decisions

Moved from the gridfinity-workbench TODO (2026-12-11). Measurements, what was decided, and what
was considered and not done. Test prints: [`testprints.md`](testprints.md).

- **DSO138mini case** (concept, 2026-12-04): JYE Tech DSO138mini scope standing
  up (~20° back) on a 2x2 Gridfinity foot, controls operable from outside.
  - Measured by Roald (board frame: x width from the left edge, y from the top
    edge = switch side, z towards the viewer from the main PCB top):
    main board 71.26 × 82.65; display board 71.21 × 53.37, flush in x,
    centred in y (top at 14.57), PCB top z 12.36, glass +2.87 (z 15.23).
    M2 holes Ø2.44 in the display-board corners (centre 2.52 from both
    edges), aligned with holes through the main board. Rubber feet 3.29.
    Buttons Ø3.42, body z 3.77, top z 5.08, y 6.5 from the bottom, x 12.35 …
    58.5 evenly. Slide-switch knobs 2 × 2, top z 10.16 (body 4.87), x 22.5 /
    42.5 / 56.5, slide 4 mm in y, centre 9 from the top when down. Trimmers
    (offset, scale) x 34, y 3.7 and 11.11 — screwdriver holes only. JST test
    lead plug on the main board left of S1, x 9.10–16.52, 5.9 high, enters
    from the top edge. Micro-USB flat under the display PCB, flush with x 0,
    centre 12.7 below the display-board top.
  - Concept: stand = feet + solid wedge + back plate with 4 M2 bosses
    (self-tapping, pilot Ø1.7; M2.5 doesn't fit Ø2.44) + strut; cover = panel
    + walls, printed face down (a tilted top wall would be a 20° ceiling).
    Plungers Ø5 with a flange, hole Ø5.5. Each plunger slides in a guide
    tube (wall 1.2, OD 7.9) from the panel down to 0.5 mm above its collar:
    10.8 mm guided, max tilt 2.7° (Roald: a hole in a 2 mm panel alone would
    wobble). No tall parts around the buttons (Roald checked), so the tubes
    can run down to 7 mm above the main board. The collar stops the plunger falling out; the 20° lean keeps it
    resting on the button. Tubes print straight up (cover face down). Slide caps 7 × 14 with a socket
    (2.3 inside) over the knob, covering a 4.3 × 8.3 slot in both positions
    ("no weird slot"). Openings: JST top 8.2 × 6.7, USB left 12 × 8 (fits a
    cable overmold, not just the receptacle), trimmers Ø3. 2x2 fits: case
    77.3 wide. Viewer: https://claude.ai/artifact/MMigzJs5Q4bQenNFmFHAUW
  - **Low block over the slide switches** (Roald, 2026-12-05): the cover is two blocks of the
    same width — high over the buttons and display (front 17.53), low over the strip above the
    display board (front 7.8: deck inside 0.4 above the probe plug, the tallest part; knobs
    5.03, trimmers 5.17, plug 5.9 above a 1.08 PCB, all measured). Knobs worked with tweezers
    through a window each. Why: the slide caps tilted instead of switching — the knob ends
    10.5 below the panel (model had 10.16 from a datasheet and a 1.6 PCB), and the switches are
    stiff. Considered: caps with deeper/tighter sockets (v1–v3: still tilt), a guide tube per
    slot (Roald: the stiffness is in the sliding direction, a tube doesn't help), a recess per
    switch (more room needed, uglier), only lowering inside the 2 mm panel (gains 1.4 mm).
    Plunger buttons keep their length (shorter works worse, Roald).
    Concept/model viewer: https://claude.ai/artifact/UztJAimRrW9E4EJ14F2BLJ
  - Material: cover/stand in Tinmorry PETG-CF (matte, stiff; hardened nozzle).
    Not for ESD: CF-filled PETG is practically insulating; ESD-safe filament
    is a separate product — and a closed insulating case is fine here.
    Controls in a contrasting colour (orange?), fit-tested in that material;
    check that thin CF plungers don't snap.
  - Stand in two parts, glued with 2K glue (Roald): the foot (feet + base +
    wedge + strut) prints on its feet, the back plate prints flat on its back
    face — both faces clean, and the insert holes and magnet pockets in the
    back plate now print vertical (were lying on their side). Locating: a
    tongue on the back plate's bottom edge (1.5 long, 3 in from the sides) in a
    closed pocket in the wedge (0.15 glue clearance; a 2.5 mm heel behind the
    plate closes it); the strut ends flush on the back face as a second glue
    face. Pocket leaves ~1.45 mm of base plate under it.
  - Board mounting (Roald): M2×6 bolts from the front of the main board
    (wormed in between the boards; M2×8 also goes in fine) into heat inserts
    M2, OD 3 × 4 mm, pressed into the bosses from the front. Hole Ø2.9 (a bit
    under the knurl; check on a test slice, the hole prints lying on its side),
    4 mm deep, then Ø2.3 clearance to 0.5 below the bolt tip: back stays closed
    (1.4 mm). Boss Ø5.5 (1.3 wall; edge 0.27 from the cover wall).
    Considered: M2×8 (6.4 under the PCB vs 6.3 boss + plate: tip pokes out —
    would need a nub behind each boss); inserts 2.5/3 mm (less grip, no gain).
  - Slide caps get a grip ridge across the middle (Roald: flat caps slide
    badly): trapezoid 2.6 base / 1.0 top / 1.2 high on the 1.5 cap, square to
    the slide direction. Considered: several small ribs (less grip for a
    fingertip on a 14 mm cap).
  - Printing the slide caps (Roald chose A): on their side, so the cap + ridge
    profile prints exactly; the stem (3.9 wide, centred on the 7 mm cap) then
    floats 1.55 above the bed over its 10.6 length → support (build plate only,
    under the stem only; a support enforcer). That stem face sits inside the
    slot, hidden; it gets 0.1 extra clearance (SUPPORT_SIDE_CL). Rejected: cap
    face down (ridge on the bed), stem down (14 × 7 cap overhangs a 3.9 stem).
    Fallbacks if the support won't come off: B = cap + stem as two parts glued
    with 2K; C = a groove instead of the ridge, face down, no support.
    Plungers print upright, collar Ø7 on the bed.
  - Header pins on the display board (Roald): no higher than the display
    glass, so the panel (0.3 above the glass) clears them; nothing else above
    the display board except the 4 locating columns in its corner holes.
  - Cover locating: a column (Ø5) over each unused display-board hole, 0.3 mm
    clear of the board, with a chamfered Ø2 pin into the hole: it only
    centres, no load on the boards.
  - Cover closure: magnets, 5 pairs of Ø3 × 2 per side wall (cover wall end
    face ↔ back plate front face). Glued, not press-fit (Roald): pockets
    Ø3.5 × 2.2 (small holes print ~0.15 undersize → ~0.15 glue gap, 0.2 under).
    Side walls 2.5 → 5.2 mm (0.85 around a pocket): case 82.7 wide, still
    inside 2x2 (83.5). Test slice: a strip of side wall with 2 pairs.
    Considered: through-bolts from the front clamping everything (rejected by
    Roald: too much force on the boards), screws from behind into side lugs
    (case ~83 wide, lower screws hard to reach), 6×2 magnets (walls ~8 mm,
    doesn't fit 2x2), clips (PETG-CF brittle).
  - Display window rule (Roald): the panel may overlap the glass edge by at most
    2 mm, or it covers on-screen text. Window = glass outline − 2 mm per side
    (at the panel back), positioned on the measured glass, not on the board centre.
    Glass (Roald 2026-12-04): 9.14 from the left and right display-board edges
    (→ 52.93 wide, centred), top 5.89 and bottom 6.53 from the display-board
    edges (→ 40.95 high; centre 0.32 above the board centre).
    52.93 − 2×2 = 48.93 ≈ the 2.4" 320×240 active width (48.96): at 2 mm the
    panel edge lands on the pixels — 1.5 mm overlap leaves ~0.5 mm margin.
    Chosen: 1.5 mm → window 49.93 × 37.95 at the panel back; with the 1.5 mm
    chamfer the front opening is exactly the glass outline. Margin to the
    active area ~0.5 / 0.6 per side if the pixels are centred in the glass —
    check on the window test slice with the scope on.
  - Display window: 45° chamfer of 1.5 mm on its front edge (Roald: looks
    nicer). The size at the panel back stays the window; prints as a 45°
    overhang (cover face down), fine.
  - Real model: `cad/scope_case/` (params, model, build), 17 tests in
    `tests/test_scope_case.py`, test plan `docs/scope-case-testprints.md`.
    Test slices v1 (PETG-CF, 255 °C): panel (whole front panel + locating
    pins — lay on the running scope; replaced the "window corner" idea since
    it checks every position at once), buttons (cover bottom strip: tubes +
    magnet pockets), back (back-plate strip: bosses, tongue, magnets + foot
    corner with the pocket). Sliced 2026-12-04: 45 / 55 / 50 min.
  - Round 1 (panel slice v1) passed 2026-12-05: pins, window and holes all right, no changes.
  - Next: round 2 — buttons slice + back slice (both uploaded as `*-petg-cf`, not started), and the 4 plungers in
    the controls filament: eSUN PLA Basic Light Grey #24 (chosen 2026-12-05; swatch + `scope-controls-v1-pla-light-grey`
    uploaded, not started — see docs/scope-case-testprints.md).
  - Button legends (2026-12-05, Roald: hard to remember which button does what). Decided: **paper labels from
    Roald's Bluetooth labeler**, on the panel above the buttons (~12 mm free between the button holes and the
    window, button pitch 15.4). Label area first masked with tape, the textured face filled with a thin coat of
    2K epoxy (self-levelling, no blooming), label on the smooth patch. Try it on panel slice v1 first: one
    label on the bare texture, one on a filled patch, use it a few days.
    Result 2026-12-05: on the bare textured PETG-CF the paper label **doesn't stick at all** → a filler is
    needed. First try: a few drops of CA spread flat, sanded (just to learn; Roald prefers no CA in the end).
    CA (+ activator, sanded): label sticks **much** better, but a white bloom around the patch → no CA on
    the real cover. Next try: 2K epoxy on a taped-off patch.
    Switch labels (Roald 2026-12-05), on the two walls around the low block, both read
    looking at the case's top end: left to right SEN2, SEN1, CPL (= switch x 56.5 / 42.5 /
    22.5: SEN2–SEN1 14 apart, CPL 20 further; seen from the front it is mirrored). Corrected by
    Roald 2026-12-05: an earlier note had CPL at 56.5 (names swapped). Quantity on the step wall
    (one strip each, 3 mm caps); values on the case's
    top wall, one strip per value (2.5 mm caps, cut ~3.6 high, stacked: 11.2 of 12.2 mm),
    centred over each switch. Top of a stack = the position nearest the display ("higher is
    further away", as on road signs): x5/x2/x1 (SEN2), 1V/0.1V/10mV (SEN1), GND/AC/DC (CPL). Considered: one
    continuous value label side by side (2.5 mm caps, ~59 mm, groups up to ~6 mm off their
    switch); three lines on one strip (1.2 mm caps, unreadable: the tape prints 4.7 mm high).
    Test on top slice v1 (2026-12-05): the three SEN1 strips fit stacked on the top wall, but they
    stick poorly on the vertical walls too (label only touches the layer-line ridges).
    Decided (Roald 2026-12-05): **2K epoxy base** on the label areas of both walls (scuff + IPA
    first, mask with tape), then the labels **all cut to the same size**, then **varnish over** the
    labels to hold the edges. Considered: filler primer + sanding (grey patch on black, more work);
    model varnish as base (too thin to fill layer lines, acrylic peels off unscuffed PETG); a 0.3 mm
    label recess in the walls (protects the edges, gives the epoxy a natural boundary; not done,
    can still be added).
    Varnish test (2026-12-05): spray-can varnish over a printed test strip — at first sight the
    print stays very clean (no darkening of the thermal print). Later the same evening: still no
    reaction. Checked again hours later (Roald, 2026-12-06): still clean → **spray varnish over the
labels is safe** (conclusion).
    Final labels printed 2026-12-05: four strips of 48.7 mm (quantities 3 mm caps, values 2.5 mm),
    centres 8.1 / 22.1 / 42.1 mm from the left cut, ruler ticks outside the end cut lines for the
    lengthwise cut (values 3.63 high, quantities 4.27). Finishing order: see
    `docs/scope-case-testprints.md` → Finishing the cover.
    Epoxy test on panel slice v1 started 2026-12-05 (slow epoxy, 24 h cure, lying level → self-levelling).
    Same afternoon: already looks fairly smooth (as expected for self-levelling epoxy); judge after the full 24 h.
    If it looks good: Roald's idea is to coat the **whole front face** of the cover, not just the label patch.
    Then: plug/mask the button holes, switch slots, trimmer holes and window chamfer; edges get a meniscus.
    Considered: symbols on the plunger tops (Ø5 → ≤ 3 mm glyph, plunger rotates so "−" turns into "|",
    worn away by the thumb); engraved legends in the panel (0.6 deep, strokes ≥ 0.8; permanent but black
    on black, optionally filled with a paint marker); below the buttons (only ~6.7 mm to the edge); CA glue
    as filler (white blooming on black, fills little per coat). No model change needed for labels.
    Legend texts left to right (Roald 2026-12-05): **SEL, −, +, OK**. One strip, 3 mm caps, texts
    centred over the buttons (pitch 15.38), 58.1 mm between the end cut lines, cut 4.27 high along
    the ruler ticks; same epoxy → label → varnish finish as the switch labels.

