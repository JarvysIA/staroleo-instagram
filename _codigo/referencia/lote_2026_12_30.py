#!/usr/bin/env python3
"""Lote 2026-12-30 (produção diária de 30/12 às 10h30; pasta Fotos Star sem resposta: só repositório).
Janeiro: SEM a campanha do ar, nunca garantia.
  05/01 (ter) 11h50 "Já passou aqui · Honda Fit" (quadro 9,4 s de _acervo/agencias/editados/honda_cvt_filtros.mp4, só o carro)
              16h10 FEED reel informativo "3 hábitos que acabam com o câmbio automático" (reel_habitos_0105.py)
              19h00 bastidor "Um adaptador pra cada câmbio" (_acervo/agencias/brutos/kit_adaptadores_2.mp4 1,0 s)
  06/01 (qua) 11h50 dica rápida "Trepidação no trânsito? Pode ser o óleo do câmbio." (visor_oleo_velho_novo.mp4 6,7 s)
              16h10 FEED reel humor "Seu câmbio tentando te avisar" (reel_avisos_0106.py)
              19h00 prova social "Mais de 200 avaliações no Google" (213 no perfil em 28/12; maquina_hoche_nova_1.mp4 1,0 s)
Uso: python3 lote_2026_12_30.py"""
import sys, os
sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo")
import star_lib
from star_lib import *
from star_lib import SW, SH
star_lib.ENDERECO = "Estr. dos Bandeirantes, 841"
R = "/home/claude/staroleo-instagram/"
src = open(R + "_codigo/referencia/lote_2026_12_18.py").read()
src = src[:src.index("# 25/12 19h00")].replace("lote-2026-12-18", "lote-2026-12-30").replace("w1812", "w1230")
exec(compile(src, "l18", "exec"))
AG = R + "_acervo/agencias/"

def caixa(c, y0, y1):
    c = c.convert("RGBA"); ov = Image.new("RGBA", c.size, (0, 0, 0, 0))
    ImageDraw.Draw(ov).rounded_rectangle((60, y0, SW - 60, y1), 40, fill=(17, 18, 20, 215))
    return Image.alpha_composite(c, ov).convert("RGB")

# 05/01 11h50 Já passou aqui · Honda Fit
p = topo(corta(quadro(AG + "editados/honda_cvt_filtros.mp4", 9.4, "fit.jpg"), 0.0, 0.39, "fit_c.jpg"), "fit_t.jpg")
story_carro(p, "HONDA FIT", o("story_0501_1150_honda_fit.jpg"), fy=0.0)

# 05/01 19h00 bastidor adaptadores
p = corta(quadro(AG + "brutos/kit_adaptadores_2.mp4", 1.0, "kit.jpg"), 0.05, 0.62, "kit_c.jpg")
c = caixa(base(p, "kit_t.jpg"), 980, 1590); d = ImageDraw.Draw(c)
pill(d, SW / 2, 260, "BASTIDOR DA STAR", bc(50), GRAF, GOLD, padx=32, pady=14, center=True)
ctext(d, SW, 1040, "UM ADAPTADOR", bc(120), WHITE)
ctext(d, SW, 1160, "PRA CADA CÂMBIO", bc(120), GOLD)
ctext(d, SW, 1320, "A troca completa é feita na máquina,", mr(38), WHITE)
ctext(d, SW, 1370, "com o adaptador certo pro seu carro.", mr(38), WHITE)
ctext(d, SW, 1480, "Aqui na Star a gente resolve.", mr(36), GOLD)
c.save(o("story_0501_1900_bastidor_adaptadores.jpg"), quality=93)

# 06/01 11h50 dica rápida trepidação
p = corta(quadro(AG + "brutos/visor_oleo_velho_novo.mp4", 6.7, "visor.jpg"), 0.05, 0.62, "visor_c.jpg")
c = caixa(base(p, "visor_t.jpg"), 980, 1590); d = ImageDraw.Draw(c)
pill(d, SW / 2, 260, "DICA RÁPIDA", bc(50), GRAF, GOLD, padx=32, pady=14, center=True)
ctext(d, SW, 1035, "TREPIDAÇÃO", bc(116), WHITE)
ctext(d, SW, 1150, "NO TRÂNSITO?", bc(116), WHITE)
ctext(d, SW, 1280, "PODE SER O ÓLEO DO CÂMBIO.", bc(78), GOLD)
ctext(d, SW, 1405, "Avaliação grátis: teste de rodagem,", mr(36), WHITE)
ctext(d, SW, 1453, "scanner e amostra do óleo.", mr(36), WHITE)
ctext(d, SW, 1530, "Chama no WhatsApp.", mr(34), MUTED)
c.save(o("story_0601_1150_dica_trepidacao.jpg"), quality=93)

# 06/01 19h00 prova social Google
p = corta(quadro(AG + "brutos/maquina_hoche_nova_1.mp4", 1.0, "hoche1.jpg"), 0.05, 0.62, "hoche1_c.jpg")
c = caixa(base(p, "hoche1_t.jpg"), 980, 1590); d = ImageDraw.Draw(c)
pill(d, SW / 2, 260, "QUEM CONHECE, AVALIA", bc(50), GRAF, GOLD, padx=32, pady=14, center=True)
ctext(d, SW, 1030, "MAIS DE 200", bc(150), GOLD)
ctext(d, SW, 1185, "AVALIAÇÕES NO GOOGLE", bc(86), WHITE)
ctext(d, SW, 1330, "Obrigado a cada cliente que", mr(38), WHITE)
ctext(d, SW, 1380, "confiou o carro à Star.", mr(38), WHITE)
ctext(d, SW, 1485, "Aqui na Star a gente resolve.", mr(36), GOLD)
c.save(o("story_0601_1900_avaliacoes_google.jpg"), quality=93)

folha_previa([o(x) for x in ["story_0501_1150_honda_fit.jpg", "story_0501_1900_bastidor_adaptadores.jpg",
              "story_0601_1150_dica_trepidacao.jpg", "story_0601_1900_avaliacoes_google.jpg"]], "/home/claude/w1230/previa.jpg", larg=400)
print("ok")
