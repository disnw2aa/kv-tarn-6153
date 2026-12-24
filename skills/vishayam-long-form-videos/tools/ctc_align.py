"""ctc_align.py full.wav script.txt out.json : per-word CTC forced alignment (MMS ONNX, uroman) -> per-line t0/t1 + word times"""
import sys, json, os, numpy as np
import ctc_forced_aligner as c
wav, scr, out = sys.argv[1:4]
mp = '/home/claude/models/ctc_mms.onnx'
c.ensure_onnx_model(mp, c.MODEL_URL)
import onnxruntime
sess = onnxruntime.InferenceSession(mp); tok = c.Tokenizer()
L = [l.strip() for l in open(scr, encoding='utf-8') if l.strip()]
y = c.load_audio(wav); T = len(y) / 16000
em, stride = c.generate_emissions(sess, y, batch_size=2)
words = []; wl = []
for i, l in enumerate(L):
    for w in l.split(): words.append(w); wl.append(i)
text = ' '.join(words)
tk, ts = c.preprocess_text(text, romanize=True, language='tam')
seg, sc, blank = c.get_alignments(em, tk, tok)
sp = c.get_spans(tk, seg, blank)
res = c.postprocess_results(ts, sp, stride, sc)
print('words', len(words), 'aligned', len(res), 'T', T)
assert len(res) == len(words), 'word count mismatch'
lines = []
for i, l in enumerate(L):
    ws = [dict(w=words[k], t0=round(res[k]['start'], 3), t1=round(res[k]['end'], 3)) for k in range(len(words)) if wl[k] == i]
    lines.append(dict(i=i, text=l, t0=ws[0]['t0'], t1=ws[-1]['t1'], words=ws))
json.dump(dict(T=T, lines=lines), open(out, 'w', encoding='utf-8'), ensure_ascii=False)
for x in lines[:6] + lines[-3:]: print(x['i'], x['t0'], x['t1'], x['text'][:40])
