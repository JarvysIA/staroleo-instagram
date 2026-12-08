#!/usr/bin/env python3
"""Reel 'Já passou aqui · Peugeot 2008' COM LOCUÇÃO (material gravado pelo Fernando em 08/12/2026, enviado no chat às 18h10).
Peugeot 2008 preto no elevador, capa de placa da Star; troca do óleo do câmbio na máquina Motul com Mobil ATF Multiveículo.
Vídeos: IMG_6930 (mecânico conectando as mangueiras azuis embaixo do carro), IMG_6932 (Mobil ATF no funil da máquina),
IMG_6933 (visor da máquina com óleo velho e novo), IMG_6934 (carro + óleo velho pingando no balde), IMG_6935 (carro descendo
do elevador, 21 s → time-lapse), IMG_6936 (carro saindo; placa real e fachada com o número fixo: só o trecho de lado, 9,6 a 11,4 s).
Locução John Edgard 24,1 s (2026-12/fontes/peugeot2008_1208/locucao_peugeot2008.mp3); cada cena dura o trecho da fala.
Uso: python3 reel_peugeot2008_1208.py <pasta com os .mov> <saída.mp4>"""
import sys, os, glob
sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo"); sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo/referencia")
import reel_lib_textoes as RL
from reel_lib_textoes import *
from reel_lib import cor_video
from star_lib import logo, ctext, pill, bc, mr, GOLD, GRAF, WHITE, MUTED, WA
from PIL import Image, ImageDraw
R = "/home/claude/staroleo-instagram/"; WD = "/home/claude/w1208/peugeot"; os.makedirs(WD, exist_ok=True)
SRC, OUT = sys.argv[1], os.path.abspath(sys.argv[2])
v = lambda n: glob.glob(f"{SRC}/*IMG_{n}.mov")[0]

def clipe_cor(src, ss, dur_src, dur, out):
    f = dur / dur_src
    RL.run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", str(dur_src), "-i", src, "-vf",
            f"setpts={f}*PTS,fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},{cor_video(src)},format=yuv420p",
            "-t", str(dur)] + enc(out))
RL.clipe = clipe_cor
VOZ = R + "2026-12/fontes/peugeot2008_1208/locucao_peugeot2008.mp3"
C = [
  dict(kind="clip", src=v(6934), ss=0.0, dur_src=2.2, dur=2.2, txt=[("PEUGEOT 2008", "w"), ("NA STAR", "g")]),
  dict(kind="clip", src=v(6934), ss=4.6, dur_src=2.6, dur=2.6, txt=[("ÓLEO VELHO", "w"), ("SAINDO DO CÂMBIO", "g")]),
  dict(kind="clip", src=v(6930), ss=12.5, dur_src=2.45, dur=2.45, txt=[("CONECTA NA MÁQUINA", "w"), ("ESPECIALIZADA", "g")]),
  dict(kind="clip", src=v(6932), ss=4.0, dur_src=2.85, dur=2.85, txt=[("ÓLEO NOVO", "w"), ("DO JEITO CERTO", "g")]),
  dict(kind="clip", src=v(6933), ss=6.5, dur_src=3.25, dur=3.25, txt=[("VELHO SAINDO,", "w"), ("NOVO ENTRANDO", "g")]),
  dict(kind="clip", src=v(6935), ss=0.0, dur_src=20.5, dur=2.65, txt=[("SERVIÇO PRONTO.", "w"), ("DESCENDO DO ELEVADOR", "g")]),
  dict(kind="clip", src=v(6936), ss=9.6, dur_src=1.8, dur=1.35, txt=[("PRONTO", "w"), ("PRA RODAR", "g")]),
]
c = Image.new("RGB", (W, H), GRAF); logo(c, 240, (W - 240) // 2, 300); d = ImageDraw.Draw(c)
pill(d, W / 2, 600, "CAMPANHA DE DEZEMBRO", bc(46), GRAF, GOLD, padx=30, pady=12, center=True)
ctext(d, W, 700, "TROCOU O ÓLEO", bc(120), WHITE); ctext(d, W, 825, "DO CÂMBIO?", bc(120), WHITE)
d.rounded_rectangle((90, 965, W - 90, 1185), radius=14, outline=GOLD, width=5)
ctext(d, W, 985, "GANHA A HIGIENIZAÇÃO", bc(82), GOLD); ctext(d, W, 1075, "DO AR-CONDICIONADO", bc(82), GOLD)
pill(d, W / 2, 1215, "100% GRÁTIS", bc(52), WHITE, (229, 57, 53), padx=30, pady=12, center=True)
ctext(d, W, 1320, "Até 31/12, na troca do óleo do câmbio automático.", mr(34), (225, 226, 228))
ctext(d, W, 1368, "Em até 10x sem juros.", mr(34), (225, 226, 228))
ctext(d, W, 1450, "AQUI NA STAR A GENTE RESOLVE.", bc(64), WHITE)
pill(d, W / 2, 1550, f"WHATSAPP  {WA}", bc(60), GRAF, GOLD, padx=36, pady=20, center=True)
ctext(d, W, 1690, "Estr. dos Bandeirantes, 841", mr(34), MUTED); c.save(f"{WD}/end.png")
END = 7.55
res = montar(C, f"{WD}/end.png", END, "JÁ PASSOU AQUI · {\\c&H0021C3F0&}PEUGEOT 2008", R + "_codigo/audio/trilha_r15mil.mp3", OUT + ".tmp.mp4", WD, size=104); print(res)
tot = res[2]
fc = (f"[1:a]loudnorm=I=-16:TP=-2,aresample=48000,apad[v];"
      f"[2:a]atrim=0:{tot},volume=0.13,afade=t=in:d=0.3,afade=t=out:st={tot-1.2}:d=1.2[m];"
      f"[v][m]amix=inputs=2:normalize=0:duration=longest,atrim=0:{tot},loudnorm=I=-14:TP=-1.5:LRA=11[a]")
RL.run(["ffmpeg", "-v", "error", "-y", "-i", OUT + ".tmp.mp4", "-i", VOZ, "-stream_loop", "-1", "-i", R + "_codigo/audio/trilha_r15mil.mp3",
        "-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", "-t", f"{tot:.2f}", OUT])
os.remove(OUT + ".tmp.mp4"); print("voz ok")
