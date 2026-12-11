# dso138mini-case

A Gridfinity 2×2 case for the JYE Tech **DSO138mini** oscilloscope kit, leaning back 20°,
with every control operable from outside. It is modelled in [build123d](https://github.com/gumyr/build123d)
(Python), fully parametric, from measurements of the real board.

> **Tracking:** [GitHub Issues](https://github.com/RoaldO/dso138mini-case/issues)

Printables: [model 1952568](https://www.printables.com/model/1952568)

## Setup

You need [uv](https://docs.astral.sh/uv/). It installs build123d into a local `.venv`.

```sh
make test              # checks: positions over the board, wall thicknesses, fits, ...
make scope             # build/scope-<part>.stl/.step, in print orientation
make scope-viewer      # build/scope-viewer.html: 3D preview, open it in a browser
make scope-slices      # thin test slices of each fit, version engraved
make scope-printables  # upload package with renders (headless Google Chrome)
```

## Adapting it

Every dimension is in `cad/scope_case/params.py`; the rest is derived from it. That file
holds the board measurements (board frame: x from the left edge, y from the top edge, z
towards the viewer), the clearances, the wall thicknesses and the lean angle (`LEAN`).
`cad/gridfinity.py` holds the standard Gridfinity foot (42 mm grid, magnet holes
Ø6.5 × 2.4).

After a change, run `make test`, then print the test slice for that fit before printing the
real part. See [`docs/testprints.md`](docs/testprints.md).

## Docs

- [`docs/design.md`](docs/design.md): measurements, decisions, and what was considered
  and not done
- [`docs/testprints.md`](docs/testprints.md): the test-slice rounds and print history
- [`docs/printables/`](docs/printables/): the Printables description

## License

[CC BY-NC-SA 4.0](LICENSE). The DSO138mini is a product of JYE Tech. This case is not
affiliated with JYE Tech.
