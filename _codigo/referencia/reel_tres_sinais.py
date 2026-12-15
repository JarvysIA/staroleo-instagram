#!/usr/bin/env python3
"""Reel informativo (Dica da Star) "3 sinais de que o óleo do câmbio está pedindo troca" (feed de terça 22/12/2026 16h10,
dia PAR do teste). Feito em 15/12 na nuvem SEM o notebook: só closes de reels já publicados, nenhum carro identificável:
VW (reel_cortes_cambio_ritmo, tela cheia sem texto; evitar 5,5 a 7,0 s, rosto do mecânico), Honda CR-V
(reel_crv_troca_completa, faixa 18% a 90%, sem o letreiro de cima e o logo de baixo) e Creta (reel_creta_ja_passou,
faixa 18% a 64%). Locução John Edgard "[serious, confident, steady pace]" (flow k92iJSLjmIrYDHCiljHw, 28,9 s, 238 créditos;
2026-12/fontes/tres_sinais/locucao_tres_sinais.mp3), textões no tempo das palavras, trilha corporativa_m1 baixa."""
import sys, os
sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo"); sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo/referencia")
from reel_lib_textoes import *
from star_lib import logo, ctext, pill, bc, mr, GOLD, GRAF, WHITE, MUTED, WA
from PIL import Image, ImageDraw
R = "/home/claude/staroleo-instagram/"; WD = "/home/claude/w1512/sinais"; os.makedirs(WD, exist_ok=True)
VW = R + "2026-11/lote-2026-11-27/reel_cortes_cambio_ritmo.mp4"
CRV = R + "2026-11/lote-2026-11-29/reel_crv_troca_completa.mp4"
CRE = R + "2026-12/lote-2026-12-07/reel_creta_ja_passou.mp4"
FAIXA = {CRV: (0.18, 0.90, 250), CRE: (0.18, 0.64, 380)}
k = [0]

def sub(src, ss, d):
    """Trecho 1080x1920: VW em tela cheia; CR-V e Creta só na faixa limpa sobre o próprio quadro desfocado."""
    k[0] += 1; out = f"{WD}/p{k[0]:02d}.mp4"
    if src in FAIXA:
        y0, y1, top = FAIXA[src]; a, b = int(1920 * y0), int(1920 * y1)
        fc = (f"[0:v]fps={FPS},scale={W}:{H},split[x][y];[x]crop={W}:{b-a}:0:{a}[c];"
              f"[y]gblur=sigma=40,eq=brightness=-0.18[g];[g][c]overlay=0:{top},format=yuv420p,{TAG709}[v]")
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

# tempos das frases pelas palavras da locução: 0 | 4.08 | 6.84 | 11.36 | 14.88 | 17.63 | 20.0 | 22.05 | 26.8 | fim 28.96
T = [0, 4.06, 6.8, 11.32, 14.84, 17.6, 19.98, 22.05, 26.78, 29.15]
D = [round(T[i + 1] - T[i], 2) for i in range(9)]
roteiro = [
  ([(VW, 0.25, 2.5), (VW, 3.5, 0.5)], [("3 SINAIS", "g"), ("QUE O ÓLEO DO CÂMBIO", "w"), ("PEDE TROCA", "w")]),
  ([(CRV, 10.05, 1.1), (CRV, 11.3, 1.4)], [("1. TRANCO", "g"), ("NA TROCA DE MARCHA", "w")]),
  ([(CRE, 2.0, 2.0), (VW, 7.25, 0.65)], [("2. DEMORA PRA ENGATAR", "g"), ("NO D OU NA RÉ", "w")]),
  ([(CRE, 0.0, 1.6), (VW, 4.0, 0.45), (CRE, 4.1, 1.5)], [("3. ÓLEO ESCURO", "g"), ("COM CHEIRO DE QUEIMADO", "w")]),
  ([(CRV, 16.0, 1.7)], [("VIU ALGUM DESSES?", "w"), ("NÃO DEIXA PRA DEPOIS", "g")]),
  ([(CRV, 12.8, 2.4)], [("TROCA COMPLETA", "w"), ("NA MÁQUINA", "g")]),
  ([(VW, 8.05, 0.9), (CRV, 19.0, 1.2)], [("EM ATÉ 10X", "w"), ("SEM JUROS", "g")]),
  ([(CRV, 20.5, 3.0), (CRE, 8.0, 1.6)], [("EM DEZEMBRO:", "w"), ("HIGIENIZAÇÃO DO AR", "g"), ("100% GRÁTIS", "r")]),
  ([(VW, 9.0, 0.95), (VW, 6.3, 0.25), (CRV, 15.2, 0.7)], [("AQUI NA STAR", "w"), ("A GENTE RESOLVE.", "g")]),
]
C = []
for i, (partes, txt) in enumerate(roteiro):
    src, dsrc = cena(partes, f"c{i}")
    C.append(dict(kind="clip", src=src, ss=0, dur_src=dsrc, dur=D[i], txt=txt))

c = Image.new("RGB", (W, H), GRAF); logo(c, 240, (W - 240) // 2, 330); d = ImageDraw.Draw(c)
ctext(d, W, 690, "SEU CÂMBIO", bc(120), WHITE); ctext(d, W, 820, "EM BOAS MÃOS.", bc(120), GOLD)
ctext(d, W, 1010, "Troca completa do óleo do câmbio automático", mr(38), (225, 226, 228))
ctext(d, W, 1065, "Dezembro: higienização do ar grátis (até 31/12)", mr(38), (225, 226, 228))
pill(d, W / 2, 1170, "EM ATÉ 10X SEM JUROS", bc(64), WHITE, (40, 41, 44), padx=36, pady=16, center=True)
pill(d, W / 2, 1320, f"WHATSAPP  {WA}", bc(60), GRAF, GOLD, padx=36, pady=20, center=True)
ctext(d, W, 1460, "Estr. dos Bandeirantes, 841", mr(36), MUTED); c.save(f"{WD}/end.png")
OUT = R + "2026-12/lote-2026-12-15/reel_tres_sinais.mp4"; os.makedirs(os.path.dirname(OUT), exist_ok=True)
print(montar(C, f"{WD}/end.png", 3.2, "DICA DA {\\c&H0021C3F0&}STAR", R + "_codigo/audio/trilha_corporativa_m1.mp3",
             OUT, WD, voz=R + "2026-12/fontes/tres_sinais/locucao_tres_sinais.mp3", voz_delay=0.0))
