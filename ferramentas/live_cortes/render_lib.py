def ts(t):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"

def ass(words, start, end, title, cap_y, cap=None, credit="", credit_y=560):
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,DejaVu Sans,74,&H00FFFFFF,&H0000FFFF,&H00000000,&H80000000,1,0,0,0,100,100,0,0,1,7,3,8,60,60,{cap_y},1
Style: Credit,DejaVu Sans,30,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,1,0,0,0,100,100,0,0,1,3,1,9,24,24,{credit_y},1
Style: Title,DejaVu Sans,62,&H00000000,&H00000000,&H00FFFFFF,&H00FFFFFF,1,0,0,0,100,100,0,0,3,18,0,8,70,70,90,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    ev = [f"Dialogue: 1,{ts(0)},{ts(min(4.0, end-start))},Title,,0,0,0,,{title}"]
    if credit:
        ev.append(f"Dialogue: 1,{ts(0)},{ts(end-start)},Credit,,0,0,0,,{credit}")
    ws = [w for w in words if w["s"] >= start - 0.05 and w["e"] <= end + 0.3]
    if cap is not None:
        ws = [w for w in ws if any(a <= w["s"] <= b for a, b in cap)]
    groups, cur = [], []
    for w in ws:
        cur.append(w)
        if len(cur) == 3 or w["w"].strip().endswith((".", "?", "!", ",")):
            groups.append(cur); cur = []
    if cur: groups.append(cur)
    for g in groups:
        for i, w in enumerate(g):
            s = w["s"] - start
            e = (g[i + 1]["s"] if i + 1 < len(g) else g[-1]["e"]) - start
            if e <= s: e = s + 0.15
            txt = " ".join(
                ("{\\c&H00FFFF&}" + x["w"].strip().upper() + "{\\c&HFFFFFF&}") if x is w else x["w"].strip().upper()
                for x in g)
            ev.append(f"Dialogue: 0,{ts(max(0, s))},{ts(e)},Cap,,0,0,0,,{txt}")
    return head + "\n".join(ev) + "\n"
