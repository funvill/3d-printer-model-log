"""Turn a 3MF into the STL the other checks read: python to_stl.py FILE.3mf OUT.stl      Needs numpy.

Reads the plain meshes in these files. It does not handle a 3MF that places or combines several objects."""
import sys, zipfile, numpy as np
import xml.etree.ElementTree as ET
N = '{http://schemas.microsoft.com/3dmanufacturing/core/2015/02}'
root = ET.fromstring(zipfile.ZipFile(sys.argv[1]).read('3D/3dmodel.model'))
meshes, items = root.findall(f'.//{N}mesh'), root.findall(f'.//{N}item')
if len(meshes) != 1 or len(items) != 1: sys.exit('this 3MF holds more than one object; export the STL from a slicer')
v = np.array([[float(p.get(k)) for k in 'xyz'] for p in meshes[0].find(f'{N}vertices')], 'f4')
if items[0].get('transform'):
    m = np.array(items[0].get('transform').split(), float).reshape(4, 3)
    v = (v @ m[:3] + m[3]).astype('f4')
# The 3MF files sit a quarter turn round at the middle of a 256 mm bed. The checks want the object at 0, 0, a corner pointing up.
v = np.stack([v[:, 1] - 128, 128 - v[:, 0], v[:, 2]], 1)
f = np.array([[int(t.get(k)) for k in ('v1', 'v2', 'v3')] for t in meshes[0].find(f'{N}triangles')])
out = np.zeros(len(f), np.dtype([('n', '<3f4'), ('v', '<9f4'), ('a', '<u2')]))
out['v'] = v[f].reshape(-1, 9)
with open(sys.argv[2], 'wb') as o: o.write(bytes(80) + len(f).to_bytes(4, 'little') + out.tobytes())
print(len(f), 'triangles')
