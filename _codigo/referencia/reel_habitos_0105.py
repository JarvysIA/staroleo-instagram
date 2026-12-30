#!/usr/bin/env python3
"""Reel INFORMATIVO "3 hábitos que acabam com o câmbio automático" (feed 05/01/2027 16h10), produção diária de 30/12/2026.
Dicas já usadas em stories (N na descida, ré só com o carro parado) + intervalo confirmado pelo Fernando (40 a 50 mil km,
conforme o câmbio) + avaliação grátis. Locução John Edgard 27,4 s, "[serious, confident, steady pace]", acelerada 1,08x
(2026-12/fontes/habitos_avisos/locucao_habitos.mp3, palavras em words_habitos.json). Cenas: 2 fotos de IA (serra e ré;
seedream-5-lite) + b-roll do acervo das agências. Trilha NOVA trilha_informativo_calma (violão e piano, ElevenLabs 30/12;
o reel anterior, 04/01, usa a corporativa_m1). Janeiro: sem campanha, sem garantia.
Uso: python3 reel_habitos_0105.py <saída.mp4>"""
import sys, os
sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo"); sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo/referencia")
import reel_lib_textoes as RL
from reel_lib_textoes import *
from star_lib import logo, ctext, pill, bc, mr, GOLD, GRAF, WHITE, MUTED, WA
from PIL import Image, ImageDraw
R = "/home/claude/staroleo-instagram/"; A = R + "_acervo/agencias/brutos/"
F = R + "2026-12/fontes/habitos_avisos/"
WD = "/home/claude/w1230/hb"; os.makedirs(WD, exist_ok=True)
OUT = os.path.abspath(sys.argv[1]); K = 1.08
MUS = R + "_codigo/audio/trilha_informativo_calma.mp3"
VOZ = f"{WD}/voz_rapida.wav"
RL.run(["ffmpeg", "-v", "error", "-y", "-i", F + "locucao_habitos.mp3", "-af", f"atempo={K}", VOZ])
b = [x / K for x in (0, 3.32, 8.52, 13.64, 16.76, 21.88, 25.387)]
dd = [round(b[i + 1] - b[i], 3) for i in range(len(b) - 1)]
def cl(src, ss, i, txt, max_src=None):
    s = dd[i] if max_src is None else min(dd[i], max_src)
    return dict(kind="clip", src=src, ss=ss, dur_src=s, dur=dd[i], txt=txt)
def ft(png, i, txt, z=(1.0, 1.12)):
    return dict(kind="foto", png=png, dur=dd[i], z=z, txt=txt)
C = [
  cl(A + "visor_oleo_velho_novo.mp4", 1.5, 0, [("3 HÁBITOS QUE ACABAM", "w"), ("COM O SEU CÂMBIO", "g")]),
  ft(F + "ia_serra.png", 1, [("1. SERRA EM N?", "r"), ("NA DESCIDA,", "w"), ("DEIXA EM D", "g")]),
  ft(F + "ia_re_garagem.png", 2, [("2. RÉ COM O CARRO ANDANDO?", "r"), ("ESPERA O", "w"), ("CARRO PARAR", "g")]),
  cl(A + "mecanico_protetor_carter_2.mp4", 2.6, 3, [("3. ÓLEO DO CÂMBIO VENCIDO?", "r"), ("O CÂMBIO SENTE", "w")]),
  cl(A + "maquina_hoche_detalhe.mp4", 0.0, 4, [("TROCA A CADA", "w"), ("40 A 50 MIL KM", "g"), ("CONFORME O CÂMBIO", "w")], max_src=4.7),
  ft(F + "ia_alavanca.png", 5, [("TRANCO OU TREPIDAÇÃO?", "w"), ("AVALIAÇÃO GRÁTIS", "g")], z=(1.05, 1.15)),
]
c = Image.new("RGB", (W, H), GRAF); logo(c, 240, (W - 240) // 2, 260); d = ImageDraw.Draw(c)
ctext(d, W, 540, "QUAL DESSES", bc(96), WHITE); ctext(d, W, 640, "VOCÊ JÁ FEZ?", bc(96), GOLD)
ctext(d, W, 820, "AQUI NA STAR", bc(100), WHITE); ctext(d, W, 925, "A GENTE RESOLVE.", bc(100), GOLD)
ctext(d, W, 1070, "Avaliação do óleo do câmbio grátis", mr(38), WHITE)
ctext(d, W, 1120, "Em até 10x sem juros", mr(34), MUTED)
pill(d, W / 2, 1240, f"WHATSAPP  {WA}", bc(60), GRAF, GOLD, padx=36, pady=20, center=True)
ctext(d, W, 1380, "Estr. dos Bandeirantes, 841", mr(34), MUTED); c.save(f"{WD}/end.png")
END = (27.36 - 25.387) / K + 1.4
res = montar(C, f"{WD}/end.png", END, "DICA DA {\\c&H0021C3F0&}STAR", MUS, f"{WD}/v.mp4", WD, size=96)
tot = res[2]
fc = (f"[1:a]loudnorm=I=-16:TP=-2,aresample=48000,apad[v];"
      f"[2:a]atrim=0:{tot},volume=0.13,afade=t=in:d=0.3,afade=t=out:st={tot-1.2}:d=1.2[m];"
      f"[v][m]amix=inputs=2:normalize=0:duration=longest,atrim=0:{tot},loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]")
RL.run(["ffmpeg", "-v", "error", "-y", "-i", f"{WD}/v.mp4", "-i", VOZ, "-stream_loop", "-1", "-i", MUS,
        "-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
        "-movflags", "+faststart", "-t", f"{tot:.2f}", OUT])
print("ok", res)
