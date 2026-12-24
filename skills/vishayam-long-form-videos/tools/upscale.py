"""upscale.py in.png out.png [in2 out2 ...]: Real-ESRGAN general x4v3 (ONNX, CPU), tiled, then resized to max 2400 px wide."""
import sys, numpy as np, onnxruntime as ort
from PIL import Image
S = ort.InferenceSession('/home/claude/models/esrgan_gen.onnx', providers=['CPUExecutionProvider'])
nm = S.get_inputs()[0].name
def up(im, tile=192, pad=8):
    a = np.asarray(im, np.float32) / 255.0; h, w, _ = a.shape; out = np.zeros((h * 4, w * 4, 3), np.float32)
    for y in range(0, h, tile):
        for x in range(0, w, tile):
            y0, x0 = max(0, y - pad), max(0, x - pad); y1, x1 = min(h, y + tile + pad), min(w, x + tile + pad)
            t = a[y0:y1, x0:x1].transpose(2, 0, 1)[None]
            r = S.run(None, {nm: t})[0][0].transpose(1, 2, 0)
            oy, ox = (y - y0) * 4, (x - x0) * 4; th, tw = min(tile, h - y) * 4, min(tile, w - x) * 4
            out[y * 4:y * 4 + th, x * 4:x * 4 + tw] = r[oy:oy + th, ox:ox + tw]
    return Image.fromarray((np.clip(out, 0, 1) * 255).astype(np.uint8))
for src, dst in zip(sys.argv[1::2], sys.argv[2::2]):
    im = up(Image.open(src).convert('RGB'))
    if im.width > 2400: im = im.resize((2400, int(im.height * 2400 / im.width)), Image.LANCZOS)
    im.save(dst, quality=93) if dst.endswith('.jpg') else im.save(dst)
