"""Montador simples de reel 9:16 com cenas (clipe de vídeo ou foto com zoom lento), textões por cena (ASS),
selo fixo no topo, trilha paga e card final. Criado em 06/12/2026 (produção sem notebook).
Cena: dict(kind='clip', src, ss, dur_src, dur) | dict(kind='foto', png, dur, z=(1.0,1.1)), txt=[(linha,'w'|'g'|'r')]."""
import subprocess, os
from PIL import Image, ImageFilter
W, H, FPS = 1080, 1920, 30
TAG709 = "setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv"
def run(a): subprocess.run(a, check=True)
def enc(out): return ["-an", "-c:v", "libx264", "-preset", "fast", "-crf", "14", "-pix_fmt", "yuv420p", out]

def quadro(video, t, out):
    run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", video, "-frames:v", "1", "-q:v", "1", out]); return out

def faixa_sobre_fundo(src, y0, y1, out, top=300):
    """Recorta a faixa limpa (y0..y1 em fração) e põe sobre o próprio quadro desfocado, 1080x1920."""
    im = Image.open(src).convert("RGB"); w, h = im.size
    band = im.crop((0, int(h * y0), w, int(h * y1))).resize((W, int(W * (y1 - y0) * h / w)))
    bg = im.resize((W, H)).filter(ImageFilter.GaussianBlur(40)).point(lambda v: int(v * 0.55))
    bg.paste(band, (0, top)); bg.save(out, quality=97); return out

def clipe(src, ss, dur_src, dur, out):
    f = dur / dur_src
    run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", str(dur_src), "-i", src, "-vf",
         f"setpts={f}*PTS,fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},format=yuv420p,{TAG709}",
         "-t", str(dur)] + enc(out))

def foto(png, dur, out, z0=1.0, z1=1.10):
    n = int(round(dur * FPS))
    run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", png, "-vf",
         f"scale={W*2}:{H*2}:force_original_aspect_ratio=increase,crop={W*2}:{H*2},zoompan=z='{z0}+({z1}-{z0})*on/{n}':x='iw/2-iw/zoom/2':y='ih*0.47-ih/zoom/2':d={n}:s={W}x{H}:fps={FPS},format=yuv420p,{TAG709}",
         "-frames:v", str(n)] + enc(out))

def ts(x): x = max(x, 0); return f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"

def montar(cenas, end_png, end_dur, badge_ass, musica, out, wd, y_txt=1400, size=112, vol=0.55, voz=None, voz_delay=0.0):
    os.makedirs(wd, exist_ok=True); parts, starts, t = [], [], 0.0
    for i, c in enumerate(cenas):
        p = f"{wd}/s{i}.mp4"
        if c["kind"] == "clip": clipe(c["src"], c["ss"], c["dur_src"], c["dur"], p)
        else: foto(c["png"], c["dur"], p, *c.get("z", (1.0, 1.10)))
        parts.append(p); starts.append(t); t += c["dur"]
    vend = t; tot = vend + end_dur
    run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", end_png, "-t", str(end_dur), "-vf", f"fps={FPS},format=yuv420p,{TAG709}"] + enc(f"{wd}/end.mp4"))
    parts.append(f"{wd}/end.mp4")
    open(f"{wd}/list.txt", "w").write("".join(f"file '{os.path.abspath(p)}'\n" for p in parts))
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{wd}/list.txt", "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p", f"{wd}/joined.mp4"])
    GA = "&H0021C3F0&"; RD = "&H00353AE5&"
    hdr = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: W,Barlow Condensed ExtraBold,{size},&H00FFFFFF,&H00FFFFFF,&H00090808,&H96000000,0,0,0,0,100,100,1,0,1,8,5,5,0,0,0,1
Style: G,Barlow Condensed ExtraBold,{size},{GA},{GA},&H00090808,&H96000000,0,0,0,0,100,100,1,0,1,8,5,5,0,0,0,1
Style: R,Barlow Condensed ExtraBold,{int(size*0.8)},&H00FFFFFF,&H00FFFFFF,{RD},{RD},0,0,0,0,100,100,2,0,3,16,0,5,0,0,0,1
Style: Badge,Barlow Condensed ExtraBold,60,&H00FFFFFF,&H00FFFFFF,&H00090808,&H00090808,0,0,0,0,100,100,2,0,3,18,0,5,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    POP = "\\fad(80,100)\\fscx60\\fscy60\\t(0,160,\\fscx106\\fscy106)\\t(160,240,\\fscx100\\fscy100)"
    ev = []
    for i, c in enumerate(cenas):
        a = starts[i]; b = starts[i + 1] if i + 1 < len(cenas) else vend
        txt = c["txt"]; n = len(txt); y0 = y_txt - (n - 1) * 62
        for j, (ln, col) in enumerate(txt):
            st = a + 0.05 + j * 0.22
            sty = {"w": "W", "g": "G", "r": "R"}[col]
            ev.append(f"Dialogue: 1,{ts(st)},{ts(b - 0.03)},{sty},,0,0,0,,{{\\pos(540,{y0 + j*int(size*1.12)}){POP}}}{ln}")
    ev.append(f"Dialogue: 2,{ts(0)},{ts(vend)},Badge,,0,0,0,,{{\\pos(540,300)\\fad(200,0)}}{badge_ass}")
    open(f"{wd}/subs.ass", "w").write(hdr + "\n".join(ev) + "\n")
    if voz:
        run(["ffmpeg", "-v", "error", "-y", "-i", voz, "-af", "loudnorm=I=-16:TP=-2,aresample=48000", "-ac", "2", f"{wd}/voz.wav"])
        fc = (f"[0:a]adelay={int(voz_delay*1000)}:all=1[v];[1:a]atrim=0:{tot},volume='if(lt(t,{vend}),0.16,0.40)':eval=frame,afade=t=out:st={tot-1}:d=1[m];"
              f"[v][m]amix=inputs=2:normalize=0:duration=longest,atrim=0:{tot},loudnorm=I=-14:TP=-1.5:LRA=11[a]")
        run(["ffmpeg", "-v", "error", "-y", "-i", f"{wd}/voz.wav", "-stream_loop", "-1", "-i", musica, "-filter_complex", fc, "-map", "[a]", "-ar", "48000", f"{wd}/mix.wav"])
    else:
        run(["ffmpeg", "-v", "error", "-y", "-stream_loop", "-1", "-i", musica, "-af",
             f"atrim=0:{tot},afade=t=in:d=0.3,afade=t=out:st={tot-1.2}:d=1.2,loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-ac", "2", f"{wd}/mix.wav"])
    run(["ffmpeg", "-y", "-v", "error", "-i", f"{wd}/joined.mp4", "-i", f"{wd}/mix.wav", "-filter_complex",
         f"[0:v]ass={wd}/subs.ass,{TAG709}[v]", "-map", "[v]", "-map", "1:a", "-t", f"{tot:.2f}",
         "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-profile:v", "high", "-pix_fmt", "yuv420p",
         "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
         "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", out])
    return starts, vend, tot
