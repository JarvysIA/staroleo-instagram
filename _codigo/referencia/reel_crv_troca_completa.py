#!/usr/bin/env python3
"""Reel 06/12 (domingo, dia PAR, feed 16h10): vídeo já editado do Fernando com o Honda CR-V
("Vídeos_/Star - CRV oléo do câmbio.MP4", 9:16 4K 60 fps SDR bt709, legenda queimada, trilha já mixada).
Mantém 0 a 27,0 s (corta o logo antigo do fim), faixa grafite no topo com chamada em 2 linhas,
logo pequeno embaixo, fechamento de 3 s "AQUI NA STAR / A GENTE RESOLVE." + 10x sem juros + WhatsApp (sem o bairro).
Uso: python3 reel_crv_troca_completa.py <video_crv> <saida.mp4>
"""
import sys, os, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from reel_lib import cor_video, ts, LOGO, HDR, G, POP

src, out = sys.argv[1], sys.argv[2]
W, H = 1080, 1920
VE, END = 27.0, 3.2
wd = os.path.splitext(out)[0] + "_tmp"; os.makedirs(wd, exist_ok=True)

segs = [(0.0, 6.6, "HONDA CR-V NA STAR", "TROCA COMPLETA DO ÓLEO DO CÂMBIO"),
        (6.6, VE, "NA MÁQUINA, COM ÓLEO NOVO", "E FILTRO DO CÂMBIO TROCADO")]
ev = []
for a, b, l1, l2 in segs:
    ev.append(f"Dialogue: 1,{ts(a)},{ts(b)},Hook,,0,0,0,,{{\\pos(540,180)\\fad(120,80){POP}\\fs88}}{l1}\\N{G}{l2}")
ev.append(f"Dialogue: 1,{ts(VE+0.45)},{ts(VE+END)},Big,,0,0,0,,{{\\pos(540,930)\\fad(250,0)}}AQUI NA STAR")
ev.append(f"Dialogue: 1,{ts(VE+0.6)},{ts(VE+END)},Big,,0,0,0,,{{\\pos(540,1045)\\fad(250,0)}}{G}A GENTE RESOLVE.")
ev.append(f"Dialogue: 1,{ts(VE+0.8)},{ts(VE+END)},Info,,0,0,0,,{{\\pos(540,1150)\\fad(250,0)\\c&HFFFFFF&\\fs46}}Troca do óleo do câmbio em até 10x sem juros")
ev.append(f"Dialogue: 1,{ts(VE+0.95)},{ts(VE+END)},Btn,,0,0,0,,{{\\pos(540,1275)\\fad(250,0){POP}}}CHAME NO WHATSAPP  (21) 97544-6417")
ev.append(f"Dialogue: 1,{ts(VE+1.1)},{ts(VE+END)},Info,,0,0,0,,{{\\pos(540,1400)\\fad(250,0)}}Estr. dos Bandeirantes, 841")
ass = f"{wd}/crv.ass"; open(ass, "w").write(HDR + "\n".join(ev) + "\n")

T = VE + END
fc = (f"[0:v]trim=0:{VE},setpts=PTS-STARTPTS,fps=30,scale={W}:{H}:flags=lanczos,{cor_video(src)},"
      f"drawbox=x=0:y=0:w={W}:h=330:color=0x111214@0.80:t=fill,"
      f"tpad=stop_mode=add:stop_duration={END}:color=0x111214[bg];"
      "[1:v]format=rgba,split=2[a][b];[a]scale=210:-1[ls];[b]scale=520:-1,"
      f"fade=t=in:st={VE+0.05}:d=0.4:alpha=1[lb];"
      f"[bg][ls]overlay=x=(W-w)/2:y=1790:enable='lt(t,{VE})'[v1];"
      f"[v1][lb]overlay=x=(W-w)/2:y=560:enable='gte(t,{VE})'[v2];[v2]ass={ass},format=yuv420p[v];"
      f"[0:a]atrim=0:{T},asetpts=PTS-STARTPTS,afade=t=out:st={T-1.2}:d=1.2,loudnorm=I=-14:TP=-1.5:LRA=9,volume=3dB,alimiter=limit=0.84:level=false,"
      "aresample=48000[aa]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-loop", "1", "-framerate", "30", "-i", LOGO,
                "-filter_complex", fc, "-map", "[v]", "-map", "[aa]", "-t", str(T),
                "-c:v", "libx264", "-profile:v", "high", "-preset", "slow", "-crf", "16", "-r", "30",
                "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", out], check=True)
print("ok", T)
