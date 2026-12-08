#!/usr/bin/env python3
"""Reel 'Já passou aqui · Hyundai ix35' (material gravado pelo Fernando em 08/12/2026 e enviado no chat às 17h45).
ix35 branco no elevador, capa de placa da Star; troca completa do óleo do câmbio na máquina Motul com Havoline ATF +
troca do óleo do motor (Lubrax). A narração do Fernando nos vídeos era só para orientar a edição (não vai no reel);
transcrição de referência: "troca de óleo completa na máquina especializada, Havoline ATF e troca de óleo do motor,
Lubrax... revisão completinha pra esse ix35 rodar final de ano tranquilo" / "óleo novo e óleo velho saindo, a diferença
de cor, vermelhinha e o tom alaranjado já de velho" / "nada escondido, tudo transparente" / "serviço finalizado, carro
descendo o elevador" / "veículo pronto pra ser entregue ao proprietário".
Vídeos: IMG_6923 (giro: ix35, máquina, Havoline, Lubrax), IMG_6924 (Havoline no funil da máquina), IMG_6927 (visor da
máquina com óleo novo x velho, dedo apontando), IMG_6928 (ix35 descendo do elevador, 47 s → time-lapse), IMG_6929 (ix35
saindo; placa real à mostra na frente e atrás: só o trecho de lado). IMG_6926 (esteira com clientes) NÃO usado: placas de
outros carros e o número fixo na fachada aparecem.
Uso: python3 reel_ix35_1208.py <pasta com os .mov> <saída.mp4> [voz]   (voz = versão 2 com a locução John Edgard)"""
import sys, os, glob
sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo"); sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo/referencia")
import reel_lib_textoes as RL
from reel_lib_textoes import *
from reel_lib import cor_video
from star_lib import logo, ctext, pill, bc, mr, GOLD, GRAF, WHITE, MUTED, WA
from PIL import Image, ImageDraw
R = "/home/claude/staroleo-instagram/"; WD = "/home/claude/w1208/ix35"; os.makedirs(WD, exist_ok=True)
SRC, OUT = sys.argv[1], os.path.abspath(sys.argv[2])
v = lambda n: glob.glob(f"{SRC}/*IMG_{n}.mov")[0]

def clipe_cor(src, ss, dur_src, dur, out):
    f = dur / dur_src
    RL.run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", str(dur_src), "-i", src, "-vf",
            f"setpts={f}*PTS,fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},{cor_video(src)},format=yuv420p",
            "-t", str(dur)] + enc(out))
RL.clipe = clipe_cor
VOZ = R + "2026-12/fontes/ix35_1208/locucao_ix35.mp3"
COM_VOZ = len(sys.argv) > 3 and sys.argv[3] == "voz"
if COM_VOZ:
    # v2 (08/12, pedido do Fernando: "com som tá sem graça"): locução John Edgard 24,7 s; cada cena dura o trecho da fala
    C = [
      dict(kind="clip", src=v(6927), ss=4.5, dur_src=1.4, dur=1.4, txt=[("ÓLEO NOVO X ÓLEO VELHO", "w"), ("OLHA A DIFERENÇA", "g")]),
      dict(kind="clip", src=v(6927), ss=9.4, dur_src=2.0, dur=2.0, txt=[("O VERMELHINHO", "w"), ("É O ÓLEO NOVO", "g")]),
      dict(kind="clip", src=v(6927), ss=11.2, dur_src=2.6, dur=2.8, txt=[("O ALARANJADO", "w"), ("É O VELHO", "g")]),
      dict(kind="clip", src=v(6923), ss=0.2, dur_src=1.9, dur=1.9, txt=[("HYUNDAI IX35", "w"), ("NA STAR", "g")]),
      dict(kind="clip", src=v(6924), ss=2.6, dur_src=2.9, dur=2.9, txt=[("TROCA COMPLETA", "w"), ("NA MÁQUINA", "g")]),
      dict(kind="clip", src=v(6923), ss=9.0, dur_src=1.95, dur=1.95, txt=[("E A TROCA DO", "w"), ("ÓLEO DO MOTOR", "g")]),
      dict(kind="clip", src=v(6927), ss=26.0, dur_src=2.15, dur=2.15, txt=[("NADA ESCONDIDO.", "w"), ("TUDO TRANSPARENTE.", "g")]),
      dict(kind="clip", src=v(6928), ss=5.0, dur_src=30.0, dur=2.1, txt=[("SERVIÇO PRONTO.", "w"), ("DESCENDO DO ELEVADOR", "g")]),
      dict(kind="clip", src=v(6929), ss=9.0, dur_src=2.3, dur=1.7, txt=[("PRO FIM DE ANO", "w"), ("TRANQUILO", "g")]),
    ]
else:
    C = [
      dict(kind="clip", src=v(6927), ss=4.5, dur_src=2.4, dur=2.4, txt=[("ÓLEO NOVO X ÓLEO VELHO", "w"), ("OLHA A DIFERENÇA", "g")]),
      dict(kind="clip", src=v(6927), ss=9.4, dur_src=2.0, dur=2.0, txt=[("VERMELHINHO: NOVO", "w"), ("ALARANJADO: VELHO", "g")]),
      dict(kind="clip", src=v(6923), ss=0.2, dur_src=1.9, dur=1.9, txt=[("HYUNDAI IX35", "w"), ("NA STAR", "g")]),
      dict(kind="clip", src=v(6924), ss=3.0, dur_src=2.0, dur=2.0, txt=[("HAVOLINE ATF", "w"), ("NA MÁQUINA", "g")]),
      dict(kind="clip", src=v(6923), ss=9.0, dur_src=1.8, dur=1.8, txt=[("E A TROCA DO", "w"), ("ÓLEO DO MOTOR", "g")]),
      dict(kind="clip", src=v(6927), ss=26.0, dur_src=2.0, dur=2.0, txt=[("NADA ESCONDIDO.", "w"), ("TUDO TRANSPARENTE.", "g")]),
      dict(kind="clip", src=v(6928), ss=5.0, dur_src=41.0, dur=3.0, txt=[("SERVIÇO FINALIZADO.", "w"), ("DESCENDO DO ELEVADOR", "g")]),
      dict(kind="clip", src=v(6929), ss=9.0, dur_src=3.4, dur=2.6, txt=[("PRONTO PRO FIM", "w"), ("DE ANO TRANQUILO", "g")]),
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
END = 6.8 if COM_VOZ else 3.3
res = (montar(C, f"{WD}/end.png", END, "JÁ PASSOU AQUI · {\\c&H0021C3F0&}HYUNDAI IX35", R + "_codigo/audio/trilha_corporativa_m1.mp3", OUT + (".tmp.mp4" if COM_VOZ else ""), WD, size=104)); print(res)
if COM_VOZ:
    tot = res[2]
    fc = (f"[1:a]adelay=0:all=1,loudnorm=I=-16:TP=-2,aresample=48000,apad[v];"
          f"[2:a]atrim=0:{tot},volume=0.14,afade=t=in:d=0.3,afade=t=out:st={tot-1.2}:d=1.2[m];"
          f"[v][m]amix=inputs=2:normalize=0:duration=longest,atrim=0:{tot},loudnorm=I=-14:TP=-1.5:LRA=11[a]")
    RL.run(["ffmpeg", "-v", "error", "-y", "-i", OUT + ".tmp.mp4", "-i", VOZ, "-stream_loop", "-1", "-i", R + "_codigo/audio/trilha_corporativa_m1.mp3",
            "-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", "-t", f"{tot:.2f}", OUT])
    os.remove(OUT + ".tmp.mp4"); print("voz ok")
