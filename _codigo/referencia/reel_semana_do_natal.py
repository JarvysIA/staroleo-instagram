#!/usr/bin/env python3
"""Reel de venda "Natal é sexta-feira. Vai pegar a estrada?" (feed de domingo 20/12/2026 16h10, dia PAR do teste).
Feito em 13/12 na nuvem SEM o notebook: só closes de serviço dos reels de 08/12 (Peugeot 2008 e Hyundai ix35, faixa limpa
20% a 66% da altura, sobre o próprio quadro desfocado; nenhum carro identificável) e o Fernando com os sprays
(reel_ar_gratis_dezembro 5,3 s, faixa 33,5% a 70%). Locução John Edgard "[energetic, confident, upbeat pace]"
(flow n5qlkdK0dq3lVO9a2Zgo, 23,3 s, 204 créditos; 2026-12/fontes/natal_semana/locucao_natal_semana.mp3),
textões no tempo das palavras, trilha r15mil baixa por baixo."""
import sys, os, subprocess
sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo"); sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo/referencia")
from reel_lib_textoes import *
from star_lib import logo, ctext, pill, bc, mr, GOLD, GRAF, WHITE, MUTED, WA
from PIL import Image, ImageDraw
R = "/home/claude/staroleo-instagram/"; WD = "/home/claude/w1312/natal"; os.makedirs(WD, exist_ok=True)
P08 = R + "2026-12/lote-2026-12-08/reel_peugeot2008_ja_passou_voz.mp4"
IX = R + "2026-12/lote-2026-12-08/reel_ix35_ja_passou_voz.mp4"
AR = R + "2026-12/lote-2026-12-05/reel_ar_gratis_dezembro.mp4"

def banda(src, ss, d, nome, y0=0.20, y1=0.66, top=380):
    """Trecho de vídeo: só a faixa limpa (sem os textos antigos), na largura toda, sobre o quadro desfocado e escurecido."""
    out = f"{WD}/{nome}.mp4"; a, b = int(1920 * y0), int(1920 * y1)
    fc = (f"[0:v]fps={FPS},scale={W}:{H},split[x][y];[x]crop={W}:{b-a}:0:{a}[c];"
          f"[y]gblur=sigma=40,eq=brightness=-0.18[g];[g][c]overlay=0:{top},format=yuv420p,{TAG709}[v]")
    run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", str(d), "-i", src, "-filter_complex", fc, "-map", "[v]"] + enc(out))
    return out

# tempos das frases (palavras da locução): 0 | 3.04 | 5.68 | 8.53 | 11.76 | 14.61 | 19.36 | 21.28 | fim 23.36
T = [0, 3.0, 5.66, 8.5, 11.74, 14.6, 19.34, 21.26, 23.5]
D = [round(T[i + 1] - T[i], 2) for i in range(8)]
fern = faixa_sobre_fundo(quadro(AR, 5.3, f"{WD}/ar.jpg"), 0.335, 0.70, f"{WD}/fern.jpg", top=380)
C = [
  dict(kind="clip", src=banda(P08, 7.6, 2.4, "mobil"), ss=0, dur_src=2.4, dur=D[0], txt=[("NATAL É SEXTA-FEIRA.", "w"), ("VAI PEGAR A ESTRADA?", "g")]),
  dict(kind="clip", src=banda(P08, 5.0, 2.4, "mangueira"), ss=0, dur_src=2.4, dur=D[1], txt=[("DEIXA O CÂMBIO PRONTO", "w"), ("ESSA SEMANA", "g")]),
  dict(kind="clip", src=banda(IX, 0.3, 2.8, "visor1"), ss=0, dur_src=2.8, dur=D[2], txt=[("TROCA COMPLETA:", "w"), ("SAI O ÓLEO VELHO", "g")]),
  dict(kind="clip", src=banda(IX, 8.0, 2.6, "havoline"), ss=0, dur_src=2.6, dur=D[3], txt=[("ENTRA O ÓLEO CERTO", "w"), ("NA MÁQUINA", "g")]),
  dict(kind="clip", src=banda(P08, 10.3, 2.4, "visor2"), ss=0, dur_src=2.4, dur=D[4], txt=[("EM ATÉ 10X", "w"), ("SEM JUROS", "g")]),
  dict(kind="foto", png=fern, dur=D[5], z=(1.0, 1.06), txt=[("EM DEZEMBRO:", "w"), ("HIGIENIZAÇÃO DO AR", "g"), ("100% GRÁTIS", "r")]),
  dict(kind="clip", src=banda(IX, 3.2, 1.8, "visor4"), ss=0, dur_src=1.8, dur=D[6], txt=[("MANDA O MODELO", "w"), ("NO WHATSAPP", "g")]),
  dict(kind="clip", src=banda(IX, 13.0, 2.2, "visor3"), ss=0, dur_src=2.2, dur=D[7], txt=[("AQUI NA STAR", "w"), ("A GENTE RESOLVE.", "g")]),
]
c = Image.new("RGB", (W, H), GRAF); logo(c, 240, (W - 240) // 2, 330); d = ImageDraw.Draw(c)
ctext(d, W, 690, "CÂMBIO PRONTO", bc(120), WHITE); ctext(d, W, 820, "PRO NATAL.", bc(120), GOLD)
ctext(d, W, 1010, "Troca completa do óleo do câmbio automático", mr(38), (225, 226, 228))
ctext(d, W, 1065, "Dezembro: higienização do ar grátis (até 31/12)", mr(38), (225, 226, 228))
pill(d, W / 2, 1170, "EM ATÉ 10X SEM JUROS", bc(64), WHITE, (40, 41, 44), padx=36, pady=16, center=True)
pill(d, W / 2, 1320, f"WHATSAPP  {WA}", bc(60), GRAF, GOLD, padx=36, pady=20, center=True)
ctext(d, W, 1460, "Estr. dos Bandeirantes, 841", mr(36), MUTED); c.save(f"{WD}/end.png")
OUT = R + "2026-12/lote-2026-12-13/reel_semana_do_natal.mp4"; os.makedirs(os.path.dirname(OUT), exist_ok=True)
print(montar(C, f"{WD}/end.png", 3.3, "SEMANA DO {\\c&H0021C3F0&}NATAL", R + "_codigo/audio/trilha_r15mil.mp3",
             OUT, WD, voz=R + "2026-12/fontes/natal_semana/locucao_natal_semana.mp3", voz_delay=0.0))
