"""Chép lời kèm mốc từng từ.  ~/.tour-ad-video/asr/bin/python chep_loi.py <job>  -> work/loi.json"""
import json,sys
import mlx_whisper
J=sys.argv[1]
r=mlx_whisper.transcribe(f'{J}/work/giong.wav',path_or_hf_repo='mlx-community/whisper-large-v3-turbo',language='vi',word_timestamps=True,condition_on_previous_text=False)
o=[dict(t=round(float(w['start']),2),out=round(float(w['end']),2),w=w['word'].strip()) for s in r['segments'] for w in s['words']]
json.dump(o,open(f'{J}/work/loi.json','w'),ensure_ascii=False,indent=0)
for s in r['segments']: print(f"{s['start']:.2f}-{s['end']:.2f}",s['text'].strip())
