#!/usr/bin/env python3
"""Reel de PROVA SOCIAL 'O que o cliente fala quando sai da Star' (feed 28/12/2026 16h10), produção diária de 21/12 na nuvem, sem a pasta.
Parte A = trechos curtos de depoimentos REAIS (acervo das agências, _acervo/agencias/editados/, legenda já queimada pela agência):
  Anderson (depoimento_anderson.mp4): 19,45-21,85 s "Chegando aqui, cara, me surpreendi realmente" +
            24,85-31,45 s "atendimento excelente, trabalho excelente, tiraram minhas dúvidas e assim, tô saindo daqui muito satisfeito com o serviço."
  Leandro (depoimento_leandro_corolla.mp4): 28,75-33,75 s "e gostei do serviço, do atendimento. / Então você indica a Star Óleo? / Indico, super indico."
  (o "teve um bom desconto, não teve pegadinha" ficou de fora: a legenda queimada do desconto aparecia). Faixa grafite nos 380 px de cima cobre o selo FEEDBACK e os cards de avaliação da agência.
  Palavras do Scribe em 2026-12/fontes/prova_social_1221/words_scribe.json.
Parte B = locução John Edgard 16,2 s acelerada 1,08x sobre b-roll das agências + card final (ar grátis até 31/12, 10x, WhatsApp, endereço sem o bairro).
Uso: python3 reel_prova_social_1221.py <saída.mp4>"""
import sys, os
sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo"); sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo/referencia")
import reel_lib_textoes as RL
from reel_lib_textoes import *
from star_lib import logo, ctext, pill, bc, mr, GOLD, GRAF, WHITE, MUTED, WA
from PIL import Image, ImageDraw
R = "/home/claude/staroleo-instagram/"; A = R + "_acervo/agencias/brutos/"; E = R + "_acervo/agencias/editados/"
F = R + "2026-12/fontes/prova_social_1221/"
WD = "/home/claude/w1221/ps"; os.makedirs(WD, exist_ok=True)
OUT = os.path.abspath(sys.argv[1]); K = 1.08
GA = "&H0021C3F0&"

hdr = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: T,Barlow Condensed ExtraBold,92,&H00FFFFFF,&H00FFFFFF,&H00090808,&H96000000,0,0,0,0,100,100,1,0,1,6,3,5,0,0,0,1
Style: Badge,Barlow Condensed ExtraBold,54,&H00FFFFFF,&H00FFFFFF,&H00090808,&H00090808,0,0,0,0,100,100,2,0,3,16,0,5,0,0,0,1
Style: Nome,Barlow Condensed ExtraBold,58,&H00111214,&H00111214,{GA},{GA},0,0,0,0,100,100,2,0,3,16,0,5,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
CL = [("anderson", E + "depoimento_anderson.mp4", [(19.45, 21.85), (24.85, 31.45)], "CLIENTE ANDERSON"),
      ("leandro", E + "depoimento_leandro_corolla.mp4", [(28.75, 33.75)], "CLIENTE LEANDRO")]
partes = []
for nome, src, trechos, rot in CL:
    segs = []
    for k, (s, e) in enumerate(trechos):
        p = f"{WD}/{nome}{k}.mov"; d = e - s
        RL.run(["ffmpeg", "-v", "error", "-y", "-ss", str(s), "-t", str(d), "-i", src, "-filter_complex",
                f"[0:v]fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},format=yuv420p,{TAG709}[v];"
                f"[0:a]afade=t=in:d=0.06,afade=t=out:st={d-0.08}:d=0.08,aresample=48000[a]",
                "-map", "[v]", "-map", "[a]", "-ac", "2", "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p", "-c:a", "pcm_s16le", p])
        segs.append((p, d))
    partes.append((nome, segs, rot))
# junta os trechos da parte A e põe a faixa + textos
lst = []; ev = []; t = 0.0
for nome, segs, rot in partes:
    t0 = t
    for p, d in segs: lst.append(p); t += d
    ev.append(f"Dialogue: 2,{ts(t0)},{ts(t)},Nome,,0,0,0,,{{\\pos(540,1640)\\fad(120,0)}}{rot}")
DA = t
ev.append(f"Dialogue: 2,{ts(0)},{ts(DA)},Badge,,0,0,0,,{{\\pos(540,105)}}CLIENTE REAL DA STAR")
ev.append(f"Dialogue: 2,{ts(0)},{ts(DA)},T,,0,0,0,,{{\\pos(540,210)}}O QUE O CLIENTE FALA")
ev.append(f"Dialogue: 2,{ts(0)},{ts(DA)},T,,0,0,0,,{{\\pos(540,305)\\c{GA}}}QUANDO SAI DA STAR")
open(f"{WD}/a.ass", "w").write(hdr + "\n".join(ev) + "\n")
n = len(lst)
inp = sum([["-i", p] for p in lst], [])
RL.run(["ffmpeg", "-v", "error", "-y"] + inp + ["-filter_complex",
        "".join(f"[{i}:v][{i}:a]" for i in range(n)) + f"concat=n={n}:v=1:a=1[v0][a0];"
        f"[v0]drawbox=x=0:y=0:w={W}:h=380:color=0x111214@0.88:t=fill,drawbox=x=0:y=376:w={W}:h=4:color=0xF0C321@1:t=fill,"
        f"ass={WD}/a.ass,format=yuv420p,{TAG709}[v];[a0]loudnorm=I=-16:TP=-2,aresample=48000[a]",
        "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p", "-c:a", "pcm_s16le", f"{WD}/partA.mov"])

# ---------- parte B: locução + b-roll ----------
VOZ = f"{WD}/voz_rapida.wav"
RL.run(["ffmpeg", "-v", "error", "-y", "-i", F + "locucao_prova_social.mp3", "-af", f"atempo={K}", VOZ])
b = [x / K for x in (0, 2.5, 6.5, 9.7, 14.1)]
dd = [round(b[i + 1] - b[i], 3) for i in range(len(b) - 1)]
C = [
  dict(kind="clip", src=A + "visor_oleo_velho_novo.mp4", ss=14.0, dur_src=dd[0], dur=dd[0], txt=[("É ISSO QUE", "w"), ("A GENTE OUVE", "g")]),
  dict(kind="clip", src=A + "visor_oleo_velho_novo.mp4", ss=17.0, dur_src=dd[1], dur=dd[1], txt=[("TROCA COMPLETA", "w"), ("NA MÁQUINA", "g")]),
  dict(kind="clip", src=A + "kit_adaptadores_1.mp4", ss=3.0, dur_src=min(3.0, dd[2]), dur=dd[2], txt=[("EM ATÉ 10X", "w"), ("SEM JUROS", "g")]),
  dict(kind="clip", src=A + "mecanico_protetor_carter_2.mp4", ss=2.4, dur_src=3.1, dur=dd[3], txt=[("ATÉ 31/12: AR-CONDICIONADO", "w"), ("HIGIENIZADO GRÁTIS", "g")]),
]
c = Image.new("RGB", (W, H), GRAF); logo(c, 240, (W - 240) // 2, 300); d = ImageDraw.Draw(c)
pill(d, W / 2, 600, "CLIENTE REAL DA STAR", bc(48), GRAF, GOLD, padx=30, pady=12, center=True)
ctext(d, W, 690, "TROCA COMPLETA", bc(116), WHITE); ctext(d, W, 810, "DO ÓLEO DO CÂMBIO", bc(100), WHITE)
ctext(d, W, 945, "EM ATÉ 10X SEM JUROS", bc(80), GOLD)
d.rounded_rectangle((110, 1060, W - 110, 1220), radius=14, outline=GOLD, width=4)
ctext(d, W, 1078, "ATÉ 31/12: HIGIENIZAÇÃO DO AR", bc(56), GOLD); ctext(d, W, 1145, "GRÁTIS NA TROCA DO ÓLEO DO CÂMBIO", bc(46), WHITE)
ctext(d, W, 1290, "AQUI NA STAR A GENTE RESOLVE.", bc(62), WHITE)
pill(d, W / 2, 1400, f"WHATSAPP  {WA}", bc(60), GRAF, GOLD, padx=36, pady=20, center=True)
ctext(d, W, 1540, "Estr. dos Bandeirantes, 841", mr(34), MUTED); c.save(f"{WD}/end.png")
END = 2.6
res = montar(C, f"{WD}/end.png", END, "TROCA NA {\\c&H0021C3F0&}MÁQUINA", R + "_codigo/audio/trilha_r15mil.mp3", f"{WD}/partB_v.mp4", WD, size=100)
print(res); tot = res[2]
fc = (f"[1:a]loudnorm=I=-16:TP=-2,aresample=48000,apad[v];"
      f"[2:a]atrim=0:{tot},volume=0.13,afade=t=in:d=0.3,afade=t=out:st={tot-1.2}:d=1.2[m];"
      f"[v][m]amix=inputs=2:normalize=0:duration=longest,atrim=0:{tot}[a]")
RL.run(["ffmpeg", "-v", "error", "-y", "-i", f"{WD}/partB_v.mp4", "-i", VOZ, "-stream_loop", "-1", "-i", R + "_codigo/audio/trilha_r15mil.mp3",
        "-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", "-t", f"{tot:.2f}", f"{WD}/partB.mov"])
RL.run(["ffmpeg", "-v", "error", "-y", "-i", f"{WD}/partA.mov", "-i", f"{WD}/partB.mov", "-filter_complex",
        "[0:a]aresample=48000[a0];[1:a]aresample=48000[a1];"
        "[0:v][a0][1:v][a1]concat=n=2:v=1:a=1[v][ac];[ac]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]",
        "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-profile:v", "high", "-pix_fmt", "yuv420p",
        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", OUT])
print("ok", DA, tot)
