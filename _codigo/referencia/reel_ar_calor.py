#!/usr/bin/env python3
"""Reel de venda "Calorão chegando e o ar do carro com cheiro ruim?" (feed de quarta 23/12/2026 07h10, dia ÍMPAR do teste).
Feito em 16/12 na nuvem SEM a pasta do notebook: só material do repositório, nenhum carro identificável.
Fernando com os sprays (reel_ar_gratis_dezembro, faixa 33,5% a 70%, quadros parados com zoom lento), closes da Renegade
(reel_renegade_preventiva, faixa 25% a 68%: 30 a 31,9 s óleo velho no balde, 32 a 33,9 s funil, 34 a 36,6 s visor,
37 a 37,9 s balde medidor; o carro aparece a partir de 38 s: não usar) e do VW (reel_cortes_cambio_ritmo, tela cheia:
0,25 a 2,5 s cárter, 4,9 a 5,4 s Motul na mão, 8,0 a 8,95 s máquina, a partir de 9 s aparece o VW de frente: não usado).
Locução John Edgard "[energetic, confident, upbeat pace]" (flow ulyRLcKQNc7TdtlspufC, 26 s, 225 créditos;
2026-12/fontes/ar_calor/locucao_ar_calor.mp3), textões no tempo das palavras, trilha r15mil baixa."""
import sys, os
sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo"); sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo/referencia")
from reel_lib_textoes import *
from star_lib import logo, ctext, pill, bc, mr, GOLD, GRAF, WHITE, MUTED, WA
from PIL import Image, ImageDraw
R = "/home/claude/staroleo-instagram/"; WD = "/home/claude/w1612/ar"; os.makedirs(WD, exist_ok=True)
REN = R + "2026-10/lote-2026-10-28/reel_renegade_preventiva.mp4"
VW = R + "2026-11/lote-2026-11-27/reel_cortes_cambio_ritmo.mp4"
AR = R + "2026-12/lote-2026-12-05/reel_ar_gratis_dezembro.mp4"
k = [0]
def sub(src, ss, d):
    k[0] += 1; out = f"{WD}/p{k[0]:02d}.mp4"
    if src == REN:
        a, b = int(1920 * 0.25), int(1920 * 0.68)
        fc = (f"[0:v]fps={FPS},scale={W}:{H},split[x][y];[x]crop={W}:{b-a}:0:{a}[c];"
              f"[y]gblur=sigma=40,eq=brightness=-0.18[g];[g][c]overlay=0:330,format=yuv420p,{TAG709}[v]")
    else:
        fc = f"[0:v]fps={FPS},scale={W}:{H},format=yuv420p,{TAG709}[v]"
    run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", str(d), "-i", src, "-filter_complex", fc, "-map", "[v]"] + enc(out))
    return out, d
def cena(partes, nome):
    ps = [sub(*p) for p in partes]; lst = f"{WD}/{nome}.txt"
    open(lst, "w").write("".join(f"file '{p}'\n" for p, _ in ps))
    out = f"{WD}/{nome}.mp4"
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", out])
    return out, round(sum(d for _, d in ps), 2)
def fern(t, nome):
    return faixa_sobre_fundo(quadro(AR, t, f"{WD}/{nome}_q.jpg"), 0.335, 0.70, f"{WD}/{nome}.jpg", top=330)

# frases pelas palavras: 0 | 3.6 | 7.3 | 11.4 | 13.98 | 16.64 | 19.0 | 21.7 | 23.9 | fim 26.08
T = [0, 3.6, 7.3, 11.4, 13.98, 16.64, 19.0, 21.7, 23.9, 26.3]
D = [round(T[i + 1] - T[i], 2) for i in range(9)]
txt = [
  [("CALORÃO CHEGANDO", "w"), ("E O AR DO CARRO", "g"), ("COM CHEIRO RUIM?", "g")],
  [("EM DEZEMBRO:", "w"), ("TROCOU O ÓLEO", "g"), ("DO CÂMBIO,", "g")],
  [("GANHA A HIGIENIZAÇÃO", "w"), ("DO AR-CONDICIONADO", "g"), ("100% GRÁTIS", "r")],
  [("TROCA COMPLETA:", "w"), ("SAI O ÓLEO VELHO", "g")],
  [("ENTRA O ÓLEO CERTO", "w"), ("NA MÁQUINA", "g")],
  [("EM ATÉ 10X", "w"), ("SEM JUROS", "g")],
  [("CORRE:", "w"), ("SÓ ATÉ 31/12", "r")],
  [("MANDA O MODELO", "w"), ("NO WHATSAPP", "g")],
  [("AQUI NA STAR", "w"), ("A GENTE RESOLVE.", "g")],
]
clips = {1: [(REN, 32.0, 1.9), (VW, 4.9, 0.5), (REN, 33.0, 0.9)],
         3: [(REN, 30.0, 1.9), (VW, 0.4, 0.8)],
         4: [(REN, 34.0, 2.6)],
         5: [(VW, 8.0, 0.95), (VW, 2.6, 0.95), (VW, 8.4, 0.5)],
         6: [(REN, 37.0, 0.9), (VW, 1.2, 1.3), (VW, 3.0, 0.6)],
         7: [(VW, 4.9, 0.5), (REN, 32.5, 1.3), (VW, 8.2, 0.5)]}
fotos = {0: fern(0.6, "f0"), 2: fern(4.4, "f2"), 8: fern(10.2, "f8")}
C = []
for i in range(9):
    if i in fotos:
        C.append(dict(kind="foto", png=fotos[i], dur=D[i], z=(1.0, 1.07), txt=txt[i]))
    else:
        src, ds = cena(clips[i], f"c{i}")
        C.append(dict(kind="clip", src=src, ss=0, dur_src=ds, dur=D[i], txt=txt[i]))
c = Image.new("RGB", (W, H), GRAF); logo(c, 240, (W - 240) // 2, 330); d = ImageDraw.Draw(c)
ctext(d, W, 690, "AR LIMPO E", bc(120), WHITE); ctext(d, W, 820, "CÂMBIO EM DIA.", bc(120), GOLD)
ctext(d, W, 1010, "Na troca do óleo do câmbio automático,", mr(38), (225, 226, 228))
ctext(d, W, 1065, "higienização do ar 100% grátis (até 31/12)", mr(38), (225, 226, 228))
pill(d, W / 2, 1170, "EM ATÉ 10X SEM JUROS", bc(64), WHITE, (40, 41, 44), padx=36, pady=16, center=True)
pill(d, W / 2, 1320, f"WHATSAPP  {WA}", bc(60), GRAF, GOLD, padx=36, pady=20, center=True)
ctext(d, W, 1460, "Estr. dos Bandeirantes, 841", mr(36), MUTED); c.save(f"{WD}/end.png")
OUT = R + "2026-12/lote-2026-12-16/reel_ar_calor.mp4"
print(montar(C, f"{WD}/end.png", 3.2, "SÓ EM {\\c&H0021C3F0&}DEZEMBRO", R + "_codigo/audio/trilha_r15mil.mp3",
             OUT, WD, voz=R + "2026-12/fontes/ar_calor/locucao_ar_calor.mp3", voz_delay=0.0))
