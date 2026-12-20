#!/usr/bin/env python3
"""Reel de venda 'Avaliação grátis do óleo do câmbio' (feed 27/12/2026 16h10), produção diária de 20/12 na nuvem, sem a pasta.
Material: acervo das agências (_acervo/agencias/brutos/, out-nov/2025, já em bt709 com a cor do iPhone):
  parte A = fala REAL do Fernando na recepção (fernando_fala_avaliacao_gratis.mp4, 1,55 a 8,5 s:
            "Você sabe como está a saturação de óleo do seu câmbio? Aqui na Star nós fazemos uma avaliação totalmente gratuita."),
            legenda palavra por palavra do Scribe (2026-12/fontes/avaliacao_gratis/); o "Entre em contato conosco" ficou de fora.
  parte B = locução John Edgard 25,4 s acelerada 1,08x (2026-12/fontes/avaliacao_gratis/locucao_avaliacao.mp3) sobre b-roll:
            visor NOVO x USADO, kit de adaptadores, mecânico soltando o protetor, máquina Höche, detalhe da máquina, kit 2.
Card final: preço confirmado (a partir de R$ 599,90 em 10x), ar grátis até 31/12, WhatsApp, endereço sem o bairro.
Uso: python3 reel_avaliacao_gratis_1220.py <saída.mp4>"""
import sys, os, json, subprocess
sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo"); sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo/referencia")
import reel_lib_textoes as RL
from reel_lib_textoes import *
from star_lib import logo, ctext, pill, bc, mr, GOLD, GRAF, WHITE, MUTED, WA
from PIL import Image, ImageDraw
R = "/home/claude/staroleo-instagram/"; A = R + "_acervo/agencias/brutos/"; F = R + "2026-12/fontes/avaliacao_gratis/"
WD = "/home/claude/w1220/aval"; os.makedirs(WD, exist_ok=True)
OUT = os.path.abspath(sys.argv[1]); K = 1.08
GA = "&H0021C3F0&"

# ---------- parte A: Fernando falando ----------
FS, FE = 1.55, 8.55
words = [("Você",1.78,2.1),("sabe",2.24,2.56),("como",2.6,2.74),("está",2.78,2.96),("a",2.98,3.0),("saturação",3.06,3.5),("de",3.54,3.6),
         ("óleo",3.66,3.8),("do",3.84,3.9),("seu",3.98,4.12),("câmbio?",4.2,4.64),("Aqui",5.38,5.62),("na",5.66,5.76),("Star",5.82,6.1),
         ("nós",6.18,6.34),("fazemos",6.38,6.68),("uma",6.7,6.74),("avaliação",6.74,7.16),("totalmente",7.34,7.78),("gratuita.",7.8,8.38)]
linhas = [words[0:6], words[6:11], words[11:16], words[16:18], words[18:20]]
hdr = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Barlow Condensed ExtraBold,96,&H00FFFFFF,&H00FFFFFF,&H00090808,&H96000000,0,0,0,0,100,100,1,0,1,8,4,5,0,0,0,1
Style: T,Barlow Condensed ExtraBold,90,&H00FFFFFF,&H00FFFFFF,&H00090808,&H96000000,0,0,0,0,100,100,1,0,1,9,5,5,0,0,0,1
Style: Badge,Barlow Condensed ExtraBold,56,&H00FFFFFF,&H00FFFFFF,&H00090808,&H00090808,0,0,0,0,100,100,2,0,3,18,0,5,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
ev = []
DA = FE - FS
ev.append(f"Dialogue: 2,{ts(0)},{ts(DA)},Badge,,0,0,0,,{{\\pos(540,250)\\fad(150,0)}}DICA DO FERNANDO")
ev.append(f"Dialogue: 2,{ts(0)},{ts(DA)},T,,0,0,0,,{{\\pos(540,380)\\fad(150,0)}}AVALIAÇÃO DO ÓLEO DO CÂMBIO")
ev.append(f"Dialogue: 2,{ts(0)},{ts(DA)},T,,0,0,0,,{{\\pos(540,478)\\fad(150,0)\\c{GA}}}100% GRÁTIS")
for i, ln in enumerate(linhas):
    a = ln[0][1] - FS - 0.05; b = (linhas[i + 1][0][1] - FS - 0.05) if i + 1 < len(linhas) else DA
    for k, (wt, ws, we) in enumerate(ln):
        s = ws - FS; e = (ln[k + 1][1] - FS) if k + 1 < len(ln) else b
        parts = []
        for j, (w2, _, _) in enumerate(ln):
            parts.append(("{\\c" + GA + "}" + w2 + "{\\c&H00FFFFFF&}") if j == k else w2)
        ev.append(f"Dialogue: 1,{ts(max(s, a))},{ts(e)},Cap,,0,0,0,,{{\\pos(540,1440)}}" + " ".join(parts))
open(f"{WD}/a.ass", "w").write(hdr + "\n".join(ev) + "\n")
RL.run(["ffmpeg", "-v", "error", "-y", "-ss", str(FS), "-t", str(DA), "-i", A + "fernando_fala_avaliacao_gratis.mp4",
        "-filter_complex", f"[0:v]fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},ass={WD}/a.ass,format=yuv420p,{TAG709}[v];"
        f"[0:a]afade=t=in:d=0.08,afade=t=out:st={DA-0.15}:d=0.15,aresample=48000[a]",
        "-map", "[v]", "-map", "[a]", "-ac", "2", "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p", "-c:a", "pcm_s16le", f"{WD}/partA.mov"])

# ---------- parte B: locução + b-roll ----------
VOZ = f"{WD}/voz_rapida.wav"
RL.run(["ffmpeg", "-v", "error", "-y", "-i", F + "locucao_avaliacao.mp3", "-af", f"atempo={K}", VOZ])
b = [x / K for x in (0, 5.2, 9.0, 12.6, 18.3, 23.35, 25.39)]
dd = [round(b[i + 1] - b[i], 3) for i in range(len(b) - 1)]
C = [
  dict(kind="clip", src=A + "visor_oleo_velho_novo.mp4", ss=0.4, dur_src=dd[0], dur=dd[0], txt=[("ÓLEO VELHO SAINDO", "w"), ("ÓLEO NOVO ENTRANDO", "g")]),
  dict(kind="clip", src=A + "kit_adaptadores_1.mp4", ss=0.2, dur_src=dd[1], dur=dd[1], txt=[("UM ADAPTADOR", "w"), ("PRA CADA CÂMBIO", "g")]),
  dict(kind="clip", src=A + "mecanico_protetor_carter_2.mp4", ss=1.2, dur_src=dd[2], dur=dd[2], txt=[("DO COMEÇO AO FIM", "w"), ("AQUI NA OFICINA", "g")]),
  dict(kind="clip", src=A + "maquina_hoche_nova_2.mp4", ss=0.3, dur_src=min(6.3, dd[3]), dur=dd[3], txt=[("A PARTIR DE R$ 599,90", "w"), ("EM ATÉ 10X SEM JUROS", "g")]),
  dict(kind="clip", src=A + "maquina_hoche_detalhe.mp4", ss=0.5, dur_src=dd[4], dur=dd[4], txt=[("ATÉ 31/12: AR-CONDICIONADO", "w"), ("HIGIENIZADO GRÁTIS", "g")]),
  dict(kind="clip", src=A + "kit_adaptadores_2.mp4", ss=0.5, dur_src=dd[5], dur=dd[5], txt=[("AQUI NA STAR", "w"), ("A GENTE RESOLVE.", "g")]),
]
c = Image.new("RGB", (W, H), GRAF); logo(c, 240, (W - 240) // 2, 300); d = ImageDraw.Draw(c)
pill(d, W / 2, 600, "AVALIAÇÃO DO ÓLEO DO CÂMBIO GRÁTIS", bc(44), GRAF, GOLD, padx=30, pady=12, center=True)
ctext(d, W, 690, "TROCA DO ÓLEO", bc(116), WHITE); ctext(d, W, 810, "DO CÂMBIO", bc(116), WHITE)
ctext(d, W, 945, "A PARTIR DE R$ 599,90", bc(92), GOLD); ctext(d, W, 1045, "EM ATÉ 10X SEM JUROS", bc(64), WHITE)
d.rounded_rectangle((110, 1140, W - 110, 1300), radius=14, outline=GOLD, width=4)
ctext(d, W, 1158, "ATÉ 31/12: HIGIENIZAÇÃO DO AR", bc(56), GOLD); ctext(d, W, 1225, "GRÁTIS NA TROCA DO ÓLEO DO CÂMBIO", bc(46), WHITE)
ctext(d, W, 1360, "AQUI NA STAR A GENTE RESOLVE.", bc(62), WHITE)
pill(d, W / 2, 1460, f"WHATSAPP  {WA}", bc(60), GRAF, GOLD, padx=36, pady=20, center=True)
ctext(d, W, 1600, "Estr. dos Bandeirantes, 841", mr(34), MUTED); c.save(f"{WD}/end.png")
END = 2.8
res = montar(C, f"{WD}/end.png", END, "TROCA NA {\\c&H0021C3F0&}MÁQUINA", R + "_codigo/audio/trilha_r15mil.mp3", f"{WD}/partB_v.mp4", WD, size=100)
print(res); tot = res[2]
# áudio da parte B: voz + trilha bem baixa
fc = (f"[1:a]loudnorm=I=-16:TP=-2,aresample=48000,apad[v];"
      f"[2:a]atrim=0:{tot},volume=0.13,afade=t=in:d=0.3,afade=t=out:st={tot-1.2}:d=1.2[m];"
      f"[v][m]amix=inputs=2:normalize=0:duration=longest,atrim=0:{tot}[a]")
RL.run(["ffmpeg", "-v", "error", "-y", "-i", f"{WD}/partB_v.mp4", "-i", VOZ, "-stream_loop", "-1", "-i", R + "_codigo/audio/trilha_r15mil.mp3",
        "-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", "-t", f"{tot:.2f}", f"{WD}/partB.mov"])
# ---------- junta A + B ----------
RL.run(["ffmpeg", "-v", "error", "-y", "-i", f"{WD}/partA.mov", "-i", f"{WD}/partB.mov", "-filter_complex",
        "[0:a]loudnorm=I=-16:TP=-2,aresample=48000[a0];[1:a]aresample=48000[a1];"
        "[0:v][a0][1:v][a1]concat=n=2:v=1:a=1[v][ac];[ac]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]",
        "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-profile:v", "high", "-pix_fmt", "yuv420p",
        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", OUT])
print("ok", DA, tot)
