"""depth.py in.png out_depth.png  -> 8-bit depth (white = near), same size as input. Depth Anything V2 small (ONNX)."""
import sys, numpy as np, onnxruntime as ort
from PIL import Image, ImageFilter
S = ort.InferenceSession('/home/claude/models/da2s.onnx')
for src, dst in zip(sys.argv[1::2], sys.argv[2::2]):
    im = Image.open(src).convert('RGB'); w, h = im.size
    tw = 518; th = int(round(h / w * tw / 14)) * 14
    x = np.asarray(im.resize((tw, th), Image.BICUBIC), np.float32) / 255.0
    x = (x - [0.485, 0.456, 0.406]) / [0.229, 0.224, 0.225]
    d = S.run(None, {'pixel_values': x.transpose(2, 0, 1)[None].astype(np.float32)})[0][0]
    d = (d - d.min()) / (d.max() - d.min() + 1e-6)
    Image.fromarray((d * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC).filter(ImageFilter.GaussianBlur(1.5)).save(dst)
