#!/usr/bin/env python3
"""Reel INFORMATIVO "Automático, CVT ou automatizado?" (feed 04/01/2027 16h10), produção diária de 28/12/2026 (2ª rodada).
Fatos do Fernando (21/12): atende câmbio manual, automático ATF, CVT e automatizados (Dualogic, Powershift, I-Motion), nacionais e
importados; avaliação grátis. Locução John Edgard 29,0 s, "[serious, confident, steady pace]", acelerada 1,08x
(2026-12/fontes/tipos_cambio/, palavras em words.json). B-roll só do acervo das agências (_acervo/agencias/brutos/).
Trilha corporativa_m1 (informativo = calma; o reel anterior, 03/01, usa a divertida). Janeiro: sem campanha, sem garantia.
Uso: python3 reel_tipos_cambio_0104.py <saída.mp4>"""
import sys, os
sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo"); sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo/referencia")
import reel_lib_textoes as RL
from reel_lib_textoes import *
from star_lib import logo, ctext, pill, bc, mr, GOLD, GRAF, WHITE, MUTED, WA
from PIL import Image, ImageDraw
R = "/home/claude/staroleo-instagram/"; A = R + "_acervo/agencias/brutos/"
F = R + "2026-12/fontes/tipos_cambio/"
WD = "/home/claude/w1229/tc"; os.makedirs(WD, exist_ok=True)
OUT = os.path.abspath(sys.argv[1]); K = 1.08
MUS = R + "_codigo/audio/trilha_corporativa_m1.mp3"
VOZ = f"{WD}/voz_rapida.wav"
RL.run(["ffmpeg", "-v", "error", "-y", "-i", F + "locucao_tipos_cambio.mp3", "-af", f"atempo={K}", VOZ])
b = [x / K for x in (0, 4.0, 8.1, 12.2, 15.7, 17.7, 23.3, 27.05)]
dd = [round(b[i + 1] - b[i], 3) for i in range(len(b) - 1)]
def cl(src, ss, i, txt, max_src=None):
    s = dd[i] if max_src is None else min(dd[i], max_src)
    return dict(kind="clip", src=src, ss=ss, dur_src=s, dur=dd[i], txt=txt)
C = [
  cl(A + "maquina_hoche_nova_2.mp4", 0.0, 0, [("AUTOMÁTICO, CVT", "w"), ("OU AUTOMATIZADO?", "g")]),
  cl(A + "visor_oleo_velho_novo.mp4", 3.6, 1, [("CADA CÂMBIO PEDE", "w"), ("O ÓLEO CERTO", "g")]),
  cl(A + "mecanico_embaixo_carro.mp4", 0.6, 2, [("MANUAL, AUTOMÁTICO", "w"), ("E CVT", "g")], max_src=4.4),
  cl(A + "maquina_hoche_detalhe.mp4", 0.0, 3, [("DUALOGIC, POWERSHIFT", "w"), ("E I-MOTION", "g")]),
  cl(A + "mecanico_protetor_carter_1.mp4", 3.8, 4, [("NACIONAIS", "w"), ("E IMPORTADOS", "g")]),
  cl(A + "kit_adaptadores_1.mp4", 0.3, 5, [("TROCA COMPLETA NA MÁQUINA", "w"), ("COM O ADAPTADOR CERTO", "g")], max_src=5.6),
  cl(A + "maquina_hoche_nova_1.mp4", 0.6, 6, [("TRANCO OU DEMORA", "w"), ("PRA ENGATAR?", "w"), ("AVALIAÇÃO GRÁTIS", "g")], max_src=4.4),
]
c = Image.new("RGB", (W, H), GRAF); logo(c, 240, (W - 240) // 2, 300); d = ImageDraw.Draw(c)
pill(d, W / 2, 600, "ESPECIALISTA EM CÂMBIO", bc(48), GRAF, GOLD, padx=30, pady=12, center=True)
ctext(d, W, 690, "AQUI NA STAR", bc(116), WHITE); ctext(d, W, 810, "A GENTE RESOLVE.", bc(116), GOLD)
ctext(d, W, 960, "Manual, automático, CVT e automatizado", mr(38), WHITE)
ctext(d, W, 1010, "Avaliação do óleo do câmbio grátis", mr(38), WHITE)
ctext(d, W, 1110, "Em até 10x sem juros", mr(34), MUTED)
pill(d, W / 2, 1230, f"WHATSAPP  {WA}", bc(60), GRAF, GOLD, padx=36, pady=20, center=True)
ctext(d, W, 1370, "Estr. dos Bandeirantes, 841", mr(34), MUTED); c.save(f"{WD}/end.png")
END = (29.1 - 27.05) / K + 1.3
res = montar(C, f"{WD}/end.png", END, "QUAL É O SEU {\\c&H0021C3F0&}CÂMBIO?", MUS, f"{WD}/v.mp4", WD, size=100)
tot = res[2]
fc = (f"[1:a]loudnorm=I=-16:TP=-2,aresample=48000,apad[v];"
      f"[2:a]atrim=0:{tot},volume=0.13,afade=t=in:d=0.3,afade=t=out:st={tot-1.2}:d=1.2[m];"
      f"[v][m]amix=inputs=2:normalize=0:duration=longest,atrim=0:{tot},loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]")
RL.run(["ffmpeg", "-v", "error", "-y", "-i", f"{WD}/v.mp4", "-i", VOZ, "-stream_loop", "-1", "-i", MUS,
        "-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
        "-movflags", "+faststart", "-t", f"{tot:.2f}", OUT])
print("ok", res)
