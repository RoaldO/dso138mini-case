"""DSO138mini case on a 2x2 Gridfinity stand.

Parts (decisions in docs/design.md):
- foot: feet + base + solid wedge under the case + strut; prints on its feet.
- back plate: bosses with heat inserts (the board is bolted on with M2x6), magnet pockets,
  a tongue on its bottom edge; prints flat on its back face, glued (2K) into the foot.
- cover: front panel + walls, held by magnets, located by pins in the display-board holes;
  prints face down.
- plungers (4) in guide tubes: contrasting colour. Slide switches: tweezers through windows in a low block.

Board-frame parts are modelled in the board frame (see params) and placed with `place()`.
"""
import math

from build123d import (Align, Axis, Box, Cylinder, Part, Plane, Polygon, Pos, Rot, Text,
                       chamfer, extrude)

from cad.gridfinity import feet
from cad.scope_case import params as p

SIN, COS = math.sin(p.LEAN), math.cos(p.LEAN)


def top(y):
    """Distance below the main board's top edge -> by."""
    return p.BH - y


def box(x0, x1, y0, y1, z0, z1):
    return Pos(x0, y0, z0) * Box(x1 - x0, y1 - y0, z1 - z0, align=(Align.MIN,) * 3)


def cyl(x, y, z0, z1, d):
    return Pos(x, y, z0) * Cylinder(d / 2, z1 - z0, align=(Align.CENTER, Align.CENTER, Align.MIN))


def profile(pts, x0, width):
    """Polygon in the world (y, z) plane, extruded along x."""
    n = len(pts)
    area = sum(pts[i][0] * pts[(i + 1) % n][1] - pts[(i + 1) % n][0] * pts[i][1] for i in range(n))
    poly = Polygon(*(pts if area > 0 else pts[::-1]), align=None)
    return Pos(x0, 0, 0) * extrude(Plane.YZ * poly, amount=width)


# ---------------- positions (board frame) ----------------
def holes():
    """Display-board holes; the main-board holes and the bosses are right behind them."""
    xs = (p.HOLE_IN, p.DISP_W - p.HOLE_IN)
    ys = (top(p.DISP_TOP + p.HOLE_IN), top(p.DISP_TOP + p.DISP_H - p.HOLE_IN))
    return [(x, y) for x in xs for y in ys]


def magnets():
    """Magnet pairs: in the middle of the side walls, spread over their length."""
    ys = [p.Y0 + 8 + i * (p.Y1 - p.Y0 - 16) / (p.MAG_N - 1) for i in range(p.MAG_N)]
    return [(x, y) for x in (p.X0 + p.WALL_SIDE / 2, p.X1 - p.WALL_SIDE / 2) for y in ys]


def switch_y(pos):
    """Knob centre (by) at pos 0 = down, 1 = up."""
    return top(p.SW_DOWN - p.SW_TRAVEL * pos)


# ---------------- the scope (reference only) ----------------
def board():
    b = box(0, p.BW, 0, p.BH, -p.PCB, 0)
    b += box(0, p.DISP_W, top(p.DISP_TOP + p.DISP_H), top(p.DISP_TOP), p.DISP_Z - p.PCB, p.DISP_Z)
    b += box(p.GLASS_X - p.GLASS_W / 2, p.GLASS_X + p.GLASS_W / 2, p.GLASS_Y - p.GLASS_H / 2,
             p.GLASS_Y + p.GLASS_H / 2, p.DISP_Z, p.DISP_Z + p.GLASS_T)
    for x in p.BTN_X:
        b += box(x - 3, x + 3, p.BTN_Y - 3, p.BTN_Y + 3, 0, p.BTN_BODY)
        b += cyl(x, p.BTN_Y, p.BTN_BODY, p.BTN_TOP, p.BTN_D)
    for x in p.SW_X:
        b += box(x - 4, x + 4, top(p.SW_DOWN + 3), top(p.SW_DOWN - p.SW_TRAVEL - 3), 0, p.SW_BODY)
    for y in p.TRIM_Y:
        b += cyl(p.TRIM_X, top(y), 0, p.TRIM_H, 6)
    b += box(p.JST_X0, p.JST_X0 + p.JST_W, top(6), p.BH, 0, p.JST_H)
    b += box(0, 6, p.USB_Y - 3.75, p.USB_Y + 3.75, p.USB_Z - 1.3, p.USB_Z + 1.3)
    for x, y in holes():
        b -= cyl(x, y, -p.PCB - 1, p.DISP_Z + 1, p.HOLE_D)
    return b


def knobs(pos=0.5):
    out = Part()
    for x in p.SW_X:
        y = switch_y(pos)
        out += box(x - p.KNOB / 2, x + p.KNOB / 2, y - p.KNOB / 2, y + p.KNOB / 2, p.SW_BODY, p.SW_TOP)
    return out


# ---------------- board-frame parts ----------------
def back_plate():
    s = box(p.X0, p.X1, p.Y0, p.Y1, p.Z_BACK, p.Z_BACK_FRONT)
    s += box(p.X0 + p.TONGUE_INSET, p.X1 - p.TONGUE_INSET, p.Y0 - p.TONGUE_L, p.Y0 + 1,
             p.Z_BACK, p.Z_BACK_FRONT)
    for x, y in holes():
        # flat where it meets the cover's side wall
        s += cyl(x, y, p.Z_BACK_FRONT - 0.5, -p.PCB, p.BOSS_D) & box(
            -p.CL + p.BOSS_WALL_GAP, p.BW + p.CL - p.BOSS_WALL_GAP, p.Y0, p.Y1, p.Z_BACK, 0)
        s -= cyl(x, y, -p.PCB - p.INSERT_L, -p.PCB + 0.1, p.INSERT_HOLE)
        s -= cyl(x, y, -p.BOLT_L - p.BOLT_TIP_CL, -p.PCB, p.BOLT_CL_D)
    for x, y in magnets():
        s -= cyl(x, y, p.Z_BACK_FRONT - p.MAG_POCKET_H, p.Z_BACK_FRONT + 0.1, p.MAG_POCKET_D)
    return s.clean()


def cover(walls=True):
    """Panel + walls. walls=False: only the panel with its columns and pins (test slice)."""
    z0 = p.Z_BACK_FRONT if walls else p.Z_PANEL_IN
    c = box(p.X0, p.X1, p.Y0, p.Y1, z0, p.Z_FRONT)
    c -= box(-p.CL, p.BW + p.CL, -p.CL, p.BH + p.CL, z0 - 1, p.Z_PANEL_IN)
    c -= box(p.GLASS_X - p.WIN_W / 2, p.GLASS_X + p.WIN_W / 2, p.GLASS_Y - p.WIN_H / 2,
             p.GLASS_Y + p.WIN_H / 2, z0 - 1, p.Z_FRONT + 1)
    # the window widens towards the front; at the panel back it is the window size
    win = [e for e in c.edges()
           if all(abs(v.Z - p.Z_FRONT) < 0.01 and abs(v.X - p.GLASS_X) <= p.WIN_W / 2 + 0.01
                  and abs(v.Y - p.GLASS_Y) <= p.WIN_H / 2 + 0.01 for v in e.vertices())]
    assert len(win) == 4, len(win)
    c = chamfer(win, p.WIN_CHAMFER)
    # columns over the unused display-board holes with a chamfered pin: they only locate
    for x, y in holes():
        c += cyl(x, y, p.DISP_Z + p.COL_GAP, p.Z_PANEL_IN + 0.1, p.COL_D)
        pin = cyl(x, y, p.DISP_Z + p.COL_GAP - p.PIN_L, p.DISP_Z + p.COL_GAP + 0.1, p.PIN_D)
        c += chamfer(pin.edges().sort_by(Axis.Z)[0], p.PIN_CH)
    # guide tubes: the plunger can't tilt; its collar stops it falling out through the front
    if walls:
        for x in p.BTN_X:
            c += cyl(x, p.BTN_Y, p.GUIDE_Z0, p.Z_PANEL_IN + 0.1, p.PL_HOLE + 2 * p.GUIDE_WALL)
    for x in p.BTN_X:
        c -= cyl(x, p.BTN_Y, z0 - 1, p.Z_FRONT + 1, p.PL_HOLE)
    if walls:
        c = _low_block(c)
    if walls:
        for x, y in magnets():
            c -= cyl(x, y, p.Z_BACK_FRONT - 0.1, p.Z_BACK_FRONT + p.MAG_POCKET_H, p.MAG_POCKET_D)
        c -= box(p.JST_X0 - p.JST_CL, p.JST_X0 + p.JST_W + p.JST_CL, p.BH - 1, p.Y1 + 1,
                 -p.JST_CL, p.JST_H + p.JST_CL)
        c -= box(p.X0 - 1, 1, p.USB_Y - p.USB_HOLE[0] / 2, p.USB_Y + p.USB_HOLE[0] / 2,
                 p.USB_Z - p.USB_HOLE[1] / 2, p.USB_Z + p.USB_HOLE[1] / 2)
    return c.clean()


def _low_block(c):
    """Lower the strip above the display board: a step wall, a deck just above the tallest part
    there, a tweezer window over each switch knob and holes for the trimmers."""
    ys = p.Y_STEP + p.STEP_WALL
    c -= box(p.X0 - 1, p.X1 + 1, ys, p.Y1 + 1, p.Z_LOW, p.Z_FRONT + 1)
    c += box(-p.CL, p.BW + p.CL, p.Y_STEP, ys, p.Z_DECK_IN, p.Z_PANEL_IN + 0.1)
    c += box(-p.CL, p.BW + p.CL, p.Y_STEP, p.BH + p.CL, p.Z_DECK_IN, p.Z_LOW)
    for x in p.SW_X:
        w, y0, y1 = p.KNOB / 2 + p.SW_WIN, switch_y(0), switch_y(1)
        c -= box(x - w, x + w, y0 - w, y1 + w, p.Z_DECK_IN - 1, p.Z_LOW + 1)
    for y in p.TRIM_Y:
        c -= cyl(p.TRIM_X, top(y), p.Z_DECK_IN - 1, p.Z_LOW + 1, p.TRIM_HOLE)
    return c


def plunger(x=0.0, y=0.0):
    pl = cyl(x, y, p.PL_COLLAR_Z0, p.PL_COLLAR_Z1, p.PL_COLLAR)
    shaft = cyl(x, y, p.PL_COLLAR_Z1 - 0.1, p.PL_TOP, p.PL_D)
    shaft = chamfer(shaft.edges().sort_by(Axis.Z)[-1], p.PL_TIP_CHAMFER)
    return (pl + shaft).clean()


def controls(pos=0.5):
    out = Part()
    for x in p.BTN_X:
        out += plunger(x, p.BTN_Y)
    return out


def magnet_set():
    out = Part()
    for x, y in magnets():
        for z0 in (p.Z_BACK_FRONT - p.MAG_POCKET_H + 0.1, p.Z_BACK_FRONT + 0.1):
            out += cyl(x, y, z0, z0 + p.MAG_H, p.MAG_D)
    return out


# ---------------- board frame -> world ----------------
def _w(by, bz):
    return (by * SIN - bz * COS, by * COS + bz * SIN)


OX = (p.W - (p.X1 - p.X0)) / 2 - p.X0
OY = p.FRONT_MARGIN - _w(p.Y0, p.Z_FRONT)[0]
OZ = p.F0 - _w(p.Y0, p.Z_BACK)[1]          # back-bottom corner of the back plate on the base;
                                           # its tongue goes into a pocket in the base plate


def place(part):
    return Pos(OX, OY, OZ) * Rot(90 - math.degrees(p.LEAN), 0, 0) * part


def W(by, bz):
    y, z = _w(by, bz)
    return (y + OY, z + OZ)


def foot():
    s = feet(p.NX, p.NY)
    s += Pos(0, 0, p.FOOT_H) * Box(p.W, p.D, p.PLATE, align=(Align.MIN,) * 3)
    # solid wedge under the case: its top is the case's bottom face (20° from horizontal, no
    # ceiling to print); a heel behind the back plate closes the tongue pocket
    bb, bf = W(p.Y0, p.Z_BACK - p.HEEL), W(p.Y0, p.Z_FRONT)
    s += profile([(bb[0], p.FOOT_H), (bf[0], p.FOOT_H), bf, bb], OX + p.X0, p.X1 - p.X0)
    # strut from the back of the base to the back plate (glued: ends flush on its back face)
    t = p.T
    a, b = (p.D - t / 2 - 0.5, p.F0 - 1), W(p.Y0 + p.STRUT_AT * (p.Y1 - p.Y0), p.Z_BACK + 1.0)
    ln = math.hypot(b[0] - a[0], b[1] - a[1])
    ny, nz = -(b[1] - a[1]) / ln * t / 2, (b[0] - a[0]) / ln * t / 2
    s += profile([(a[0] - ny, a[1] - nz), (b[0] - ny, b[1] - nz), (b[0] + ny, b[1] + nz),
                  (a[0] + ny, a[1] + nz)], OX + p.X0, p.X1 - p.X0)
    s -= place(box(p.X0 - 1, p.X1 + 1, p.Y0, p.Y1 + 5, p.Z_BACK, p.Z_BACK_FRONT + 10))
    s -= place(tongue_pocket())
    return s.clean()


def tongue_pocket():
    g = p.GLUE_CL
    return box(p.X0 + p.TONGUE_INSET - g, p.X1 - p.TONGUE_INSET + g, p.Y0 - p.TONGUE_L - g, p.Y0 + 1,
               p.Z_BACK - g, p.Z_BACK_FRONT + g)


def assembly(pos=0.5):
    """name -> part, all in the world (for checks and the viewer)."""
    return {
        "foot": foot(),
        "back": place(back_plate()),
        "cover": place(cover()),
        "controls": place(controls(pos)),
        "magnets": place(magnet_set()),
        "board": place(board() + knobs(pos)),
    }


# ---------------- print orientation ----------------
def _on_bed(part):
    bb = part.bounding_box()
    return Pos(-bb.min.X, -bb.min.Y, -bb.min.Z) * part


def print_cover(walls=True):
    """Face down."""
    return _on_bed(Rot(0, 180, 0) * cover(walls))


def print_back():
    """Back face on the bed: bosses, insert holes and magnet pockets point up."""
    return _on_bed(back_plate())


def print_plunger():
    """Upright, collar on the bed."""
    return _on_bed(plunger())


def _engrave(part, text, x, y, z=None, rot=0.0):
    """Engrave `text` centred on (x, y): into the face at height z from above, or (z=None),
    mirrored into the bed face so it reads correctly when the piece is turned over."""
    t = Rot(0, 0, rot) * extrude(Text(text, font_size=p.TEXT_H, align=(Align.CENTER, Align.CENTER)),
                                 amount=p.TEXT_DEPTH)
    if z is None:
        return part - Pos(x, y, 0) * t.mirror(Plane.YZ)
    return part - Pos(x, y, z - p.TEXT_DEPTH) * t


def _flipped_xy(bx, by):
    """Board-frame (bx, by) -> print coordinates of a face-down cover piece (flipped about y)."""
    return p.X1 - bx, by - p.Y0


def slice_panel():
    """Round 1: the whole front panel (2 mm) with the locating columns and pins, face down.
    Lay it on the running scope: window over the glass, every hole over its part."""
    s = print_cover(walls=False)
    # on the panel back (up in print), in the blank strip between the buttons and the window
    x, y = _flipped_xy(p.GLASS_X, (p.BTN_Y + p.GLASS_Y - p.WIN_H / 2) / 2 + 1)
    return _engrave(s, f"v{p.SLICE_VERSION['panel']}", x, y, z=p.PANEL)


def slice_buttons():
    """Round 2: the bottom strip of the cover: button row with guide tubes, bottom wall, the
    lowest magnet pockets. Face down, like the cover."""
    keep = box(p.X0 - 1, p.X1 + 1, p.Y0 - 1, p.BTN_Y + p.PL_HOLE / 2 + p.GUIDE_WALL + 3,
               p.Z_BACK - 10, p.Z_FRONT + 10)
    s = _on_bed(Rot(0, 180, 0) * (cover() & keep))
    # in the front face (bed) between the two middle buttons
    x, y = _flipped_xy((p.BTN_X[1] + p.BTN_X[2]) / 2, p.BTN_Y)
    return _engrave(s, f"v{p.SLICE_VERSION['buttons']}", x, y, rot=90)


def slice_top():
    """Round 4: the top strip of the cover: low block with the switch windows, trimmer holes and
    probe opening, the step wall and the start of the high block. Face down."""
    keep = box(p.X0 - 1, p.X1 + 1, p.Y_STEP - 6, p.Y1 + 1, p.Z_BACK - 10, p.Z_FRONT + 10)
    s = _on_bed(Rot(0, 180, 0) * (cover() & keep))
    # in the high block's front face (bed), next to the step
    x, y = _flipped_xy(p.BW / 2, p.Y_STEP - 3)
    return _engrave(s, f"v{p.SLICE_VERSION['top']}", x, y)


def slice_foot():
    """Round 5: one Gridfinity foot of the real foot with the base plate above it (cut at the
    plate top), on its feet. Drop it into the baseplate: seats fully, no rocking; magnets fit."""
    keep = Box(p.PITCH - p.GCL, p.PITCH - p.GCL, p.F0, align=(Align.MIN,) * 3)
    s = foot() & keep
    c = (p.PITCH - p.GCL) / 2
    return _engrave(s, f"v{p.SLICE_VERSION['foot']}", c, c, z=p.F0)


def slice_back():
    """Round 2: the bottom strip of the back plate (tongue, two bosses, the lowest magnet
    pockets), back face down, plus the matching left corner of the foot with the pocket."""
    yb = min(y for _, y in holes())
    keep = box(p.X0 - 1, p.X1 + 1, p.Y0 - p.TONGUE_L - 1, yb + p.BOSS_D / 2 + 3, p.Z_BACK - 1, 5)
    back = _on_bed(back_plate() & keep)
    v = f"v{p.SLICE_VERSION['back']}"
    back = _engrave(back, v, (p.X1 - p.X0) / 2, 9.0)
    x0 = OX + p.X0 - 2
    y1 = W(p.Y0, p.Z_BACK - p.HEEL)[0] + 4          # just behind the heel
    corner = foot() & (Pos(x0, -1, -1) * Box(20, y1 + 1, W(p.Y0, p.Z_FRONT)[1] + 2,
                                             align=(Align.MIN,) * 3))
    corner = _on_bed(corner)
    corner = _engrave(corner, v, 11.0, y1 / 2, rot=90)
    return back + Pos(0, back.bounding_box().max.Y + 5, 0) * corner
