#!/bin/bash
# uso: review.sh <raw.mp4>  → duração, chat, folha de quadros e transcrição
f="$1"; d=$(dirname "$f"); b=$(basename "${f%.mp4}")
ffprobe -v error -show_entries format=duration -of csv=p=0 "$f"
python3 -c "import json;print(json.load(open('$d/$b.meta.json'))['chat'][:10])"
ffmpeg -loglevel error -y -i "$f" -vf "fps=1/6,scale=384:-1,tile=5x2" -frames:v 1 "$d/$b.sheet.jpg"
mkdir -p "$d/tx_$b"; ln -sf "$(realpath "$f")" "$d/tx_$b/$b.mp4"
python3 -I "$(dirname "$(realpath "$0")")/transcribe.py" "$d/tx_$b" >/dev/null 2>&1
cp "$d/tx_$b/$b.json" "$d/$b.json"
python3 -c "
import json; w=json.load(open('$d/$b.json'))
line='';t0=None
for x in w:
    if t0 is None: t0=x['s']
    line+=x['w']
    if x['w'].strip().endswith(('.','?','!')) or len(line)>90: print(f'[{t0:4.1f}]',line.strip()); line='';t0=None
if line: print(f'[{t0:4.1f}]',line.strip())"
echo "sheet: $d/$b.sheet.jpg"
