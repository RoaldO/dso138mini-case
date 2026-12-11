.PHONY: test scope scope-slices scope-viewer scope-printables clean

test:
	uv run pytest

# Case parts in print orientation -> build/scope-<part>.step/.stl
scope:
	uv run python -m cad.scope_case.build

# Test slices (panel, buttons, back, top, foot), version engraved
# -> build/scope-slice-<name>-v<N>.stl (docs/testprints.md)
scope-slices:
	uv run python -m cad.scope_case.build --slices

# 3D preview -> build/scope-viewer.html, open it in a browser (+ exploded STLs)
scope-viewer:
	uv run python -m cad.scope_case.build --viewer

# Printables upload package (STLs, listing text, renders via headless Chrome)
# -> build/printables/dso138mini-case/
scope-printables:
	uv run python -m cad.scope_case.build --printables

clean:
	rm -rf build .pytest_cache
