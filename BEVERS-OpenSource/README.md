# BEVERS Mesh Inspector

An early standalone developer utility for inspecting packed vehicle meshes used by BEVERS 2.8. It is a read-only Python command-line tool with no external dependencies.

## Usage

Python 3.9 or later:

```sh
python meshcheck.py path/to/vehicle.bin --triangle-budget 100000
python -m unittest -v
```

Reports vertex and triangle counts, local bounds in metres, material vertex counts, repeated-index triangles and triangle-budget warnings. Invalid headers, file lengths and out-of-range indices are rejected.

## Format

Based on the packed format in BEVERS 2.8 `tools/vehicle.py`: two little-endian unsigned 32-bit counts, followed by 18-byte vertices and 16-bit or 32-bit indices depending on vertex count. Positions are signed 16-bit values scaled by 10,000. This tool does not validate general GLB files, semantic interior layout, geometric zero-area triangles or visual quality. It does not modify or optimize meshes.

## Status

Initial utility; tests use synthetic meshes. No game assets or proprietary game source are included. No adoption or download claims are made.

## License

Pending project owner's approval. MIT is proposed for the newly written utility; do not describe this package as open source until a license is approved and added.
