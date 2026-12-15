# Face verification (InsightFace)

Installed 2026-12-15 at user approval. Runs on CPU in this VM.

Run:
`~/workspace/tools/face-verify/venv/bin/python ~/workspace/tools/face-verify/verify.py REFERENCE CANDIDATE...`

Output: cosine similarity per candidate, or NO_FACE.

Calibration (2026-12-15, buffalo_l):
- Same image: 1.0000
- Near-identical anime avatar variant: 0.9727
- Same-character realistic generated set vs reference: 0.79-0.90
- Different style avatar (green ancient): 0.4405
- Different style avatar (white veil): 0.2393

Working rule: >=0.70 likely same face/style; 0.45-0.70 borderline, inspect visually;
<0.45 reject as drifted/different. Always also visually check identity anchors
(black long hair + bangs, red ribbon, red eyes) - similarity alone is not proof.
Model files: ~/.insightface/models/buffalo_l
