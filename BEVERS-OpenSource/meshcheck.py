"""Read-only inspector for BEVERS packed vehicle meshes (Python 3.9+)."""
import argparse
import json
import struct
from pathlib import Path


def inspect(data, triangle_budget=100000):
    if len(data) < 8:
        raise ValueError('Missing mesh header')
    vertices, indices = struct.unpack_from('<II', data)
    width = 2 if vertices < 65536 else 4
    expected = 8 + vertices * 18 + indices * width
    if len(data) != expected:
        raise ValueError(f'Expected {expected} bytes, got {len(data)}')
    if not vertices or not indices or indices % 3:
        raise ValueError('Mesh must contain vertices and complete triangles')
    lo, hi = [32767]*3, [-32768]*3
    materials = {}
    for i in range(vertices):
        offset = 8 + i*18
        pos = struct.unpack_from('<3h', data, offset)
        lo = [min(a,b) for a,b in zip(lo,pos)]
        hi = [max(a,b) for a,b in zip(hi,pos)]
        mat = data[offset+9]
        materials[mat] = materials.get(mat,0)+1
    degenerate = 0
    for tri in struct.iter_unpack('<3H' if width == 2 else '<3I', memoryview(data)[8+vertices*18:]):
        if max(tri) >= vertices:
            raise ValueError('Index outside vertex range')
        degenerate += len(set(tri)) != 3
    warnings = []
    if degenerate: warnings.append('Repeated-index triangles')
    if indices//3 > triangle_budget: warnings.append('Triangle budget exceeded')
    return dict(vertices=vertices, triangles=indices//3, bytes=len(data), bounds_m=[[x/10000 for x in lo],[x/10000 for x in hi]], material_vertex_counts=materials, repeated_index_triangles=degenerate, warnings=warnings)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('file', type=Path)
    p.add_argument('--triangle-budget', type=int, default=100000)
    a = p.parse_args()
    if a.triangle_budget < 1: p.error('Budget must be positive')
    try: print(json.dumps(inspect(a.file.read_bytes(), a.triangle_budget), indent=2))
    except (OSError, ValueError) as e: p.exit(1, f'Error: {e}\n')


if __name__ == '__main__': main()
