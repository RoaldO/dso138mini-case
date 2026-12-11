"""CLI: export the DSO138mini case parts (print orientation) or its test slices.

    uv run python -m cad.scope_case.build            -> build/scope-<part>.step + .stl
    uv run python -m cad.scope_case.build --slices   -> build/scope-slice-<name>-v<N>.step + .stl
    uv run python -m cad.scope_case.build --viewer   -> build/scope-viewer.html (+ exploded STLs)
    uv run python -m cad.scope_case.build --printables -> build/printables/dso138mini-case/
"""
import base64
import json
import subprocess
import sys
from pathlib import Path

from build123d import Pos, export_step, export_stl

from cad.scope_case import model as m
from cad.scope_case import params as p

OUT = Path("build")


def _export(part, stem, step=True):
    OUT.mkdir(exist_ok=True)
    if step:
        export_step(part, str(OUT / f"{stem}.step"))
    export_stl(part, str(OUT / f"{stem}.stl"))
    bb = part.bounding_box()
    print(f"wrote build/{stem}.stl  ({bb.size.X:.1f} x {bb.size.Y:.1f} x {bb.size.Z:.1f} mm,"
          f" {part.volume / 1000:.1f} cm3)")


def parts():
    _export(m.foot(), "scope-foot")
    _export(m.print_back(), "scope-back")
    _export(m.print_cover(), "scope-cover")
    pl = m.print_plunger()
    controls = sum((Pos(i * 10, 0, 0) * pl for i in range(p.BTN_N)), start=pl.__class__())
    _export(controls, "scope-controls")


def slices():
    v = p.SLICE_VERSION
    # panel v1 passed round 1 (2026-12-05); m.slice_panel() no longer matches the printed one
    _export(m.slice_buttons(), f"scope-slice-buttons-v{v['buttons']}")
    _export(m.slice_back(), f"scope-slice-back-v{v['back']}")
    _export(m.slice_top(), f"scope-slice-top-v{v['top']}")
    _export(m.slice_foot(), f"scope-slice-foot-v{v['foot']}")


def _b64(shape):
    OUT.mkdir(exist_ok=True)
    tmp = OUT / "_viewer.stl"
    export_stl(shape, str(tmp))
    data = base64.b64encode(tmp.read_bytes()).decode()
    tmp.unlink()
    return data


TEMPLATE = Path("docs/viewer/part-viewer.html")


def viewer():
    """Exploded STLs (assembly + loose parts) and a 3D preview page."""
    a = m.assembly()
    case = a["foot"] + a["back"] + a["cover"]
    lift = Pos(0, 25 * m.SIN, 25 * m.COS)
    out = Pos(0, -45 * m.COS, 45 * m.SIN)
    shift = Pos(p.D + 40, 0, 0)
    _export(case + shift * (a["foot"] + lift * a["back"] + lift * out * a["cover"]),
            "scope-assembly", step=False)
    loose = a["controls"] + a["magnets"] + a["board"]
    _export(loose + shift * (out * out * a["controls"] + a["magnets"] + a["board"]),
            "scope-parts", step=False)
    layers = [dict(key="foot", label="Foot", color="--c-base", on=True),
              dict(key="back", label="Back plate", color="--c-side", on=True),
              dict(key="cover", label="Cover", color="--c-front", on=True),
              dict(key="controls", label="Plungers", color="--c-back", on=True),
              dict(key="board", label="DSO138mini (indication)", color="--c-tool", on=True, opacity=0.5)]
    for layer in layers:
        layer["b64"] = _b64(a[layer["key"]])
    specs = [["Footprint", "Gridfinity 2×2"], ["Lean", "20° back"],
             ["Board", "JYE Tech DSO138mini, 4 × M2 into heat inserts"],
             ["Closure", "magnets 3 × 2 mm, cover lifts off"],
             ["Controls", "4 push-button plungers; slide switches with tweezers"]]
    data = {"title": "DSO138mini case", "sub": "Gridfinity 2×2 · build123d", "layers": layers, "specs": specs}
    html = TEMPLATE.read_text().replace('"__DATA__"', json.dumps(data))
    page = OUT / "scope-viewer.html"
    page.write_text(html)
    print(f"wrote {page}  ({len(html.encode()) / 1e6:.1f} MB)")


LISTING = Path("docs/printables/dso138mini-case.md")
SHOTS = {"1-iso": "", "2-front": "&theta=-90&phi=80", "3-back-side": "&theta=40&phi=65"}


def printables():
    """Upload package: one STL per part in print orientation, plus the listing text and
    renders -> build/printables/dso138mini-case/ (docs/printables/dso138mini-case.md)."""
    out = OUT / "printables" / "dso138mini-case"
    out.mkdir(parents=True, exist_ok=True)
    for f in out.glob("*.stl"):
        f.unlink()
    pl = m.print_plunger()
    plungers = sum((Pos(i * 10, 0, 0) * pl for i in range(p.BTN_N)), start=pl.__class__())
    for name, part in {"foot": m.foot(), "back-plate": m.print_back(), "cover": m.print_cover(),
                       f"plungers-x{p.BTN_N}": plungers}.items():
        export_stl(part, str(out / f"{name}.stl"))
    (out / "listing.md").write_text(LISTING.read_text())
    print(f"wrote {out}/: 4 STLs + listing.md")
    viewer()
    page = (OUT / "scope-viewer.html").resolve().as_uri() + "?shot&hide=grid&zoom=1.0"
    for name, view in SHOTS.items():
        png = (out / f"{name}.png").resolve()
        subprocess.run(["google-chrome", "--headless=new", "--use-angle=swiftshader",
                        "--enable-unsafe-swiftshader", "--hide-scrollbars", "--window-size=1600,1200",
                        "--virtual-time-budget=4000", f"--screenshot={png}", page + view],
                       check=True, capture_output=True)
        print(f"wrote {png.relative_to(Path.cwd())}")


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    {(): parts, ("--slices",): slices, ("--viewer",): viewer, ("--printables",): printables}.get(
        tuple(argv), lambda: (_ for _ in ()).throw(SystemExit(f"unknown args: {argv}")))()


if __name__ == "__main__":
    main()
