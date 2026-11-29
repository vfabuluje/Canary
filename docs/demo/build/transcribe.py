import json, sys
from faster_whisper import WhisperModel
m = WhisperModel("small.en", device="cpu", compute_type="int8")
out = {}
for f in sys.argv[1:]:
    import subprocess, numpy as np
    pcm = subprocess.run(["ffmpeg","-v","error","-i",f,"-f","f32le","-ac","1","-ar","16000","-"],capture_output=True,check=True).stdout
    segs, _ = m.transcribe(np.frombuffer(pcm,np.float32), word_timestamps=True, beam_size=5)
    words = [(w.word, round(w.start,2), round(w.end,2)) for s in segs for w in s.words]
    out[f.split('/')[-1]] = words
    print(f.split('/')[-1], ':', ''.join(w[0] for w in words)); print()
json.dump(out, open('/private/tmp/claude-501/-Users-vfabuluje/3cfc0f18-ba80-456e-85e1-100b61e1f2bb/scratchpad/words.json','w'), indent=1)
