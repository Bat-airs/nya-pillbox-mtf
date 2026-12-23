# SPDX-License-Identifier: MIT
import bpy, json, struct
from pathlib import Path
root = Path(__file__).parent
path = root/'thai-progynova.glb'
raw = path.read_bytes()
magic, version, total = struct.unpack_from('<4sII', raw)
assert magic == b'glTF' and version == 2 and total == len(raw)
length, kind = struct.unpack_from('<I4s', raw, 12)
doc = json.loads(raw[20:20+length])
assert all('bufferView' in im and 'uri' not in im for im in doc['images'])
assert len(doc['materials']) == 6
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=str(path))
meshes = [o for o in bpy.context.scene.objects if o.type == 'MESH']
assert len(meshes) == 1
o = meshes[0]
assert len(o.data.uv_layers) > 0
assert len(o.data.materials) == 6
dims = sorted(round(v*1000, 1) for v in o.dimensions)
assert dims == [33.3, 75.4, 100.0], dims
report = f'VERIFY_OK: GLB reimported; {len(meshes)} mesh; 6 materials; {len(doc["images"])} embedded textures; dimensions {dims} mm; UV present'
(root/'verification.txt').write_text(report+'\n', encoding='utf-8')
print(report)
