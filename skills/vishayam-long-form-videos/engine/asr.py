import json
from faster_whisper import WhisperModel
m=WhisperModel('/mnt/user-data/uploads/models--Systran--faster-whisper-base/snapshots/ebe41f70d5b6dfa9166e2c581c45c9c0cfc57b66',device='cpu',compute_type='int8',cpu_threads=2)
segs,info=m.transcribe(__import__('numpy').fromfile('a16.raw',dtype='float32'),language='ta',beam_size=1,temperature=0.0,condition_on_previous_text=False,vad_filter=False)
out=[]
for s in segs:
    out.append((round(s.start,2),round(s.end,2),s.text.strip())); 
    json.dump(out,open('asr.json','w'),ensure_ascii=False)
print('done',len(out))
