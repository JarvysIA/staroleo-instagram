#!/usr/bin/env python3
"""Reel INFORMATIVO (Dica da Star) "De quantos em quantos km troca o óleo do câmbio automático?" (feed 29/12/2026 16h10),
produção diária de 22/12 na nuvem, sem a pasta do notebook. Fatos confirmados pelo Fernando (18/12): filtro embarcado/interno a cada
40 mil km; com acesso ao filtro a cada 50 mil km (com filtro novo); avaliação grátis = teste de rodagem, scanner e amostra do óleo (21/12);
a partir de R$ 599,90 em até 10x sem juros. Locução John Edgard 25,7 s (2026-12/fontes/km_troca/), acelerada 1,05x.
B-roll do acervo das agências (_acervo/agencias/brutos/) + foto do filtro novo x velho da Pajero (2026-12/fontes/carro_1216/).
Uso: python3 reel_km_troca_1222.py <saída.mp4>"""
import sys, os
sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo"); sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo/referencia")
import reel_lib_textoes as RL
from reel_lib_textoes import *
from star_lib import logo, ctext, pill, bc, mr, GOLD, GRAF, WHITE, MUTED, WA
from PIL import Image, ImageDraw, ImageOps
R = "/home/claude/staroleo-instagram/"; A = R + "_acervo/agencias/brutos/"; F = R + "2026-12/fontes/km_troca/"
WD = "/home/claude/w1222/reel"; os.makedirs(WD, exist_ok=True)
OUT = os.path.abspath(sys.argv[1]); K = 1.05
VOZ = f"{WD}/voz_rapida.wav"
RL.run(["ffmpeg", "-v", "error", "-y", "-i", F + "locucao_km_troca.mp3", "-af", f"atempo={K}", VOZ])
im = ImageOps.exif_transpose(Image.open(R + "2026-12/fontes/carro_1216/foto_filtro_novo_velho.jpg")).convert("RGB")
im.save(f"{WD}/filtro.jpg", quality=97)
b = [x / K for x in (0, 4.3, 6.3, 11.4, 16.5, 17.95, 20.4, 23.7)]
dd = [round(b[i + 1] - b[i], 3) for i in range(len(b) - 1)]
def cl(src, ss, i, txt, max_src=None):
    s = dd[i] if max_src is None else min(dd[i], max_src)
    return dict(kind="clip", src=A + src, ss=ss, dur_src=s, dur=dd[i], txt=txt)
C = [
  cl("visor_oleo_velho_novo.mp4", 1.6, 0, [("DE QUANTOS EM QUANTOS KM", "w"), ("TROCA O ÓLEO DO CÂMBIO?", "g")]),
  cl("mecanico_embaixo_carro.mp4", 0.0, 1, [("DEPENDE DO", "w"), ("CÂMBIO DO SEU CARRO", "g")], max_src=2.0),
  cl("maquina_hoche_detalhe.mp4", 1.4, 2, [("FILTRO INTERNO, SEM ACESSO:", "w"), ("A CADA 40 MIL KM", "g")], max_src=5.0),
  dict(kind="foto", png=f"{WD}/filtro.jpg", dur=dd[3], z=(1.0, 1.12), txt=[("COM ACESSO AO FILTRO:", "w"), ("A CADA 50 MIL KM", "g"), ("+ FILTRO NOVO", "w")]),
  cl("kit_adaptadores_2.mp4", 0.3, 4, [("NÃO SABE", "w"), ("QUAL É O SEU?", "g")]),
  cl("maquina_hoche_nova_1.mp4", 2.3, 5, [("AVALIAÇÃO", "w"), ("100% GRÁTIS", "g")], max_src=2.7),
  cl("visor_oleo_velho_novo.mp4", 4.6, 6, [("TESTE DE RODAGEM, SCANNER", "w"), ("E AMOSTRA DO ÓLEO", "g")], max_src=3.6),
]
c = Image.new("RGB", (W, H), GRAF); logo(c, 240, (W - 240) // 2, 300); d = ImageDraw.Draw(c)
pill(d, W / 2, 600, "DICA DA STAR", bc(48), GRAF, GOLD, padx=30, pady=12, center=True)
ctext(d, W, 690, "AQUI NA STAR", bc(116), WHITE); ctext(d, W, 810, "A GENTE RESOLVE.", bc(116), GOLD)
ctext(d, W, 960, "Troca do óleo do câmbio a partir de R$ 599,90", mr(38), WHITE)
ctext(d, W, 1010, "em até 10x sem juros", mr(38), WHITE)
d.rounded_rectangle((110, 1090, W - 110, 1250), radius=14, outline=GOLD, width=4)
ctext(d, W, 1108, "ATÉ 31/12: HIGIENIZAÇÃO DO AR", bc(56), GOLD); ctext(d, W, 1175, "GRÁTIS NA TROCA DO ÓLEO DO CÂMBIO", bc(46), WHITE)
pill(d, W / 2, 1380, f"WHATSAPP  {WA}", bc(60), GRAF, GOLD, padx=36, pady=20, center=True)
ctext(d, W, 1520, "Estr. dos Bandeirantes, 841", mr(34), MUTED); c.save(f"{WD}/end.png")
END = (25.75 - 23.7) / K + 1.3
res = montar(C, f"{WD}/end.png", END, "DICA DA {\\c&H0021C3F0&}STAR", R + "_codigo/audio/trilha_corporativa_m1.mp3", f"{WD}/v.mp4", WD, size=100)
tot = res[2]
fc = (f"[1:a]loudnorm=I=-16:TP=-2,aresample=48000,apad[v];"
      f"[2:a]atrim=0:{tot},volume=0.13,afade=t=in:d=0.3,afade=t=out:st={tot-1.2}:d=1.2[m];"
      f"[v][m]amix=inputs=2:normalize=0:duration=longest,atrim=0:{tot},loudnorm=I=-14:TP=-1.5:LRA=11[a]")
RL.run(["ffmpeg", "-v", "error", "-y", "-i", f"{WD}/v.mp4", "-i", VOZ, "-stream_loop", "-1", "-i", R + "_codigo/audio/trilha_corporativa_m1.mp3",
        "-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
        "-t", f"{tot:.2f}", "-movflags", "+faststart", OUT])
print("ok", res)
