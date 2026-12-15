#!/usr/bin/env python3
"""Compare face identity between a reference image and candidate images.
Usage: verify.py REFERENCE CANDIDATE [CANDIDATE...]
Prints cosine similarity per candidate. Same person typically >0.35 (buffalo_l/ArcFace).
Anime/stylized faces may score lower; calibrate against the confirmed reference set.
"""
import sys, os
import numpy as np
import cv2
from insightface.app import FaceAnalysis

def embedding(app, path):
    img = cv2.imread(path)
    if img is None:
        # webp/alpha fallback via PIL
        from PIL import Image
        pil = Image.open(path).convert("RGB")
        img = cv2.cvtColor(np.array(pil), cv2.COLOR_RGB2BGR)
    faces = app.get(img)
    if not faces:
        return None
    # largest face
    face = max(faces, key=lambda f: (f.bbox[2]-f.bbox[0])*(f.bbox[3]-f.bbox[1]))
    emb = face.normed_embedding
    return emb

def main():
    if len(sys.argv) < 3:
        print(__doc__); return 2
    app = FaceAnalysis(name="buffalo_l", providers=["CPUExecutionProvider"])
    app.prepare(ctx_id=-1, det_size=(640, 640))
    ref_path = os.path.expanduser(sys.argv[1])
    ref = embedding(app, ref_path)
    if ref is None:
        print(f"NO_FACE reference {ref_path}"); return 1
    for cand in sys.argv[2:]:
        cand = os.path.expanduser(cand)
        emb = embedding(app, cand)
        if emb is None:
            print(f"NO_FACE {cand}")
        else:
            sim = float(np.dot(ref, emb))
            print(f"{sim:.4f} {cand}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
