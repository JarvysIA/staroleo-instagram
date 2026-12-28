#!/usr/bin/env python3
"""Lote 2026-12-28 (produção diária de 28/12, pasta Fotos Star aberta, nada novo desde 23/12). Janeiro: SEM a campanha do ar.
  01/01 (sex) 11h50 dica rápida "Óleo do câmbio escuro e com cheiro de queimado?" (cárter velho x novo, WhatsApp 15/12)
              19h00 pneus Crystone a partir de R$ 199,90 no pix, montagem grátis (IMG_0289)
  02/01 (sáb) 11h50 "Já passou aqui · Renault Duster" (IMG_2480)
              19h00 avaliação do óleo do câmbio 100% grátis (Creta no elevador com a máquina, IMG_6885 1,0 s)
  03/01 (dom) 11h50 "Já passou aqui · Chevrolet" (WhatsApp 18/12; modelo sem certeza: só CHEVROLET)
              19h00 frase real do Ramone (Cronos, 23/10): "Acompanhei todo o serviço, fiquei o tempo todo perto do carro."
Uso: python3 lote_2026_12_28.py  (fotos em /mnt/user-data/uploads/Fotos Star/)"""
import sys, os, subprocess
sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo")
import star_lib
from star_lib import *
from star_lib import SW, SH
from PIL import ImageFilter, ImageOps
star_lib.ENDERECO = "Estr. dos Bandeirantes, 841"
R = "/home/claude/staroleo-instagram/"
U = "/mnt/user-data/uploads/Fotos Star/"
src = open(R + "_codigo/referencia/lote_2026_12_18.py").read()
src = src[:src.index("# 25/12 19h00")].replace("lote-2026-12-18", "lote-2026-12-28").replace("w1812", "w1228")
exec(compile(src, "l18", "exec"))

def salva_jpg(p, nome):
    im = ImageOps.exif_transpose(abrir(p)).convert("RGB"); q = TMP + nome; im.save(q, quality=96); return q

# 01/01 11h50 dica rápida: sinal de troca
p = corta(salva_jpg(U + "WhatsApp Image 2026-12-15 at 14.14.52.jpeg", "carter.jpg"), 0.08, 0.72, "carter_c.jpg")
c = base(p, "carter_t.jpg"); d = ImageDraw.Draw(c)
pill(d, SW / 2, 260, "DICA RÁPIDA", bc(52), GRAF, GOLD, padx=34, pady=14, center=True)
ctext(d, SW, 1060, "ÓLEO DO CÂMBIO ESCURO", bc(88), WHITE)
ctext(d, SW, 1170, "E COM CHEIRO DE QUEIMADO?", bc(80), GOLD)
ctext(d, SW, 1310, "É sinal de que está na hora da troca.", mr(38), WHITE)
ctext(d, SW, 1362, "Na Star a avaliação é grátis.", mr(38), WHITE)
ctext(d, SW, 1460, "Aqui na Star a gente resolve.", mr(34), GOLD)
c.save(o("story_0101_1150_dica_oleo_escuro.jpg"), quality=93)

# 01/01 19h00 pneus Crystone
pn = corta(salva_jpg(U + "IMG_0289.HEIC", "pneu.jpg"), 0.0, 0.62, "pneu_c.jpg")
story_oferta(topo(pn, "pneu_t.jpg", dy=0), "PNEUS CRYSTONE", "R$ 199,90", "no pix", "Montagem grátis · chama no WhatsApp",
             o("story_0101_1900_pneus.jpg"), fy=0.0)

# 02/01 11h50 Renault Duster
p = topo(corta(salva_jpg(U + "IMG_2480.HEIC", "duster.jpg"), 0.0, 0.62, "duster_c.jpg"), "duster_t.jpg")
story_carro(p, "RENAULT DUSTER", o("story_0201_1150_renault_duster.jpg"), fy=0.0)

# 02/01 19h00 avaliação grátis (fatos do Fernando, 21/12)
p = corta(quadro(U + "IMG_6885.MOV", 1.0, "visor.jpg"), 0.05, 0.62, "visor_c.jpg")
c = base(p, "visor_t.jpg"); d = ImageDraw.Draw(c)
pill(d, SW / 2, 260, "ÓLEO DO CÂMBIO AUTOMÁTICO", bc(48), GRAF, GOLD, padx=30, pady=14, center=True)
ctext(d, SW, 1050, "AVALIAÇÃO", bc(130), WHITE)
ctext(d, SW, 1185, "100% GRÁTIS", bc(130), GOLD)
ctext(d, SW, 1340, "Teste de rodagem, scanner", mr(38), WHITE)
ctext(d, SW, 1392, "e amostra do óleo para verificação.", mr(38), WHITE)
ctext(d, SW, 1490, "Chama no WhatsApp", mr(34), GOLD)
c.save(o("story_0201_1900_avaliacao_gratis.jpg"), quality=93)

# 03/01 11h50 Chevrolet
p = topo(corta(salva_jpg(U + "WhatsApp Image 2026-12-18 at 09.05.54.jpeg", "chevrolet.jpg"), 0.0, 0.60, "chev_c.jpg"), "chev_t.jpg")
story_carro(p, "CHEVROLET", o("story_0301_1150_chevrolet.jpg"), fy=0.0)

# 03/01 19h00 frase do Ramone (palavras reais do vídeo de 23/10)
_src_cit = open(R + "_codigo/star_lib.py").read()
_i = _src_cit.index("def story_citacao"); _j = _src_cit.index("def story_oferta")
exec(_src_cit[_i:_j].replace("def story_citacao", "def citacao_menor").replace("bc(150)", "bc(124)").replace("(110, 1315)", "(110, 1300)"))
citacao_menor(R + "2026-10/fontes/cronos/foto_filtro_novo_x_velho.jpg", "“ACOMPANHEI", "TODO O SERVIÇO.”",
              "Ramone, cliente da Star · Fiat Cronos", "“Fiquei o tempo todo perto do carro.”",
              o("story_0301_1900_frase_ramone.jpg"), fy=0.2)

folha_previa([o(x) for x in ["story_0101_1150_dica_oleo_escuro.jpg", "story_0101_1900_pneus.jpg", "story_0201_1150_renault_duster.jpg",
              "story_0201_1900_avaliacao_gratis.jpg", "story_0301_1150_chevrolet.jpg", "story_0301_1900_frase_ramone.jpg"]],
             "/home/claude/w1228/previa.jpg", larg=360)
print("ok")
