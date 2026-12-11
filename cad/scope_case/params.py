"""Parameters of the DSO138mini case. Decisions and what was considered: docs/design.md.

Board frame (all board/case dimensions): bx = width (0 = left edge of the main board),
by = up (0 = bottom edge, switches at the top), bz = towards the viewer (0 = top of the
main PCB). World (stand, Gridfinity): x = width, y = front (0) -> back, z = up.
"""
import math

# ---------------- the scope (measured by Roald, 2026-12-04) ----------------
BW, BH = 71.26, 82.65                      # main board
PCB = 1.08                                 # PCB thickness (measured 1.07-1.09, Roald 2026-12-05;
                                           # was 1.6 assumed)
FEET = 3.29                                # rubber feet: clearance kept under the main board
DISP_W, DISP_H = 71.21, 53.37              # display board, flush with the main board's left edge
DISP_TOP = 14.57                           # display board top edge below the main board's top edge
DISP_Z = 12.36                             # top of the display PCB above the main PCB
GLASS_T = 2.87                             # display glass above the display PCB
GLASS_L, GLASS_R = 9.14, 9.14              # glass edge from the display-board left/right edges
GLASS_TOP, GLASS_BOT = 5.89, 6.53          # ... from its top/bottom edges
HOLE_D, HOLE_IN = 2.44, 2.52               # mounting holes; centre from the display-board edges,
                                           # the main-board holes line up behind them
BTN_Y = 6.5                                # push buttons: centre above the bottom edge
BTN_X0, BTN_X3, BTN_N = 12.35, 58.5, 4     # first and last centre, evenly spaced
BTN_TOP, BTN_BODY, BTN_D = 5.08, 3.77, 3.42
SW_X = (22.5, 42.5, 56.5)                  # slide switches: knob centres
SW_DOWN, SW_TRAVEL = 9.0, 4.0              # knob centre below the top edge (down position), travel up
SW_BODY = 3.0                              # switch body top above the PCB: ASSUMED (reference only)
SW_TOP, KNOB = 5.03, 2.0                   # knob top above the PCB: highest of the three (hand-
                                           # soldered, ~0.25 spread), measured 6.11 from the PCB
                                           # underside (Roald 2026-12-05; 10.16 was a datasheet value)
TRIM_X, TRIM_Y = 34.0, (3.7, 11.11)        # trimmers: centre; centres below the top edge
TRIM_H = 5.17                              # trimmer top above the PCB (6.25 from the underside, Roald)
JST_X0, JST_W, JST_H = 9.10, 7.42, 5.9     # probe-lead connector at the top edge; H = with the plug in
USB_FROM_DISP_TOP = 12.7                   # micro-USB centre below the display-board top,
                                           # flat under the display PCB, flush with x = 0

# ---------------- case ----------------
CL = 0.5                                   # board edge <-> case inside
WALL = 2.5                                 # top/bottom walls
WALL_SIDE = 5.2                            # side walls carry the magnets: 0.85 around a pocket
PANEL = 2.0                                # front panel
T = 3.0                                    # back plate
GAP_FRONT = 0.3                            # display glass <-> panel back
WIN_OVERLAP = 1.5                          # panel over the glass edge; max 2 (Roald, or it hides
                                           # text); the black border is ~2 (active ~48.96 x 36.72)
WIN_CHAMFER = 1.5                          # 45° on the window's front edge
TRIM_HOLE = 3.0
USB_HOLE = (12.0, 8.0)                     # along the edge x across; room for a cable overmould
JST_CL = 0.4

# board mounting: M2x6 from the front of the main board into heat inserts in the bosses
BOLT_L = 6.0
INSERT_L, INSERT_HOLE = 4.0, 2.9           # insert M2, OD 3 x 4; hole a bit under the knurl
BOSS_D = 7.5                               # 2.3 around the insert (Roald 2026-12-05: 5.5 felt thin;
                                           # >= 8 free under the main board around the holes)
BOSS_WALL_GAP = 0.2                        # boss cut flat this far from the cover's side wall
                                           # (it can't grow towards the board edge: 1.37 wall left there)
BOLT_CL_D, BOLT_TIP_CL = 2.3, 0.5          # clearance hole below the insert for the bolt tip

# cover locating (columns over the unused display-board holes) and closing (magnets)
COL_D, COL_GAP = 5.0, 0.3                  # column stops 0.3 above the display board: no load
PIN_D, PIN_L, PIN_CH = 2.0, 1.2, 0.4       # chamfered pin into the hole (2.44)
MAG_D, MAG_H, MAG_N = 3.0, 2.0, 5          # 3 x 2 magnets, pairs per side wall
MAG_POCKET_D, MAG_POCKET_H = 3.5, 2.2      # glued, not pressed: small holes print ~0.15 under

# push buttons: plunger with a collar, sliding in a guide tube
PL_D, PL_HOLE, PL_COLLAR = 5.0, 5.5, 7.0
PL_COLLAR_T = 1.0
PL_GAP = 0.2                               # plunger <-> button top
PL_PROUD = 1.5                             # above the panel front
GUIDE_WALL = 1.2
GUIDE_GAP = 0.5                            # collar <-> tube end: the plunger's free play
PL_TIP_CHAMFER = 0.5

# slide-switch strip: a LOW BLOCK (Roald 2026-12-05). The cover is two blocks of the same
# width: the high one over the buttons and display, a low one over the strip above the display
# board (slide switches, trimmers, probe plug), its front just above the tallest part there.
# The knobs are worked with tweezers through a window each; no slide caps (with a stem from
# the 17.5 mm panel down to the knob they tilted instead of switching: the switches are stiff).
DECK = 1.5                                 # low block front plate
DECK_CL = 0.4                              # tallest part in the strip <-> deck inside
STEP_WALL = 1.6                            # wall between the blocks (4 lines; ends at the windows)
STEP_CL = 0.5                              # step wall <-> display-board top edge
SW_WIN = 2.5                               # window: room around the knob (both positions) for tweezers

# ---------------- stand (world) ----------------
from cad.gridfinity import PITCH, CLEAR as GCL, FOOT_H   # standard foot: cad/gridfinity.py
PLATE = 3.0                                # base plate on the feet
NX = NY = 2
LEAN = math.radians(20)                    # board leans back from vertical
FRONT_MARGIN = 6.0                         # case front-bottom edge from the front of the footprint
STRUT_AT = 0.6                             # strut meets the back plate at this fraction
TONGUE_L, TONGUE_INSET = 1.5, 3.0          # tongue on the back plate's bottom edge
GLUE_CL = 0.15                             # around the tongue (2K glue)
HEEL = 2.5                                 # foot material behind the back plate

# ---------------- test slices ----------------
SLICE_VERSION = {"panel": 1, "buttons": 1, "back": 3, "top": 1, "foot": 1}
TEXT_H, TEXT_DEPTH = 5.0, 0.6

# ---------------- derived ----------------
BTN_X = tuple(BTN_X0 + i * (BTN_X3 - BTN_X0) / (BTN_N - 1) for i in range(BTN_N))
GLASS_W = DISP_W - GLASS_L - GLASS_R
GLASS_H = DISP_H - GLASS_TOP - GLASS_BOT
GLASS_X = GLASS_L + GLASS_W / 2
GLASS_Y = BH - (DISP_TOP + GLASS_TOP + GLASS_H / 2)
WIN_W, WIN_H = GLASS_W - 2 * WIN_OVERLAP, GLASS_H - 2 * WIN_OVERLAP
USB_Y = BH - (DISP_TOP + USB_FROM_DISP_TOP)
USB_Z = DISP_Z - PCB - 1.3                 # micro-USB receptacle is 2.6 high, under the PCB

Z_PANEL_IN = DISP_Z + GLASS_T + GAP_FRONT
Z_FRONT = Z_PANEL_IN + PANEL
Z_BACK_FRONT = -PCB - FEET                 # back plate front face = boss base = cover back edge
Z_BACK = Z_BACK_FRONT - T
X0, X1 = -CL - WALL_SIDE, BW + CL + WALL_SIDE
Y0, Y1 = -CL - WALL, BH + CL + WALL

PL_COLLAR_Z0 = BTN_TOP + PL_GAP
PL_COLLAR_Z1 = PL_COLLAR_Z0 + PL_COLLAR_T
PL_TOP = Z_FRONT + PL_PROUD
GUIDE_Z0 = PL_COLLAR_Z1 + GUIDE_GAP        # tube end inside the case
GUIDE_LEN = Z_FRONT - GUIDE_Z0

Z_DECK_IN = max(SW_TOP, TRIM_H, JST_H) + DECK_CL
Z_LOW = Z_DECK_IN + DECK                   # low block front
Y_STEP = BH - DISP_TOP + STEP_CL           # step wall, high-block side; the low block starts at
                                           # Y_STEP + STEP_WALL

D = NY * PITCH - GCL                       # footprint
W = NX * PITCH - GCL
F0 = FOOT_H + PLATE
