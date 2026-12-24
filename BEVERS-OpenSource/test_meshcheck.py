import struct
import unittest
from meshcheck import inspect


def mesh(tri=(0,1,2)):
    vertices = b''.join(struct.pack('<3h3b5B2h', *p, 0,127,0, 1,255,255,255,255,0,0) for p in [(0,0,0),(10000,0,0),(0,10000,0)])
    return struct.pack('<II',3,3)+vertices+struct.pack('<3H',*tri)


class Tests(unittest.TestCase):
    def test_valid(self):
        r=inspect(mesh()); self.assertEqual(r['triangles'],1); self.assertEqual(r['bounds_m'][1],[1,1,0]); self.assertEqual(r['material_vertex_counts'],{1:3})
    def test_truncated(self):
        with self.assertRaises(ValueError): inspect(mesh()[:-1])
    def test_index(self):
        with self.assertRaises(ValueError): inspect(mesh((0,1,3)))
    def test_degenerate(self):
        self.assertEqual(inspect(mesh((0,1,1)))['repeated_index_triangles'],1)
    def test_header(self):
        with self.assertRaises(ValueError): inspect(b'')

if __name__=='__main__': unittest.main()
