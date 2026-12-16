#!/usr/bin/env python3
"""Reel 'Já passou aqui · Mitsubishi Pajero Full' COM LOCUÇÃO (material gravado pelo Fernando em 16/12/2026, enviado no chat às 14h39).
Pajero Full prata na vala, capa de placa da Star. Troca completa do óleo do câmbio automático: dreno do cárter (IMG_7080),
cárter fora com borra (IMG_7083), filtro velho saindo (IMG_7084), foto filtro novo x velho (IMG_7085), visor da máquina
(IMG_7087), vareta no pano (IMG_7088), saída da loja (IMG_7089, fachada só com o WhatsApp) e na rua (IMG_7090, 2,8 a 4,6 s,
antes do motoqueiro aparecer). IMG_7077 e IMG_7079 (linha do radiador) ficaram de fora.
Locução John Edgard 34,5 s acelerada 1,08x (2026-12/fontes/carro_1216/locucao_pajero.mp3); cada cena dura o trecho da fala.
Uso: python3 reel_pajero_1216.py <saída.mp4>"""
import sys, os
sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo"); sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo/referencia")
import reel_lib_textoes as RL
from reel_lib_textoes import *
from reel_lib import cor_video
from star_lib import logo, ctext, pill, bc, mr, GOLD, GRAF, WHITE, MUTED, WA
from PIL import Image, ImageDraw, ImageFilter, ImageOps
R = "/home/claude/staroleo-instagram/"; F = R + "2026-12/fontes/carro_1216/"; WD = "/home/claude/w1216/pajero"; os.makedirs(WD, exist_ok=True)
OUT = os.path.abspath(sys.argv[1])
v = lambda n: F + f"IMG_{n}.mov"
K = 1.08  # aceleração da locução

def clipe_cor(src, ss, dur_src, dur, out):
    f = dur / dur_src
    RL.run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", str(dur_src), "-i", src, "-vf",
            f"setpts={f}*PTS,fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},{cor_video(src)},format=yuv420p",
            "-t", str(dur)] + enc(out))
RL.clipe = clipe_cor

# foto dos filtros (novo à esquerda, velho à direita) sobre fundo desfocado, com etiquetas
ph = ImageOps.exif_transpose(Image.open(F + "foto_filtro_novo_velho.jpg")).convert("RGB")
fw = W; fh = int(ph.height * W / ph.width); top = 230
bg = ph.resize((W, H)).filter(ImageFilter.GaussianBlur(40)).point(lambda x: int(x * 0.5))
bg.paste(ph.resize((fw, fh), Image.LANCZOS), (0, top)); d = ImageDraw.Draw(bg)
pill(d, 260, top + 110, "NOVO", bc(64), GRAF, GOLD, padx=28, pady=10, center=True)
pill(d, 800, top + 110, "VELHO", bc(64), WHITE, (229, 57, 53), padx=28, pady=10, center=True)
bg.save(f"{WD}/filtros.png")

VOZ_RAW = F + "locucao_pajero.mp3"; VOZ = f"{WD}/voz_rapida.wav"
RL.run(["ffmpeg", "-v", "error", "-y", "-i", VOZ_RAW, "-af", f"atempo={K}", VOZ])
b = [x / K for x in (0, 2.6, 7.5, 9.66, 11.96, 13.9, 15.34, 18.62, 22.62, 24.54, 25.7, 27.8)]
dd = [round(b[i + 1] - b[i], 3) for i in range(len(b) - 1)]
C = [
  dict(kind="clip", src=v(7080), ss=24.3, dur_src=dd[0], dur=dd[0], txt=[("OLHA A SUJEIRA", "w"), ("QUE SAIU DO CÂMBIO", "g")]),
  dict(kind="clip", src=v(7087), ss=0.0, dur_src=4.3, dur=dd[1], txt=[("MITSUBISHI", "w"), ("PAJERO FULL", "g")]),
  dict(kind="clip", src=v(7080), ss=8.3, dur_src=dd[2], dur=dd[2], txt=[("ÓLEO VELHO", "w"), ("SAINDO", "g")]),
  dict(kind="clip", src=v(7083), ss=0.3, dur_src=dd[3], dur=dd[3], txt=[("TIRAMOS O", "w"), ("CÁRTER DO CÂMBIO", "g")]),
  dict(kind="clip", src=v(7083), ss=12.9, dur_src=dd[4], dur=dd[4], txt=[("OLHA A BORRA", "w"), ("ACUMULADA", "g")]),
  dict(kind="clip", src=v(7084), ss=6.8, dur_src=dd[5], dur=dd[5], txt=[("FILTRO VELHO", "w"), ("FORA", "g")]),
  dict(kind="foto", png=f"{WD}/filtros.png", dur=dd[6], z=(1.0, 1.06), txt=[("FILTRO NOVO X", "w"), ("FILTRO VELHO", "g")]),
  dict(kind="clip", src=v(7087), ss=9.6, dur_src=dd[7], dur=dd[7], txt=[("TROCA COMPLETA", "w"), ("NA MÁQUINA", "g")]),
  dict(kind="clip", src=v(7088), ss=2.0, dur_src=dd[8], dur=dd[8], txt=[("NÍVEL CONFERIDO", "w"), ("NA VARETA", "g")]),
  dict(kind="clip", src=v(7089), ss=4.2, dur_src=dd[9], dur=dd[9], txt=[("SERVIÇO", "w"), ("PRONTO.", "g")]),
  dict(kind="clip", src=v(7090), ss=2.8, dur_src=1.8, dur=dd[10], txt=[("PRO FIM DE ANO", "w"), ("TRANQUILO", "g")]),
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
END = round((34.56 + 0.9) / K - b[-1], 2)
res = montar(C, f"{WD}/end.png", END, "JÁ PASSOU AQUI · {\\c&H0021C3F0&}PAJERO FULL", R + "_codigo/audio/trilha_r15mil.mp3", OUT + ".tmp.mp4", WD, size=104); print(res)
tot = res[2]
fc = (f"[1:a]loudnorm=I=-16:TP=-2,aresample=48000,apad[v];"
      f"[2:a]atrim=0:{tot},volume=0.13,afade=t=in:d=0.3,afade=t=out:st={tot-1.2}:d=1.2[m];"
      f"[v][m]amix=inputs=2:normalize=0:duration=longest,atrim=0:{tot},loudnorm=I=-14:TP=-1.5:LRA=11[a]")
RL.run(["ffmpeg", "-v", "error", "-y", "-i", OUT + ".tmp.mp4", "-i", VOZ, "-stream_loop", "-1", "-i", R + "_codigo/audio/trilha_r15mil.mp3",
        "-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", "-t", f"{tot:.2f}", OUT])
os.remove(OUT + ".tmp.mp4"); print("voz ok")
