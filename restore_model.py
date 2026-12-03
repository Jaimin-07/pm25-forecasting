"""Reassemble the fitted NumPy model archive from its two upload-sized parts."""
from pathlib import Path
import hashlib

root = Path(__file__).resolve().parent
parts = [root / "model" / f"model_arrays.part{i:02d}" for i in (1, 2)]
data = b"".join(part.read_bytes() for part in parts)
assert hashlib.sha256(data).hexdigest() == "3880d9522827260cd492ac2ed0a8068b003c780e43d85beb8996656dea8ae783", "Model checksum mismatch"
(root / "model_arrays.npz").write_bytes(data)
print("Restored model_arrays.npz")
