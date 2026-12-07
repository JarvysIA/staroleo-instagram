#!/usr/bin/env python3
"""Lote 2026-12-06 (produção diária de 06/12, noite, SEM o notebook: só material do repositório).
Stories (campanha de dezembro: higienização do ar grátis na troca do óleo do câmbio, até 31/12):
  10/12 (qui, PAR) 11h50 "Já passou aqui · Hyundai Creta" (quadro 1,2 s de reel_creta_tampa_frontal, parte de cima)
        · 19h00 campanha "Trocou o óleo do câmbio? Ganha a higienização do ar" (quadro 5,3 s do reel_ar_gratis_dezembro).
  11/12 (sex, ÍMPAR) 11h50 "Já passou aqui · Jeep Renegade" (2026-10/fontes/renegade/foto_renegade_maquina.jpg)
        · 17h00 dica rápida "Óleo do câmbio também vence" (fundo 2026-10/fontes/cronos/foto_carter_limpo_motul.jpg).
  12/12 (sáb, PAR) 11h50 "Já passou aqui · BMW X1" (quadro 13 s de reel_ultimo_dia_x1, parte de cima)
        · 19h00 bastidor "Assim é o câmbio por dentro" (quadro 6,4 s de reel_cortes_cambio_tokyo_sem_audio, corpo de válvulas do VW).
Feed 12/12 16h10: carrossel prova social "O que o Ramone falou da Star" (frases reais do depoimento de 23/10).
"""
import sys, os, subprocess
sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo")
import star_lib
from star_lib import *
from star_lib import SW, SH, FW, FH
star_lib.ENDERECO = "Estr. dos Bandeirantes, 841"   # sem o bairro (regra de 18/11)
R = "/home/claude/staroleo-instagram/"
O = R + "2026-12/lote-2026-12-06/"; o = lambda n: O + n
TMP = "/home/claude/w0612/f/"; os.makedirs(TMP, exist_ok=True)
RED = (229, 57, 53)

def quadro(video, t, nome):
    p = TMP + nome
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", video, "-frames:v", "1", "-q:v", "1", p], check=True)
    return p
def corta(src, y0, y1, nome):
    im = Image.open(src); w, h = im.size; p = TMP + nome
    im.crop((0, int(h * y0), w, int(h * y1))).save(p, quality=97); return p

def faixa_campanha(path):
    """Faixa da campanha de dezembro no pé do story (acima dos 340 px livres)."""
    c = Image.open(path).convert("RGB"); d = ImageDraw.Draw(c)
    y = 1484
    d.rectangle((0, y, SW, y + 96), fill=(17, 18, 20))
    d.rectangle((0, y, SW, y + 5), fill=GOLD)
    ctext(d, SW, y + 14, "DEZEMBRO: HIGIENIZAÇÃO DO AR GRÁTIS", bc(44), GOLD)
    ctext(d, SW, y + 62, "na troca do óleo do câmbio · até 31/12", mr(26), WHITE)
    c.save(path, quality=93); return path

def story_close(foto, out, selo, l1, l2, apoio):
    c = grad(cover(carregar(foto), SW, SH), top=420, top_a=200, bot=760, bot_a=245)
    d = ImageDraw.Draw(c)
    pill(d, SW / 2, 270, selo, bc(44), GRAF, GOLD, padx=30, pady=14, center=True)
    y = 1200; f1 = bc(96)
    while d.textlength(l1, font=f1) > SW - 100: f1 = bc(f1.size - 2)
    ctext(d, SW, y, l1, f1, WHITE); y += f1.size + 12
    f2 = bc(72)
    while d.textlength(l2, font=f2) > SW - 100: f2 = bc(f2.size - 2)
    ctext(d, SW, y, l2, f2, GOLD); y += f2.size + 26
    ctext(d, SW, y, apoio, mr(36), WHITE)
    c.save(out, quality=93); return out

CR = R + "2026-10/lote-2026-10-26/reel_creta_tampa_frontal.mp4"
X1 = R + "2026-11/lote-2026-11-21/reel_ultimo_dia_x1.mp4"
AR = R + "2026-12/lote-2026-12-05/reel_ar_gratis_dezembro.mp4"
VW = R + "2026-11/lote-2026-11-27/reel_cortes_cambio_tokyo_sem_audio.mp4"
CRO = R + "2026-10/lote-2026-10-23/reel_cronos_ramone_v2.mp4"
F = R + "2026-10/fontes/"

# 10/12 11h50 Creta (parte de cima do quadro, sem a legenda queimada)
p = corta(quadro(CR, 1.2, "creta.jpg"), 0.0, 0.66, "creta_c.jpg")
story_carro(p, "HYUNDAI CRETA", o("story_1012_1150_creta.jpg"), fy=0.0, rodape=None)
faixa_campanha(o("story_1012_1150_creta.jpg"))

# 10/12 19h00 campanha (Fernando com os sprays, faixa do meio do quadro, sem os textos do reel)
p = corta(quadro(AR, 5.3, "ar.jpg"), 0.335, 0.70, "ar_c.jpg")
c = grad(cover(carregar(p), SW, SH, fy=0.3), top=520, top_a=235, bot=900, bot_a=250); d = ImageDraw.Draw(c)
pill(d, SW / 2, 260, "SÓ EM DEZEMBRO", bc(46), GRAF, GOLD, padx=32, pady=14, center=True)
ctext(d, SW, 1110, "TROCOU O ÓLEO DO CÂMBIO?", bc(92), WHITE)
ctext(d, SW, 1215, "GANHA A HIGIENIZAÇÃO", bc(84), GOLD)
ctext(d, SW, 1305, "DO AR-CONDICIONADO", bc(84), GOLD)
pill(d, SW / 2, 1415, "100% GRÁTIS", bc(56), WHITE, RED, padx=34, pady=12, center=True)
ctext(d, SW, 1515, "Até 31/12 · em até 10x sem juros", mr(36), WHITE)
c.save(o("story_1012_1900_ar_gratis.jpg"), quality=93)

# 11/12 11h50 Renegade
story_carro(F + "renegade/foto_renegade_maquina.jpg", "JEEP RENEGADE", o("story_1112_1150_renegade.jpg"), fy=0.15, rodape=None)
faixa_campanha(o("story_1112_1150_renegade.jpg"))

# 11/12 17h00 dica rápida
story_close(F + "cronos/foto_carter_limpo_motul.jpg", o("story_1112_1700_dica_vence.jpg"), "DICA RÁPIDA DA STAR",
            "ÓLEO DO CÂMBIO TAMBÉM VENCE.", "OLHA A QUILOMETRAGEM NO MANUAL.",
            "Na dúvida, manda o modelo no WhatsApp")

# 12/12 11h50 BMW X1 (parte de cima, sem selo e legenda)
p = corta(quadro(X1, 13.0, "x1.jpg"), 0.0, 0.62, "x1_c.jpg")
story_carro(p, "BMW X1", o("story_1212_1150_x1.jpg"), fy=0.0, rodape=None)
faixa_campanha(o("story_1212_1150_x1.jpg"))

# 12/12 19h00 bastidor corpo de válvulas
story_close(quadro(VW, 6.4, "valv.jpg"), o("story_1212_1900_bastidor_valvulas.jpg"), "BASTIDOR DA STAR",
            "ASSIM É O CÂMBIO POR DENTRO.", "ÓLEO LIMPO FAZ DIFERENÇA AQUI.",
            "Troca completa: óleo novo + filtro novo")

# ---- Carrossel 12/12: prova social, frases reais do Ramone (Fiat Cronos 1.3 CVT, 23/10) ----
def slide_frase(foto, n, tot, contexto, frase, out, fy=0.5):
    c = Image.blend(cover(carregar(foto), FW, FH, fy=fy), Image.new("RGB", (FW, FH), GRAF), 0.62)
    c = grad(c, bot=700, bot_a=230); d = ImageDraw.Draw(c)
    logo(c, 200, 52, 60)
    d.text((FW - 160, 80), f"{n}/{tot}", font=bc(44), fill=MUTED)
    d.text((52, 360), "“", font=bc(260), fill=GOLD)
    y = 560
    if contexto:
        for ln in quebrar(d, contexto, mr(38), FW - 104): d.text((52, y), ln, font=mr(38), fill=MUTED); y += 54
        y += 18
    f = bc(92)
    for ln in quebrar(d, frase.upper(), f, FW - 104): d.text((52, y), ln, font=f, fill=WHITE); y += 100
    y += 30
    pill(d, 52, y, "RAMONE · CLIENTE DA STAR · FIAT CRONOS", bc(40), GRAF, GOLD, padx=26, pady=12)
    c.save(out, quality=93); return out

band = lambda t, nome: corta(quadro(CRO, t, nome), 0.25, 0.66, nome.replace(".jpg", "_b.jpg"))
carrossel_capa_texto(F + "cronos/foto_cronos_elevador_maquina.jpg",
                     [("O QUE O RAMONE", "w"), ("FALOU DA STAR", "g")],
                     "Fiat Cronos 1.3 CVT · troca completa do óleo do câmbio", o("ramone_01.jpg"), fy=0.3)
slide_frase(F + "cronos/foto_carter_limpo_motul.jpg", 2, 5, "Como ele chegou na Star:",
            "Eu olhei na internet, entrei em contato, fui bem atendido pelo WhatsApp e vim fazer o serviço.", o("ramone_02.jpg"))
slide_frase(band(10.5, "motul.jpg"), 3, 5, "Durante a troca:",
            "Acompanhei todo o serviço, fiquei o tempo todo perto do carro.", o("ramone_03.jpg"))
slide_frase(F + "cronos/foto_filtro_novo_x_velho.jpg", 4, 5, "O Fernando perguntou: “Teve alguma pegadinha?”",
            "Tudo certo, tudo certinho.", o("ramone_04.jpg"))
carrossel_cta("SEU CÂMBIO", "EM BOAS MÃOS.", o("ramone_05.jpg"),
              bullets=["Troca completa: óleo novo + filtro novo", "Em até 10x sem juros", "Dezembro: higienização do ar grátis"])

ps = ["story_1012_1150_creta.jpg", "story_1012_1900_ar_gratis.jpg", "story_1112_1150_renegade.jpg",
      "story_1112_1700_dica_vence.jpg", "story_1212_1150_x1.jpg", "story_1212_1900_bastidor_valvulas.jpg"]
folha_previa([o(x) for x in ps], "/home/claude/w0612/previa_stories.jpg", larg=300)
folha_previa([o(f"ramone_0{i}.jpg") for i in range(1, 6)], "/home/claude/w0612/previa_ramone.jpg", larg=300)
print("ok")
