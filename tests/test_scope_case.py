import math

import pytest

from cad.scope_case import model as m
from cad.scope_case import params as p


@pytest.fixture(scope="module")
def asm():
    return m.assembly()


@pytest.fixture(scope="module", params=[0.0, 1.0])
def asm_switch(request):
    return m.assembly(request.param)


@pytest.mark.parametrize("name", ["foot", "back", "cover"])
def test_parts_are_one_solid(asm, name):
    assert len(asm[name].solids()) == 1


def test_controls_are_single_solids():
    assert len(m.plunger().solids()) == 1


def test_fits_2x2(asm):
    case = asm["foot"] + asm["back"] + asm["cover"]
    bb = case.bounding_box()
    assert bb.min.X >= -0.01 and bb.max.X <= p.W + 0.01
    assert bb.min.Y >= -0.01 and bb.max.Y <= p.D + 0.01
    assert bb.min.Z == pytest.approx(0, abs=0.01)


def test_board_touches_nothing(asm):
    for name in ("foot", "back", "cover", "controls"):
        assert (asm["board"] & asm[name]).volume < 0.01, name


def test_controls_clear_the_cover_in_both_switch_positions(asm_switch):
    assert (asm_switch["controls"] & asm_switch["cover"]).volume < 0.01
    assert (asm_switch["controls"] & asm_switch["board"]).volume < 0.01


def test_parts_do_not_overlap(asm):
    assert (asm["foot"] & asm["back"]).volume < 0.01
    assert (asm["back"] & asm["cover"]).volume < 0.01
    assert (asm["foot"] & asm["cover"]).volume < 0.01


def test_back_plate_sits_on_the_foot(asm):
    # the tongue is in its pocket, no deeper than the base plate allows
    low = asm["back"].bounding_box().min.Z
    assert p.FOOT_H + 1.0 < low < p.F0


def test_window_overlap_rule():
    assert 0 < p.WIN_OVERLAP <= 2.0          # Roald: more hides text on the screen
    assert p.WIN_W > 48.96 and p.WIN_H > 36.72   # 2.4" 320x240 active area


def test_low_block_clears_the_strip_and_exposes_the_knobs():
    assert p.Z_DECK_IN - max(p.SW_TOP, p.TRIM_H, p.JST_H) >= 0.3   # probe plug covered
    assert p.Z_LOW < p.Z_FRONT - 5                                    # really a low block
    assert p.Y_STEP > p.BH - p.DISP_TOP                              # step wall clear of the display board
    # the window spans the knob in both positions, with tweezer room
    assert p.SW_WIN >= 2.0


def test_knobs_reachable_through_their_windows(asm_switch):
    # nothing of the cover straight above a knob
    for x in p.SW_X:
        for pos in (0.0, 1.0):
            y = m.switch_y(pos)
            probe = m.box(x - p.KNOB / 2, x + p.KNOB / 2, y - p.KNOB / 2, y + p.KNOB / 2, p.SW_TOP, p.Z_FRONT + 5)
            assert (m.cover() & probe).volume < 0.01


def test_plunger_guide():
    tilt = math.degrees(math.atan((p.PL_HOLE - p.PL_D) / p.GUIDE_LEN))
    assert tilt < 3.0
    assert p.PL_COLLAR > p.PL_HOLE          # the collar stops it falling out


def test_walls_around_pockets_and_inserts():
    assert (p.WALL_SIDE - p.MAG_POCKET_D) / 2 >= 0.8
    assert p.T - p.MAG_POCKET_H >= 0.75
    assert (p.BOSS_D - p.INSERT_HOLE) / 2 >= 1.2
    # on the cover-wall side the boss is cut flat: the wall left there
    assert p.HOLE_IN + p.CL - p.BOSS_WALL_GAP - p.INSERT_HOLE / 2 >= 1.2
    assert p.BOSS_D <= 8.0                           # Roald: 8 free under the board around the holes
    # the bolt tip stays inside: back face still closed
    assert -(p.BOLT_L + p.BOLT_TIP_CL) - p.Z_BACK >= 0.8              # 4 layers
    assert p.BOLT_L - p.PCB >= p.INSERT_L            # full thread engagement


def test_print_orientations():
    cover = m.print_cover()
    # face down: the largest face lies on the bed
    big = max(cover.faces(), key=lambda f: f.area)
    assert big.center().Z == pytest.approx(0, abs=0.01)
    pl = m.print_plunger()
    bottom = min(pl.faces(), key=lambda f: f.center().Z)
    assert bottom.area == pytest.approx(math.pi * p.PL_COLLAR ** 2 / 4, rel=0.01)


@pytest.mark.parametrize("make,engraved_into", [
    (m.slice_panel, lambda: m.print_cover(walls=False)),
])
def test_panel_slice_is_engraved(make, engraved_into):
    s = make()
    assert len(s.solids()) == 1
    assert engraved_into().volume - s.volume > 1.0


def test_other_slices():
    b = m.slice_buttons()
    assert len(b.solids()) == 1
    assert b.bounding_box().min.Z == pytest.approx(0, abs=0.01)
    top = m.slice_top()
    assert len(top.solids()) == 1
    back = m.slice_back()
    assert len(back.solids()) == 2               # back-plate strip + foot corner
